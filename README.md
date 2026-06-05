# TerraLingua

Language immersion through travel. Learn a language by living it.

## 🚀 Deployment

### Option 1: GitHub Pages (Free Static Hosting)
1. Go to repo Settings → Pages
2. Set Source: **Deploy from branch**, Branch: `main`, folder: `/ (root)`
3. Site will be live at `https://hindsultanff-afk.github.io/TerraLingua/`
4. **Note:** The waitlist API requires a server runtime — use Netlify/Vercel for full functionality

### Option 2: Netlify (Recommended)
1. Push to GitHub → Go to [netlify.com](https://netlify.com) → Add site → Import from GitHub
2. Select repo, Publish directory: `/`
3. **For waitlist API:** Create `netlify/functions/waitlist.js` or run `backend/server.py` separately

### Option 3: Vercel
1. Import repo → Framework: Other → Root: `/` → Deploy

### Option 4: Run Full Backend Locally
```bash
cd backend && python3 server.py
# Serves: http://0.0.0.0:8080
```

## 📁 Structure
```
index.html, become-a-guide.html, templates/terralingua/images/ (6 images), backend/ (server.py, README.md), waitlist-emails.json
```

## 📡 API
| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/waitlist` | POST | Submit `{"email":"user@example.com"}` |

## 🔧 GA4
Replace `G-XXXXXXXXXX` in `index.html` with your GA4 Measurement ID.