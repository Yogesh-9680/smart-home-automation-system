# 🏠 Smart Home Automation System

A web-based Smart Home Automation System developed using Python and Flask. This project provides an interactive dashboard to monitor and control simulated home appliances, view sensor readings, manage automatic temperature control, and track estimated energy consumption.

## 📌 Project Overview

The Smart Home Automation System demonstrates the basic concept of home automation through a web application.

Users can log in to the dashboard and control household devices such as lights, fans, air conditioners, and a main door lock. The application also simulates temperature and motion sensor readings and displays estimated energy usage and recent activity logs.

## ✨ Features

- **User Login:** Login interface with demo credentials.
- **Device Control:** Turn lights, fans, and AC ON or OFF.
- **Door Lock Control:** Lock and unlock the main door.
- **Temperature Monitoring:** View simulated room temperature.
- **Motion Detection:** Monitor simulated motion sensor status.
- **Automatic Temperature Control:** Automatically turns the AC ON when temperature exceeds 30°C.
- **Automation Toggle:** Enable or disable automatic AC control.
- **Energy Estimation:** View estimated energy consumption of devices.
- **Activity Logs:** View the latest 20 system activities.
- **Interactive Dashboard:** Simple web interface for monitoring and controlling devices.

## 🖥️ Screenshots

### 1. Login Page

![Login Page](Login.png)

### 2. Smart Home Dashboard

![Dashboard](Dashboard.png)

### 3. Device Control

![Device Control](Device-control.png)

### 4. Energy Report

![Energy Report](Energy-Report.png)

### 5. Activity Logs

![Activity Logs](Activity-Logs.png)

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web framework |
| HTML5 | Frontend structure |
| CSS3 | Styling and layout |
| JavaScript | Dashboard interactions |

## ⚙️ Requirements

- Python 3.10 or above
- Flask
- Web browser
- Git (optional)

## 🚀 Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/Yogesh-9680/smart-home-automation-system.git
cd smart-home-automation-system
```

### Step 2: Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment on Windows:

```bash
venv\Scripts\activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Prepare the Flask Template Folder

Flask normally looks for HTML templates inside a folder named `templates`.

Create the folder:

```bash
mkdir templates
```

Move `index.html` into the `templates` folder.

The relevant project structure should look like this:

```text
smart-home-automation-system/
│
├── app.py
├── requirements.txt
├── README.md
├── templates/
│   └── index.html
│
├── Login.png
├── Dashboard.png
├── Device-control.png
├── Energy-Report.png
├── Activity-Logs.png
│
├── smart home automation system.py
└── smart home automation system output.pdf
```

### Step 5: Run the Application

```bash
python app.py
```

### Step 6: Open in Browser

Open the following address:

```text
http://127.0.0.1:5000
```

## 🔐 Demo Login Credentials

| Field | Value |
|---|---|
| Username | admin |
| Password | 1234 |

**Note:** These are demonstration credentials.

## 🔄 How the System Works

1. Open the application in a web browser.
2. Enter the demo login credentials.
3. Access the smart home dashboard.
4. Monitor temperature and motion sensor readings.
5. Control the light, fan, AC, and door lock.
6. Enable or disable automatic temperature control.
7. View estimated energy consumption and recent activity logs.

## 🌡️ Automatic Temperature Control

The system provides simulated temperature-based AC automation.

- When the temperature exceeds 30°C, the AC automatically turns ON.
- When the temperature is 30°C or below, the AC automatically turns OFF.
- Automatic control can be enabled or disabled from the dashboard.

## ⚡ Energy Usage Estimation

The application displays predefined estimated energy values for devices.

| Device | Estimated Energy Value |
|---|---:|
| Light | 0.06 kWh |
| Fan | 0.08 kWh |
| Air Conditioner | 1.20 kWh |
| Main Door Lock | 0.00 kWh |

These values are for demonstration purposes and are not actual electricity meter readings.

## 📁 Project Files

| File | Description |
|---|---|
| `app.py` | Flask backend and application logic |
| `index.html` | Frontend login and dashboard interface |
| `requirements.txt` | Python dependencies |
| `Login.png` | Login page screenshot |
| `Dashboard.png` | Dashboard screenshot |
| `Device-control.png` | Device control screenshot |
| `Energy-Report.png` | Energy report screenshot |
| `Activity-Logs.png` | Activity logs screenshot |
| `smart home automation system.py` | Original Python console-based project |
| `smart home automation system output.pdf` | Project output document |

## ⚠️ Limitations

- The project currently simulates device controls and sensor readings.
- It does not directly control physical home appliances.
- Temperature and motion readings are simulated.
- Energy consumption values are estimated.
- Demo credentials and the Flask secret key must be secured before deployment.
- Application state and activity logs may reset when the server restarts.

## 🔮 Future Enhancements

- Integration with ESP32 or Arduino.
- Real-time IoT sensor monitoring.
- Mobile application integration.
- Voice-controlled home automation.
- Database integration for storing device states and activity logs.
- Secure user authentication.
- Real electricity consumption monitoring.

## 🎯 Learning Outcomes

- Understanding Python and Flask web development.
- Building an interactive web dashboard.
- Understanding frontend and backend communication.
- Implementing device control logic.
- Learning basic home automation concepts.
- Simulating sensor readings and automation.

## 👨‍💻 Author

**Yogesh Gupta**

B.Tech – Computer Science and Engineering

GitHub: [Yogesh-9680](https://github.com/Yogesh-9680)

## 🔗 Project Repository

[Smart Home Automation System](https://github.com/Yogesh-9680/smart-home-automation-system)

---

⭐ If you find this project useful, feel free to star the repository.
