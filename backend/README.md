# TerraLingua Waitlist Backend

A simple Python HTTP server that captures waitlist signup emails from the TerraLingua landing page form and saves them to a JSON file.

## 📁 Files

| File | Purpose |
|------|---------|
| `server.py` | HTTP server — serves static files + API endpoint |
| `/home/team/shared/waitlist-emails.json` | Email storage (auto-created) |

## 🚀 Running

```bash
cd /home/team/shared/backend
python3 server.py
```

Server starts on **http://0.0.0.0:8080**

## 📡 API

### POST /api/waitlist

Submit a waitlist signup:

```bash
curl -X POST http://localhost:8080/api/waitlist \
  -H "Content-Type: application/json" \
  -d '{"email": "user@example.com", "source": "landing-page"}'
```

**Response (success):**
```json
{"success": true, "message": "You're on the list!"}
```

**Response (duplicate):**
```json
{"success": false, "message": "Already signed up!"}
```

## 💾 Data Storage

Emails are stored in `/home/team/shared/waitlist-emails.json`:

```json
[
  {
    "email": "user@example.com",
    "source": "landing-page",
    "timestamp": "2026-06-04T01:30:00.000Z"
  }
]
```

## 🔧 Maintenance

- **View all signups:** Open `/home/team/shared/waitlist-emails.json`
- **Clear data:** Delete the file, it will be recreated on next server start
- **Change port:** Edit `PORT = 8080` in `server.py`

## 📋 Requirements

- Python 3.x (standard library, no pip packages needed)