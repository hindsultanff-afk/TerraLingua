#!/usr/bin/env python3
"""
TerraLingua Waitlist Backend Server.
Saves waitlist signups to /home/team/shared/waitlist-emails.json.
Serves both the landing page (static files) and the POST API endpoint.
"""

import json, os, re, sys
from http.server import HTTPServer, SimpleHTTPRequestHandler
from datetime import datetime
from urllib.parse import urlparse

# Configuration
EMAILS_FILE = '/home/team/shared/waitlist-emails.json'
PORT = 8080
STATIC_DIR = '/home/team/shared/templates/terralingua'

def load_emails():
    """Load existing signups from JSON file."""
    if os.path.exists(EMAILS_FILE):
        try:
            with open(EMAILS_FILE, 'r') as f:
                return json.load(f)
        except (json.JSONDecodeError, IOError):
            return []
    return []

def save_email(email, source='landing-page'):
    """Append a new signup to the JSON file with timestamp."""
    data = load_emails()
    # Check for duplicates
    for entry in data:
        if entry.get('email', '').lower() == email.lower():
            return False, 'Already signed up!'
    # Add new entry
    data.append({
        'email': email,
        'source': source,
        'timestamp': datetime.utcnow().isoformat() + 'Z'
    })
    with open(EMAILS_FILE, 'w') as f:
        json.dump(data, f, indent=2)
    return True, "You're on the list!"

class WaitlistHandler(SimpleHTTPRequestHandler):
    """HTTP request handler that serves static files and handles API requests."""
    
    def do_POST(self):
        if self.path == '/api/waitlist':
            content_length = int(self.headers.get('Content-Length', 0))
            body = self.rfile.read(content_length)
            try:
                data = json.loads(body)
                email = data.get('email', '').strip().lower()
                source = data.get('source', 'landing-page')
                
                # Validate email
                if not email or not re.match(r'[^@]+@[^@]+\.[^@]+', email):
                    self._json_response(400, {'success': False, 'error': 'Invalid email address'})
                    return
                
                is_new, message = save_email(email, source)
                self._json_response(200, {'success': is_new, 'message': message})
            except Exception as e:
                self._json_response(500, {'success': False, 'error': str(e)})
        else:
            self.send_response(404)
            self.end_headers()
            self.wfile.write(b'{"error":"Not found"}')
    
    def do_GET(self):
        # Serve static files from the TerraLingua templates directory
        if self.path.startswith('/api/'):
            self.send_response(404)
            self.end_headers()
            self.wfile.write(b'{"error":"Not found"}')
            return
        
        # Serve static files
        super().do_GET()
    
    def _json_response(self, status, data):
        self.send_response(status)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'POST, GET, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()
        self.wfile.write(json.dumps(data).encode())
    
    def do_OPTIONS(self):
        """Handle CORS preflight requests."""
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'POST, GET, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()
    
    def log_message(self, fmt, *args):
        if '/api/' in str(args[0]):
            super().log_message(fmt, *args)


if __name__ == '__main__':
    # Change to the static files directory so relative paths work
    os.chdir(STATIC_DIR)
    
    # Ensure emails file exists
    if not os.path.exists(EMAILS_FILE):
        with open(EMAILS_FILE, 'w') as f:
            json.dump([], f)
        print(f'Created {EMAILS_FILE}')
    
    server = HTTPServer(('0.0.0.0', PORT), WaitlistHandler)
    print(f'\n🚀 TerraLingua Waitlist Server')
    print(f'   Static files: {STATIC_DIR}')
    print(f'   Emails saved to: {EMAILS_FILE}')
    print(f'   POST /api/waitlist  — submit email')
    print(f'   Listening on http://0.0.0.0:{PORT}\n')
    
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print('\nServer stopped.')
        sys.exit(0)