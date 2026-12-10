from datetime import datetime
from functools import wraps
import random
from flask import Flask, jsonify, render_template, request, session

app = Flask(__name__)
app.secret_key = "change-this-secret-key-before-deployment"

# Demo-only credentials. For a real deployment, store hashed passwords in a database.
USERNAME = "admin"
PASSWORD = "1234"

DEVICES = {
    "light": {"name": "Living room light", "icon": "💡", "on": False, "energy": 0.06, "desc": "Smart lighting", "lock": False},
    "fan":   {"name": "Ceiling fan", "icon": "🌀", "on": False, "energy": 0.08, "desc": "Air circulation", "lock": False},
    "ac":    {"name": "Air conditioner", "icon": "❄️", "on": False, "energy": 1.20, "desc": "Climate control", "lock": False},
    "door":  {"name": "Main door lock", "icon": "🔒", "on": True, "energy": 0.00, "desc": "Home security", "lock": True},
}
temperature = 26
motion = False
auto_mode = True
activity_logs = []

def log(message):
    activity_logs.insert(0, {
        "message": message,
        "time": datetime.now().astimezone().strftime("%b %d, %I:%M:%S %p")
    })
    del activity_logs[20:]

def login_required(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        if not session.get("logged_in"):
            return jsonify(error="Please sign in first."), 401
        return fn(*args, **kwargs)
    return wrapper

def snapshot():
    energy = sum(d["energy"] for d in DEVICES.values() if d["on"])
    return {
        "devices": DEVICES,
        "temperature": temperature,
        "motion": motion,
        "auto_mode": auto_mode,
        "energy": round(energy, 2),
        "logs": activity_logs,
    }

@app.get("/")
def home():
    return render_template("index.html")

@app.post("/api/login")
def api_login():
    data = request.get_json(silent=True) or {}
    if data.get("username") == USERNAME and data.get("password") == PASSWORD:
        session["logged_in"] = True
        log("Administrator signed in.")
        return jsonify(ok=True)
    return jsonify(error="Invalid username or password."), 401

@app.post("/api/logout")
def api_logout():
    session.clear()
    return jsonify(ok=True)

@app.get("/api/state")
@login_required
def api_state():
    global temperature, motion
    # Demo sensor readings: replace these with real sensor values when hardware is connected.
    temperature = random.randint(20, 38)
    motion = random.random() > 0.72
    if auto_mode:
        should_ac_be_on = temperature > 30
        if DEVICES["ac"]["on"] != should_ac_be_on:
            DEVICES["ac"]["on"] = should_ac_be_on
            log(f"Automatic temperature control: AC turned {'ON' if should_ac_be_on else 'OFF'} at {temperature}°C.")
    return jsonify(snapshot())

@app.post("/api/device/<device_name>")
@login_required
def api_device(device_name):
    if device_name not in DEVICES:
        return jsonify(error="Unknown device."), 404
    device = DEVICES[device_name]
    device["on"] = not device["on"]
    state = ("LOCKED" if device["on"] else "UNLOCKED") if device["lock"] else ("ON" if device["on"] else "OFF")
    log(f"{device['name']} turned {state}.")
    return jsonify(snapshot())

@app.post("/api/automation")
@login_required
def api_automation():
    global auto_mode
    data = request.get_json(silent=True) or {}
    auto_mode = bool(data.get("enabled", True))
    log("Temperature automation " + ("enabled." if auto_mode else "disabled."))
    return jsonify(snapshot())

if __name__ == "__main__":
    log("Smart Home backend started.")
    app.run(host="127.0.0.1", port=5000, debug=True)
