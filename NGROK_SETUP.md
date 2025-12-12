# FastAPI + ngrok Setup Guide

This guide will help you expose your Secret Santa app to the internet using ngrok.

## Step 1: Install ngrok

### Option A: Using pip (Recommended)
```bash
pip install pyngrok
```

### Option B: Download ngrok directly
1. Go to [ngrok.com](https://ngrok.com) and sign up (free)
2. Download ngrok for Windows
3. Extract the `ngrok.exe` file
4. Add it to your PATH or place it in your project folder

## Step 2: Get Your ngrok Authtoken

1. Sign up/login at [ngrok.com](https://dashboard.ngrok.com/get-started/your-authtoken)
2. Copy your authtoken from the dashboard
3. Run this command in PowerShell/Command Prompt:
   ```bash
   ngrok config add-authtoken YOUR_AUTHTOKEN_HERE
   ```
   
   Or if using pyngrok, set it as an environment variable:
   ```powershell
   $env:NGROK_AUTHTOKEN="YOUR_AUTHTOKEN_HERE"
   ```

## Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

## Step 4: Run the App with ngrok

### Easy Way (Automatic):
```bash
python start_with_ngrok.py
```

This script will:
- ✅ Start your FastAPI server
- ✅ Start ngrok tunnel automatically
- ✅ Show you the public URL
- ✅ Stop both when you press Ctrl+C

### Manual Way:

**Terminal 1 - Start FastAPI:**
```bash
python app.py
```
or
```bash
uvicorn app:app --host 0.0.0.0 --port 8000
```

**Terminal 2 - Start ngrok:**
```bash
ngrok http 8000
```

## Step 5: Share Your Link!

After starting, you'll get a URL like:
```
https://abc123.ngrok-free.app
```

**Share this link with anyone!** They can access your Secret Santa app from anywhere in the world.

## Important Notes

⚠️ **Free ngrok URLs:**
- Change every time you restart ngrok (unless you have a paid plan)
- Have a warning page on first visit (users click "Visit Site")
- Are perfect for temporary sharing

## Bypassing the Browser Warning

Free ngrok accounts show a warning page on first visit. 

**📖 See [BYPASS_NGROK_WARNING.md](BYPASS_NGROK_WARNING.md) for complete instructions!**

Quick options:
- ✅ Click "Visit Site" button (easiest)
- ✅ Install ModHeader browser extension (best for multiple visits)
- ✅ Use browser console script (one-time per session)

**Note:** The warning bypass must be done client-side (in the browser). Server-side solutions won't work because ngrok intercepts the request before it reaches your app.

💡 **Tips:**
- Keep the terminal/script running while people are using the app
- The URL stays active as long as ngrok is running
- You can see all requests in the ngrok dashboard

## Troubleshooting

### ERR_NGROK_3200 - Endpoint Offline

**Quick Fix:**
```bash
python start_with_ngrok.py
```

**What causes it:**
- Terminal window was closed
- Script was interrupted (Ctrl+C)
- Computer went to sleep
- Network disconnected
- FastAPI server crashed
- **Heartbeat timeout** (free tier limitation - connection drops)

**Solution:**
1. Restart the script: `python start_with_ngrok.py`
   - The script now auto-reconnects on connection drops
2. Or start manually (2 terminals):
   - Terminal 1: `python app.py`
   - Terminal 2: `ngrok http 8000`

**About Heartbeat Timeouts:**
- Free ngrok accounts may experience connection drops
- The script will automatically attempt to reconnect
- If reconnection fails, restart the script manually
- Error messages like "heartbeat timeout" are normal for free tier

**Prevention:**
- ✅ Keep terminal window open
- ✅ Don't close terminal while people are using the app
- ✅ Keep computer awake
- ✅ Stable internet connection helps reduce drops

### Other Common Issues

**"ngrok not found" error:**
- Install: `pip install pyngrok`
- Or download ngrok.exe and add to PATH

**"Authtoken not set" error:**
- Run: `ngrok config add-authtoken YOUR_TOKEN`
- Or set: `$env:NGROK_AUTHTOKEN="YOUR_TOKEN"`

**Port already in use:**
- Change port in `app.py` from 8000 to another port
- Update: `ngrok http NEW_PORT`

**Can't access from other devices:**
- Make sure both FastAPI and ngrok are running
- Share the ngrok URL (not localhost)
- **Important:** Keep terminal open - closing it disconnects the tunnel!

## Alternative: Use ngrok Web Interface

1. Start your FastAPI app: `python app.py`
2. Go to [ngrok.com](https://dashboard.ngrok.com)
3. Click "Add a tunnel" → "HTTP"
4. Set local port to `8000`
5. Click "Create tunnel" and "Start"
6. Copy the public URL

---

**That's it!** Your app is now accessible worldwide! 🌍

