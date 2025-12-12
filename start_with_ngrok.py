"""
Script to start FastAPI app and ngrok tunnel automatically
"""
import subprocess
import time
import sys
import os
from pyngrok import ngrok, conf

# Try to import requests for health check (optional)
try:
    import requests
    HAS_REQUESTS = True
except ImportError:
    HAS_REQUESTS = False

# Check for authtoken
print("🔍 Checking ngrok configuration...")
authtoken = os.environ.get('NGROK_AUTHTOKEN')
if not authtoken:
    # Try to get from ngrok config
    try:
        ngrok_config = conf.get_default()
        if not ngrok_config or not ngrok_config.get('auth_token'):
            print("⚠️  ngrok authtoken not found!")
            print("\n📝 To set up ngrok:")
            print("1. Sign up at https://ngrok.com (free)")
            print("2. Get your authtoken from https://dashboard.ngrok.com/get-started/your-authtoken")
            print("3. Run: ngrok config add-authtoken YOUR_AUTHTOKEN")
            print("   OR set environment variable: $env:NGROK_AUTHTOKEN='YOUR_AUTHTOKEN'")
            print("\nAlternatively, you can set it now:")
            token = input("Enter your ngrok authtoken (or press Enter to exit): ").strip()
            if token:
                conf.get_default().auth_token = token
                conf.get_default().save()
            else:
                print("❌ Cannot proceed without authtoken. Exiting.")
                sys.exit(1)
    except:
        print("⚠️  Could not check ngrok config. Make sure ngrok is installed: pip install pyngrok")

# Start FastAPI app in background
print("\n🚀 Starting FastAPI server on port 8000...")
uvicorn_process = subprocess.Popen(
    [sys.executable, "-m", "uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"],
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE
)

# Wait a moment for the server to start
time.sleep(3)

# Start ngrok tunnel
print("🌐 Starting ngrok tunnel...")
try:
    # Check if server is actually running (optional check)
    if HAS_REQUESTS:
        try:
            response = requests.get("http://localhost:8000", timeout=2)
        except:
            print("⚠️  Warning: FastAPI server may not be ready yet. Waiting a bit longer...")
            time.sleep(2)
    
    # Open a tunnel to localhost:8000
    public_url = ngrok.connect(8000)
    print(f"\n{'='*60}")
    print(f"✅ Your app is now live!")
    print(f"{'='*60}")
    print(f"📱 Public URL: {public_url}")
    print(f"🔗 Share this link with anyone: {public_url}")
    print(f"\n💡 Note: Free ngrok URLs change each time you restart.")
    print(f"⚠️  Keep this window open while people are using the app!")
    print(f"\n📝 Browser Warning Bypass:")
    print(f"   Users will see a warning page on first visit.")
    print(f"   Options: Click 'Visit Site' OR use browser extension")
    print(f"   See BYPASS_NGROK_WARNING.md for detailed instructions")
    print(f"\n⚠️  If you see ERR_NGROK_3200:")
    print(f"   - The tunnel may have disconnected")
    print(f"   - Restart this script to reconnect")
    print(f"🛑 Press Ctrl+C to stop both the server and ngrok tunnel\n")
    print(f"{'='*60}\n")
    
    # Keep the script running and show status
    print("💡 TIP: Keep this window open! Closing it will disconnect the tunnel.")
    print("💡 If you see ERR_NGROK_3200, restart this script.\n")
    print("⚠️  Note: Free ngrok may have connection drops. The script will auto-reconnect.\n")
    
    tunnel_url = str(public_url)
    reconnect_count = 0
    
    try:
        # Wait for process, but also check periodically
        while True:
            # Check if uvicorn is still running
            if uvicorn_process.poll() is not None:
                print("\n❌ FastAPI server stopped unexpectedly!")
                print("💡 Restarting server...")
                uvicorn_process = subprocess.Popen(
                    [sys.executable, "-m", "uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"],
                    stdout=subprocess.PIPE,
                    stderr=subprocess.PIPE
                )
                time.sleep(3)
                print("✅ Server restarted!")
            
            # Check ngrok tunnel status and reconnect if needed
            try:
                tunnels = ngrok.get_tunnels()
                if not tunnels:
                    reconnect_count += 1
                    print(f"\n⚠️  ngrok tunnel disconnected! (Reconnect #{reconnect_count})")
                    print("🔄 Reconnecting...")
                    try:
                        # Kill any existing ngrok processes
                        ngrok.kill()
                        time.sleep(1)
                        # Create new tunnel
                        public_url = ngrok.connect(8000)
                        tunnel_url = str(public_url)
                        print(f"✅ Reconnected! New URL: {tunnel_url}")
                        print("📋 Share this updated URL with your friends!")
                    except Exception as reconnect_error:
                        print(f"❌ Reconnection failed: {reconnect_error}")
                        print("💡 You may need to restart this script manually")
                else:
                    # Tunnel exists, verify it's working
                    current_url = str(tunnels[0].public_url)
                    if current_url != tunnel_url:
                        tunnel_url = current_url
                        print(f"\n🔄 Tunnel URL changed: {tunnel_url}")
            except Exception as check_error:
                # If check fails, try to reconnect
                reconnect_count += 1
                if reconnect_count <= 3:  # Limit reconnection attempts
                    print(f"\n⚠️  Connection check failed. Attempting reconnect #{reconnect_count}...")
                    try:
                        ngrok.kill()
                        time.sleep(2)
                        public_url = ngrok.connect(8000)
                        tunnel_url = str(public_url)
                        print(f"✅ Reconnected! URL: {tunnel_url}")
                        reconnect_count = 0  # Reset counter on success
                    except:
                        print("❌ Reconnection failed. Please restart the script.")
                else:
                    print("\n❌ Multiple reconnection failures. Please restart the script manually.")
                    print(f"   Last known URL: {tunnel_url}")
            
            time.sleep(15)  # Check every 15 seconds
            
    except KeyboardInterrupt:
        print("\n\n🛑 Shutting down...")
        try:
            ngrok.kill()
        except:
            pass
        try:
            uvicorn_process.terminate()
        except:
            pass
        print("✅ Stopped!")
        
except Exception as e:
    print(f"\n❌ Error starting ngrok: {e}")
    print("\n💡 Troubleshooting ERR_NGROK_3200:")
    print("1. Make sure both FastAPI and ngrok are running")
    print("2. Check if port 8000 is available: netstat -an | findstr :8000")
    print("3. Restart this script to reconnect the tunnel")
    print("4. Verify authtoken: ngrok config add-authtoken YOUR_TOKEN")
    print("5. Check ngrok status: https://dashboard.ngrok.com/endpoints")
    uvicorn_process.terminate()
    sys.exit(1)

