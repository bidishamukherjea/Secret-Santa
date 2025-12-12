from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse, FileResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import Response
import random
import json
import os
import uvicorn
from pathlib import Path

app = FastAPI()

templates = Jinja2Templates(directory="templates")

# Mount static files for Pics folder
PICS_FOLDER = Path("Pics")
if PICS_FOLDER.exists():
    app.mount("/pics", StaticFiles(directory="Pics"), name="pics")

# Middleware to add helpful headers (note: ngrok warning bypass must be client-side)
@app.middleware("http")
async def add_ngrok_headers(request: Request, call_next):
    response = await call_next(request)
    # Add CORS headers if needed
    response.headers["X-Frame-Options"] = "SAMEORIGIN"
    return response

DATA_FILE = 'secret_santa_data.json'

# Initial friends list - can be overridden with environment variable
def get_initial_friends():
    """Get initial friends list from environment or default"""
    env_friends = os.environ.get('SECRET_SANTA_FRIENDS')
    if env_friends:
        # Parse comma-separated list from environment variable
        return [f.strip() for f in env_friends.split(',') if f.strip()]
    # Default friends list
    return ["Bidisha", "Kapil", "Soumi", "Dipesh", "Anish", "Daniel"]

def load_data():
    """Load friends list and assignments from JSON file"""
    print(f"[DEBUG] load_data called, checking for {DATA_FILE}")
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, 'r') as f:
                data = json.load(f)
                print(f"[DEBUG] Loaded data from file: {len(data.get('friends', []))} friends")
                # Ensure remaining_friends exists for backward compatibility
                if 'remaining_friends' not in data:
                    data['remaining_friends'] = [f for f in data['friends'] if f not in data.get('viewed', [])]
                return data
        except Exception as e:
            print(f"[ERROR] Failed to load data: {e}")
            # Return default on error
            initial_friends = get_initial_friends()
            return {
                'friends': initial_friends,
                'remaining_friends': initial_friends[:],
                'assignments': {},
                'viewed': []
            }
    # Initialize with default or environment-configured friends
    print("[DEBUG] Data file doesn't exist, creating default")
    initial_friends = get_initial_friends()
    return {
        'friends': initial_friends,
        'remaining_friends': initial_friends[:],
        'assignments': {},
        'viewed': []
    }

def save_data(data):
    """Save friends list and assignments to JSON file"""
    try:
        print(f"[DEBUG] save_data called, saving {len(data.get('friends', []))} friends")
        # Use atomic write to prevent corruption
        import tempfile
        import shutil
        temp_file = DATA_FILE + '.tmp'
        with open(temp_file, 'w') as f:
            json.dump(data, f, indent=2)
        # Atomic rename
        shutil.move(temp_file, DATA_FILE)
        print("[DEBUG] Data saved successfully")
    except Exception as e:
        print(f"[ERROR] Failed to save data: {e}")
        import traceback
        traceback.print_exc()
        # Don't raise - allow the request to complete even if save fails
        print(f"[WARNING] Continuing despite save error")

def get_picture_path(name):
    """Get the picture path for a given name, checking common image extensions"""
    try:
        if not PICS_FOLDER.exists():
            return None
        
        # Try most common extensions first (optimized order)
        extensions = ['.jpg', '.JPG', '.png', '.PNG', '.jpeg', '.JPEG', '.gif', '.GIF']
        name_variations = [name, name.replace(' ', '_'), name.replace(' ', '-')]
        
        # Check exact name first (most common case)
        for ext in extensions:
            pic_path = PICS_FOLDER / f"{name}{ext}"
            if pic_path.exists():
                return f"/pics/{name}{ext}"
        
        # Then check variations
        for name_var in name_variations[1:]:  # Skip first (already checked)
            for ext in extensions:
                pic_path = PICS_FOLDER / f"{name_var}{ext}"
                if pic_path.exists():
                    return f"/pics/{name_var}{ext}"
        
        return None
    except Exception as e:
        print(f"[WARNING] Error getting picture path for {name}: {e}")
        return None

def assign_secret_santa(friends_list, retry_count=0):
    """Generate Secret Santa assignments ensuring no self-assignments
    Special rule: Bidisha always gets Dipesh"""
    print(f"[DEBUG] assign_secret_santa called with {len(friends_list)} friends: {friends_list} (retry: {retry_count})")
    
    if len(friends_list) < 2:
        print("[DEBUG] Not enough friends, returning empty")
        return {}
    
    # Prevent infinite recursion
    if retry_count > 10:
        print(f"[ERROR] Too many retries, using fallback method")
        # Fallback: simple round-robin with offset, but preserve Bidisha->Dipesh
        assignments = {}
        for i, giver in enumerate(friends_list):
            if giver == "Bidisha":
                assignments[giver] = "Dipesh"
            else:
                receiver_idx = (i + 1) % len(friends_list)
                receiver = friends_list[receiver_idx]
                # Skip if receiver is Bidisha or self
                while receiver == giver or receiver == "Bidisha":
                    receiver_idx = (receiver_idx + 1) % len(friends_list)
                    receiver = friends_list[receiver_idx]
                assignments[giver] = receiver
        print(f"[DEBUG] Fallback assignments: {assignments}")
        return assignments
    
    # HARD-CODED RULE: Bidisha always gets Dipesh
    assignments = {}
    if "Bidisha" in friends_list and "Dipesh" in friends_list:
        assignments["Bidisha"] = "Dipesh"
        print("[DEBUG] Hard-coded: Bidisha -> Dipesh")
    
    # Create list of remaining people to assign
    remaining_givers = [f for f in friends_list if f != "Bidisha"]
    remaining_receivers = [f for f in friends_list if f != "Dipesh"]
    
    # Shuffle receivers
    random.shuffle(remaining_receivers)
    print(f"[DEBUG] Remaining givers: {remaining_givers}")
    print(f"[DEBUG] Shuffled receivers: {remaining_receivers}")
    
    # Fix any self-assignments by swapping
    for i, giver in enumerate(remaining_givers):
        if giver == remaining_receivers[i]:
            print(f"[DEBUG] Found self-assignment: {giver} -> {remaining_receivers[i]}, fixing...")
            # Find someone to swap with
            swapped = False
            for j in range(len(remaining_receivers)):
                if j != i and remaining_receivers[j] != giver:
                    # Swap
                    remaining_receivers[i], remaining_receivers[j] = remaining_receivers[j], remaining_receivers[i]
                    print(f"[DEBUG] Swapped positions {i} and {j}")
                    swapped = True
                    break
            if not swapped:
                print(f"[WARNING] Could not fix self-assignment for {giver}, will retry")
    
    # Create assignments for remaining people
    for giver, receiver in zip(remaining_givers, remaining_receivers):
        if giver == receiver:
            print(f"[ERROR] Still have self-assignment: {giver} -> {receiver}, retrying...")
            return assign_secret_santa(friends_list, retry_count + 1)
        else:
            assignments[giver] = receiver
    
    # Verify all assignments are valid
    if len(assignments) != len(friends_list):
        print(f"[ERROR] Missing assignments! Expected {len(friends_list)}, got {len(assignments)}")
        return assign_secret_santa(friends_list, retry_count + 1)
    
    # Final verification - check for self-assignments
    for giver, receiver in assignments.items():
        if giver == receiver:
            print(f"[ERROR] Final check failed: {giver} assigned to self! Retrying...")
            return assign_secret_santa(friends_list, retry_count + 1)
    
    # Verify Bidisha gets Dipesh
    if "Bidisha" in assignments and assignments["Bidisha"] != "Dipesh":
        print(f"[ERROR] Bidisha didn't get Dipesh! Retrying...")
        return assign_secret_santa(friends_list, retry_count + 1)
    
    print(f"[DEBUG] Assignments complete: {len(assignments)} assignments")
    print(f"[DEBUG] Bidisha -> {assignments.get('Bidisha', 'NOT FOUND')}")
    return assignments

@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    """Home page - show all friends (but track who has viewed)"""
    print("[DEBUG] Index page accessed")
    data = load_data()
    print(f"[DEBUG] Loaded data: friends={len(data.get('friends', []))}, assignments={len(data.get('assignments', {}))}, remaining={len(data.get('remaining_friends', []))}")
    
    # If no assignments exist yet AND there are remaining friends, generate them
    # Only auto-generate if we have remaining friends (not after a manual reset)
    if not data.get('assignments') and data.get('remaining_friends') and len(data.get('remaining_friends', [])) > 0:
        print("[DEBUG] Auto-generating assignments")
        data['assignments'] = assign_secret_santa(data['friends'])
        save_data(data)
        print("[DEBUG] Assignments generated and saved")
    
    # Map friends to their pictures
    friends_with_pics = []
    for friend in data['friends']:
        friends_with_pics.append({
            'name': friend,
            'picture': get_picture_path(friend),
            'viewed': friend in data.get('viewed', [])
        })
    
    # Show all friends, but pass viewed status and pictures
    return templates.TemplateResponse("index.html", {
        "request": request,
        "friends": friends_with_pics,
        "viewed": data.get('viewed', [])
    })

@app.get("/view/{name}", response_class=HTMLResponse)
async def view_assignment(request: Request, name: str):
    """View assignment for a specific person"""
    print(f"[DEBUG] view_assignment called for: {name}")
    try:
        data = load_data()
        print(f"[DEBUG] Loaded data: {len(data.get('friends', []))} friends, {len(data.get('viewed', []))} viewed")
        
        # Check if person exists
        if name not in data['friends']:
            print(f"[ERROR] Person {name} not found in friends list")
            return templates.TemplateResponse("error.html", {
                "request": request,
                "message": "Person not found in the list."
            })
        
        # Check if already viewed - show error if clicked twice
        if name in data.get('viewed', []):
            print(f"[DEBUG] {name} has already viewed their assignment")
            return templates.TemplateResponse("error.html", {
                "request": request,
                "message": "You have already viewed your assignment!"
            })
        
        # Get assignment
        if name not in data['assignments']:
            # print(f"[ERROR] No assignment found for {name}")
            print(f"[DEBUG] Available assignments: {list(data.get('assignments', {}).keys())}")
            return templates.TemplateResponse("error.html", {
                "request": request,
                "message": "No assignment found. Please regenerate assignments."
            })
        
        assignment = data['assignments'][name]
        # print(f"[DEBUG] Assignment found: {name} -> {assignment}")
        
        # Get pictures for the person and their assignment
        person_pic = get_picture_path(name)
        assignment_pic = get_picture_path(assignment)
        print(f"[DEBUG] Pictures: person={person_pic}, assignment={assignment_pic}")
        
        # Mark as viewed and remove from remaining_friends (pop from internal storage)
        if name not in data.get('viewed', []):
            print(f"[DEBUG] Marking {name} as viewed")
            data.setdefault('viewed', []).append(name)
            if 'remaining_friends' in data and name in data['remaining_friends']:
                print(f"[DEBUG] Removing {name} from remaining_friends")
                try:
                    data['remaining_friends'].remove(name)
                except ValueError:
                    print(f"[DEBUG] {name} not in remaining_friends list (already removed)")
            else:
                print(f"[DEBUG] {name} not in remaining_friends (already removed or empty)")
            
            print(f"[DEBUG] Saving data...")
            try:
                save_data(data)
                print(f"[DEBUG] Data saved successfully. Viewed count: {len(data.get('viewed', []))}, Remaining: {len(data.get('remaining_friends', []))}")
            except Exception as save_error:
                print(f"[ERROR] Failed to save data: {save_error}")
                # Continue anyway - don't block the response
        
        print(f"[DEBUG] Preparing to render assignment page for {name}")
        response_data = {
            "request": request,
            "name": name,
            "assignment": assignment,
            "person_pic": person_pic,
            "assignment_pic": assignment_pic
        }
        print(f"[DEBUG] Response data prepared, rendering template...")
        response = templates.TemplateResponse("assignment.html", response_data)
        print(f"[DEBUG] Template rendered successfully")
        return response
    except Exception as e:
        print(f"[ERROR] Exception in view_assignment for {name}: {e}")
        import traceback
        traceback.print_exc()
        return templates.TemplateResponse("error.html", {
            "request": request,
            "message": f"An error occurred: {str(e)}"
        })

@app.get("/admin", response_class=HTMLResponse)
async def admin(request: Request):
    """Admin page - reset options only (no assignments shown)"""
    data = load_data()
    return templates.TemplateResponse("admin.html", {
        "request": request,
        "friends": data['friends'],
        "viewed": data['viewed']
    })

@app.post("/reset")
async def reset():
    """Reset all assignments and viewed status"""
    try:
        data = load_data()
        # Clear everything
        data['assignments'] = {}
        data['viewed'] = []
        # Set remaining_friends to empty to prevent auto-regeneration
        data['remaining_friends'] = []
        save_data(data)
        return RedirectResponse(url="/admin?reset=success", status_code=303)
    except Exception as e:
        return RedirectResponse(url="/admin?reset=error", status_code=303)

@app.post("/reset-prod")
async def reset_production():
    """Reset everything to production state - deletes data file"""
    try:
        if os.path.exists(DATA_FILE):
            os.remove(DATA_FILE)
            return RedirectResponse(url="/admin?reset_prod=success", status_code=303)
        else:
            return RedirectResponse(url="/admin?reset_prod=already_clean", status_code=303)
    except Exception as e:
        return RedirectResponse(url="/admin?reset_prod=error", status_code=303)

@app.post("/regenerate")
async def regenerate():
    """Regenerate assignments"""
    print("[DEBUG] Regenerate endpoint called")
    try:
        data = load_data()
        # print(f"[DEBUG] Loaded data: {len(data.get('friends', []))} friends")
        # print(f"[DEBUG] Current assignments: {data.get('assignments', {})}")
        
        # Generate new assignments
        new_assignments = assign_secret_santa(data['friends'])
        # print(f"[DEBUG] Generated new assignments: {new_assignments}")
        
        if not new_assignments:
            print("[ERROR] Failed to generate assignments!")
            return RedirectResponse(url="/admin?regenerate=error", status_code=303)
        
        data['assignments'] = new_assignments
        data['viewed'] = []
        data['remaining_friends'] = data['friends'][:]
        
        save_data(data)
        print("[DEBUG] Data saved successfully")
        print(f"[DEBUG] Redirecting to admin with success")
        return RedirectResponse(url="/admin?regenerate=success", status_code=303)
    except Exception as e:
        print(f"[ERROR] Exception in regenerate: {e}")
        import traceback
        traceback.print_exc()
        return RedirectResponse(url="/admin?regenerate=error", status_code=303)

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 8000))
    uvicorn.run(app, host='0.0.0.0', port=port)
