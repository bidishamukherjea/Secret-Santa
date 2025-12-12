# How to Host Your Secret Santa App

There are several ways to host your FastAPI app so others can access it via a link. Here are the best options:

## Option 1: ngrok (Recommended - Quick & Free)

**Perfect for sharing from your laptop!** ngrok creates a secure tunnel from your local server to the internet.

### Quick Start:

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Get ngrok authtoken:**
   - Sign up at [ngrok.com](https://ngrok.com) (free)
   - Get your authtoken from the dashboard
   - Run: `ngrok config add-authtoken YOUR_AUTHTOKEN`

3. **Run with ngrok:**
   ```bash
   python start_with_ngrok.py
   ```

4. **Share the public URL!** You'll get a link like `https://abc123.ngrok-free.app`

**See [NGROK_SETUP.md](NGROK_SETUP.md) for detailed instructions.**

---

## Option 2: Local Network (Quick & Free - Same WiFi Only)

If everyone is on the same WiFi network, you can share your local IP address.

### Steps:

1. **Find your local IP address:**
   - **Windows**: Open Command Prompt and type `ipconfig`, look for "IPv4 Address"
   - **Mac/Linux**: Open Terminal and type `ifconfig` or `ip addr`, look for your network interface

2. **Run the app:**
   ```bash
   python app.py
   ```

3. **Share the link:**
   - Your link will be: `http://YOUR_IP_ADDRESS:8000`
   - Example: `http://192.168.1.100:8000`
   - Share this link with others on the same WiFi

**Note:** You may need to allow the app through Windows Firewall when prompted.

---

## Option 3: Railway (Free Tier Available)

Railway is easy to use and offers a free tier. Your app gets a public URL.

### Steps:

1. **Sign up** at [railway.app](https://railway.app) (use GitHub to sign in)

2. **Create a new project:**
   - Click "New Project"
   - Select "Deploy from GitHub repo" (connect your GitHub account if needed)
   - Or select "Empty Project" and connect later

3. **Deploy:**
   - If using GitHub: Push your code to a GitHub repository, then select it in Railway
   - If using Empty Project: Click "Add Service" → "GitHub Repo" → Select your repo
   - Railway will auto-detect it's a Python app

4. **Configure:**
   - Railway will automatically detect `requirements.txt` and `Procfile`
   - No additional configuration needed!

5. **Get your link:**
   - Once deployed, Railway gives you a public URL like: `https://your-app-name.up.railway.app`
   - Share this link with anyone!

**Free Tier:** 500 hours/month, $5 credit

---

## Option 4: Render (Free Tier Available)

Render is another great option with a free tier.

### Steps:

1. **Sign up** at [render.com](https://render.com) (use GitHub to sign in)

2. **Create a new Web Service:**
   - Click "New +" → "Web Service"
   - Connect your GitHub repository
   - Or use "Public Git repository" and paste your repo URL

3. **Configure:**
   - **Name:** Choose a name (e.g., "secret-santa")
   - **Environment:** Python 3
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `python app.py`
   - **Plan:** Free

4. **Deploy:**
   - Click "Create Web Service"
   - Render will build and deploy your app
   - First deployment takes a few minutes

5. **Get your link:**
   - Your app will be at: `https://your-app-name.onrender.com`
   - Share this link!

**Free Tier:** Spins down after 15 minutes of inactivity (wakes up on first request)

---

## Option 5: PythonAnywhere (Free Tier Available)

Great for Python apps, very beginner-friendly.

### Steps:

1. **Sign up** at [pythonanywhere.com](https://www.pythonanywhere.com) (free account)

2. **Upload your files:**
   - Go to "Files" tab
   - Upload `app.py`, `requirements.txt`, `Procfile`, and the `templates/` folder
   - Create the `templates` folder if needed

3. **Open a Bash console:**
   - Go to "Consoles" tab
   - Click "Bash"

4. **Install dependencies:**
   ```bash
   pip3.10 install --user flask
   ```

5. **Create a Web App:**
   - Go to "Web" tab
   - Click "Add a new web app"
   - Choose "Flask"
   - Select Python 3.10
   - Enter the path to your `app.py` file

6. **Configure WSGI file:**
   - Click on the WSGI configuration file link
   - Replace the content with:
   ```python
   import sys
   path = '/home/yourusername/secret-santa'
   if path not in sys.path:
       sys.path.append(path)
   
   from app import app as application
   ```

7. **Reload:**
   - Go back to "Web" tab
   - Click the green "Reload" button
   - Your app will be at: `https://yourusername.pythonanywhere.com`

**Free Tier:** Limited to 1 web app, must be accessed at least once every 3 months

---

## Option 6: Fly.io (Free Tier Available)

Good for more control and global deployment.

### Steps:

1. **Install Fly CLI:**
   ```bash
   # Windows (PowerShell)
   iwr https://fly.io/install.ps1 -useb | iex
   ```

2. **Sign up:** `fly auth signup`

3. **Initialize:**
   ```bash
   fly launch
   ```
   - Follow prompts (choose app name, region, etc.)

4. **Deploy:**
   ```bash
   fly deploy
   ```

5. **Get your link:**
   - Your app will be at: `https://your-app-name.fly.dev`

---

## Quick Comparison

| Service | Free Tier | Ease of Use | Public URL | Best For |
|---------|-----------|-------------|------------|----------|
| **ngrok** | ✅ Free | ⭐⭐⭐⭐⭐ | ✅ Yes | Sharing from laptop |
| **Local Network** | ✅ Free | ⭐⭐⭐⭐⭐ | ❌ Same WiFi only | Quick testing |
| **Railway** | ✅ Yes | ⭐⭐⭐⭐⭐ | ✅ Yes | Permanent cloud hosting |
| **Render** | ✅ Yes | ⭐⭐⭐⭐ | ✅ Yes | Simple deployment |
| **PythonAnywhere** | ✅ Yes | ⭐⭐⭐ | ✅ Yes | Python-focused |
| **Fly.io** | ✅ Yes | ⭐⭐⭐ | ✅ Yes | More control |

---

## Recommended: ngrok for Quick Sharing

**For sharing from your laptop right now:** Use **ngrok** - it's the fastest way to get a public URL!

**For permanent hosting:** Use **Railway** or **Render** - both offer free tiers and easy GitHub integration.

