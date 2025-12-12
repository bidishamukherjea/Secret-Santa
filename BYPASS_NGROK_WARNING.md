# How to Bypass ngrok Browser Warning

Free ngrok accounts show a warning page on first visit. Here's how to skip it:

## Quick Solutions

### ✅ Method 1: Click "Visit Site" (Easiest)
Just click the **"Visit Site"** button on the ngrok warning page. This works for one-time access.

### ✅ Method 2: Browser Extension (Best for Multiple Visits)

Install a browser extension that automatically adds the `ngrok-skip-browser-warning` header:

#### Chrome/Edge:
1. Install **"ModHeader"** extension: [Chrome Web Store](https://chrome.google.com/webstore/detail/modheader/idgpnmonknjnojddfkpgkljpfnnfcklj)
2. Click the extension icon
3. Add a new header:
   - **Name:** `ngrok-skip-browser-warning`
   - **Value:** `true`
4. Enable it and refresh the page

#### Firefox:
1. Install **"Modify Headers"** extension: [Firefox Add-ons](https://addons.mozilla.org/en-US/firefox/addon/modify-headers/)
2. Add the header: `ngrok-skip-browser-warning: true`
3. Enable and refresh

### ✅ Method 3: Browser Console (One-time per session)

1. Open Developer Tools (Press `F12`)
2. Go to **Console** tab
3. Paste this code and press Enter:
   ```javascript
   fetch(window.location.href, {
       headers: {'ngrok-skip-browser-warning': 'true'}
   }).then(r => r.text()).then(html => {
       document.open();
       document.write(html);
       document.close();
   });
   ```

### ✅ Method 4: Bookmarklet (One-click solution)

Create a bookmark with this JavaScript code:

1. Create a new bookmark in your browser
2. Name it: "Skip ngrok Warning"
3. Set the URL to:
   ```javascript
   javascript:(function(){fetch(window.location.href,{headers:{'ngrok-skip-browser-warning':'true'}}).then(r=>r.text()).then(html=>{document.open();document.write(html);document.close();});})();
   ```
4. When you see the ngrok warning, click this bookmark

## Why This Happens

ngrok's free tier shows a warning page to:
- Prevent abuse
- Encourage paid plans
- Show usage statistics

The warning is shown **before** your app receives the request, so it must be bypassed client-side (in the browser).

## Paid ngrok Accounts

If you upgrade to a paid ngrok plan, the warning page is automatically removed. Check [ngrok.com/pricing](https://ngrok.com/pricing) for details.

## Share with Friends

When sharing the link, you can include these instructions or recommend they:
1. Click "Visit Site" (easiest)
2. Install ModHeader extension (best for multiple visits)

---

**Tip:** The browser extension method is the most convenient if you'll be accessing the app multiple times!

