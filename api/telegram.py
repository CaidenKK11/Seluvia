from http.server import BaseHTTPRequestHandler
import json, os, urllib.request

ALLOWED_USER_ID = int(os.environ.get("6343246901", "0"))
SUPABASE_URL = os.environ.get("https://vinyamszqxzcjcssjaac.supabase.co")
SUPABASE_KEY = os.environ.get("eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InZpbnlhbXN6cXh6Y2pjc3NqYWFjIiwicm9sZSI6InNlcnZpY2Vfcm9sZSIsImlhdCI6MTc5NzI2NDUyMiwiZXhwIjoyMTEyODQwNTIyfQ.O4uVea9LMW0_wr7swTJfOdKM6KaGH1KeUb1yjblBbec")
BOT_TOKEN = os.environ.get("9271735324:AAGbFdJ8lDAJwYZvbRdQeCqnqgCJyhnpmWM")

def send_reply(chat_id, text):
    if not BOT_TOKEN:
        return
    req = urllib.request.Request(
        f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage",
        data=json.dumps({"chat_id": chat_id, "text": text}).encode(),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    urllib.request.urlopen(req)

class handler(BaseHTTPRequestHandler):
    def do_POST(self):
        length = int(self.headers.get("content-length", 0))
        update = json.loads(self.rfile.read(length))
        msg = update.get("message", {})
        user_id = msg.get("from", {}).get("id")
        chat_id = msg.get("chat", {}).get("id")
        text = msg.get("text", "")

        if user_id != ALLOWED_USER_ID:
            self.send_response(200)
            self.end_headers()
            return

        if text.startswith("/banner "):
            new_banner = text.replace("/banner ", "", 1).strip()
            req = urllib.request.Request(
                f"{SUPABASE_URL}/rest/v1/site_config?key=eq.banner",
                data=json.dumps({"value": new_banner}).encode(),
                headers={
                    "apikey": SUPABASE_KEY,
                    "Authorization": f"Bearer {SUPABASE_KEY}",
                    "Content-Type": "application/json",
                },
                method="PATCH",
            )
            urllib.request.urlopen(req)
            send_reply(chat_id, f"Banner updated to: {new_banner}")

        self.send_response(200)
        self.end_headers()