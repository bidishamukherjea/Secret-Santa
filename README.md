# Secret Santa Web Application

A beautiful web-based Secret Santa assignment system that stores friend lists and tracks who has viewed their assignments.

## Features

- 🎅 **Web-based interface** - Easy to use from any device
- 💾 **Persistent storage** - Friends list and assignments stored in JSON
- 👀 **View tracking** - Automatically removes people from the list after they view their assignment
- 🎨 **Modern UI** - Beautiful gradient design with smooth animations
- 📸 **Picture support** - Display profile pictures for each person

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the application locally:
```bash
python app.py
```

3. Open your browser and navigate to:
```
http://localhost:8000
```

## Quick Start with ngrok (Share with Anyone!)

Want to share your app with friends who aren't on the same WiFi? Use ngrok!

1. **Get ngrok authtoken** from [ngrok.com](https://ngrok.com) (free signup)
2. **Set authtoken:**
   ```bash
   ngrok config add-authtoken YOUR_AUTHTOKEN
   ```
3. **Run with ngrok:**
   ```bash
   python start_with_ngrok.py
   ```
4. **Share the public URL** that appears!

See [NGROK_SETUP.md](NGROK_SETUP.md) for detailed instructions.

## How It Works

1. **Home Page** (`/`): Shows a list of all friends with their pictures
2. **View Assignment** (`/view/<name>`): When someone clicks their name, they see their Secret Santa assignment and are automatically removed from the available list

## Data Storage

All data is stored in `secret_santa_data.json`:
- `friends`: List of all friends
- `assignments`: Dictionary mapping givers to receivers
- `viewed`: List of people who have already viewed their assignment

## Pictures

The app displays pictures from the `Pics/` folder:
- Place images in the `Pics/` folder
- Name files matching the person's name (e.g., `Bidisha.jpg`, `Kapil.jpg`)
- Supported formats: `.jpg`, `.jpeg`, `.png`, `.gif`
- Case-insensitive matching (e.g., `BIDISHA.jpg` or `bidisha.jpg` both work)
- If a picture doesn't exist for a person, their name will still display without an image

## Notes

- All names stay on the home page, but people are removed from internal storage after viewing
- If someone clicks their name twice, they'll see an error message
- Assignments are generated automatically when the app first runs
- To reset, use the admin panel at `/admin` or delete `secret_santa_data.json`

## Production Reset

To reset the app for production deployment:

### Option 1: Admin Panel (Recommended)
1. Go to `/admin` in your browser
2. Click **"Reset for Production"** button

### Option 2: Delete Data File Manually
```bash
# Delete the data file
rm secret_santa_data.json  # Linux/Mac
del secret_santa_data.json  # Windows
```

## Customizing Friends List

### Method 1: Environment Variable
Set the `SECRET_SANTA_FRIENDS` environment variable:
```bash
# Windows PowerShell
$env:SECRET_SANTA_FRIENDS="Alice,Bob,Charlie,Diana"

# Linux/Mac
export SECRET_SANTA_FRIENDS="Alice,Bob,Charlie,Diana"
```

### Method 2: Edit Code
Edit `app.py` line 34 in the `get_initial_friends()` function to change the default list.

## Hosting

Want to share your app with others? See [HOSTING.md](HOSTING.md) for detailed instructions on:
- Local network hosting (same WiFi)
- Railway (recommended - easiest cloud option)
- Render (free tier available)
- PythonAnywhere
- Fly.io

Quick start: Push to GitHub and deploy on Railway or Render for a free public URL!

