# Smart Home Automation System (Flask Web App)

## Features
- Flask backend with session-based demo login
- Light, fan, AC and door-lock controls
- Simulated temperature and motion sensor readings
- Automatic AC ON above 30°C (can be toggled)
- Estimated energy usage and last 20 activity events

## Run locally
1. Install Python 3.10+.
2. Open a terminal in this project folder.
3. Create and activate a virtual environment (recommended):
   - Windows: `py -m venv .venv` then `.venv\\Scripts\\activate`
   - macOS/Linux: `python3 -m venv .venv` then `source .venv/bin/activate`
4. Install dependencies: `pip install -r requirements.txt`
5. Start server: `python app.py`
6. Open `http://127.0.0.1:5000` in your browser.

Demo login: `admin` / `1234`

## Important
This project currently simulates sensors and devices in Python. It does not switch real appliances.
For real IoT control, connect a supported microcontroller (for example ESP32) or home-automation hub and
replace the simulated values/device state changes in `app.py` with authenticated hardware commands.
Before deployment, change `app.secret_key`, use secure password storage, disable debug mode, and add CSRF
protection and proper access controls.
