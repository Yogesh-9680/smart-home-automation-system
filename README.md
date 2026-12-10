# 🏠 Smart Home Automation System

A web-based **Smart Home Automation System** developed using Python and Flask. This project provides a user-friendly dashboard to simulate the monitoring and control of household devices through a web interface.

The application allows users to control smart home devices, monitor simulated temperature and motion readings, enable automatic AC control, view estimated energy consumption, and track recent activities.

---

## 📌 Project Overview

The Smart Home Automation System is an educational web application developed using Python Flask, HTML, CSS, and JavaScript.

The application provides a login page and an interactive dashboard through which users can monitor and manage simulated household devices.

The system includes four devices:

- Smart Light
- Smart Fan
- Air Conditioner (AC)
- Main Door Lock

It also simulates temperature and motion sensor readings and provides automatic temperature-based AC control.

**Note:** This project is a software simulation. It does not connect to or control real household appliances or physical IoT devices.

---

## ✨ Features

### 1. Login Authentication
- Provides a login page for accessing the dashboard.
- Checks predefined username and password.
- Uses Flask session-based login.
- Displays an error message for invalid credentials.

### 2. Smart Home Dashboard
- Displays the overall status of the smart home.
- Shows the current temperature.
- Displays motion detection status.
- Shows the estimated energy consumption.
- Provides an overview of connected simulated devices.

### 3. Smart Device Control

Users can control the following devices through the web dashboard:

| Device | Function |
|---|---|
| Smart Light | Turn ON/OFF |
| Smart Fan | Turn ON/OFF |
| Air Conditioner | Turn ON/OFF |
| Main Door Lock | Lock/Unlock |

### 4. Temperature-Based Automation
- Generates simulated temperature readings between 20°C and 38°C.
- Automatically turns ON the AC when the temperature is above 30°C.
- Automatically turns OFF the AC when the temperature is 30°C or below.
- Provides an option to enable or disable automatic temperature control.
- Records automatic actions in the activity logs.

### 5. Motion Detection
- Simulates motion sensor readings.
- Displays whether motion is detected or not detected.
- Uses randomly generated values for demonstration.

### 6. Energy Consumption Report
- Calculates estimated energy usage based on the current device states.
- Displays the total estimated energy consumption.
- Uses predefined energy values for appliances.
- Displays the estimated consumption in kWh.

### 7. Activity Logs
- Records login activities.
- Records device-control operations.
- Records automatic AC control activities.
- Displays timestamps for recorded activities.
- Maintains the latest 20 activity records.

### 8. Interactive Web Interface
- Provides a modern dashboard design.
- Allows users to control devices through interactive buttons.
- Displays updated device and sensor information.
- Provides a responsive layout for different screen sizes.

---

## 🖥️ Screenshots

The following screenshots demonstrate the web interface of the Smart Home Automation System.

### 1. Login Page

![Smart Home Login Page](screenshots/login.png)

### 2. Dashboard

![Smart Home Dashboard](screenshots/dashboard.png)

### 3. Device Control and Energy Report

![Device Control and Energy Report](screenshots/device-control.png)

**Note:** Add your actual application screenshots inside the `screenshots` folder using the filenames shown above. The images will then appear automatically in this section on GitHub.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python 3 | Backend programming language |
| Flask | Web application framework |
| HTML5 | Web page structure |
| CSS3 | Styling and responsive design |
| JavaScript | Interactive dashboard functionality |
| random module | Simulated temperature and motion readings |
| datetime module | Generating activity timestamps |
| Flask Sessions | Demo login session management |

---

## 💻 System Requirements

- Python 3.10 or later
- Flask 3.x
- Windows, Linux, or macOS
- VS Code, PyCharm, or any Python-supported editor
- Modern web browser
- Internet connection is not required for local application functionality, apart from any externally loaded resources.

---

## 🚀 Installation and Execution

### Step 1: Clone the Repository

```bash
git clone https://github.com/Yogesh-9680/smart-home-automation-system.git
```

### Step 2: Open the Project Folder

```bash
cd smart-home-automation-system
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux / macOS:**
```bash
source venv/bin/activate
```

### Step 4: Install Required Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Run the Application

```bash
python app.py
```

### Step 6: Open the Web Application

Open your browser and visit:

```text
http://127.0.0.1:5000
```

The Smart Home Automation System login page will appear.

---

## 🔐 Login Credentials

The application uses predefined demonstration credentials.

| Field | Value |
|---|---|
| Username | admin |
| Password | 1234 |

**Security Note:** The credentials and Flask secret key are hard-coded for demonstration purposes. This authentication system is not suitable for production use.

---

## ⚙️ Working of the System

1. The Flask application starts and runs the local web server.
2. The user opens the application in a web browser.
3. The login page asks for the username and password.
4. Flask verifies the entered credentials.
5. After successful login, the smart home dashboard is displayed.
6. The dashboard shows simulated temperature and motion readings.
7. Users can switch the Light, Fan, and AC ON or OFF.
8. Users can lock or unlock the main door.
9. Automatic temperature control manages the AC according to the simulated temperature when automation is enabled.
10. The application calculates estimated energy consumption.
11. Device operations and automation events are recorded in activity logs.
12. The user can sign out of the application.

---

## ⚡ Estimated Energy Consumption Values

The application uses predefined values for estimating energy consumption.

| Device | Predefined Value |
|---|---:|
| Smart Light | 0.06 kWh |
| Smart Fan | 0.08 kWh |
| Air Conditioner | 1.20 kWh |
| Main Door Lock | 0.00 kWh |

The application calculates the estimated total using the predefined values of devices that are currently ON.

**Note:** These values are fixed estimates for demonstration. The application does not measure actual electricity consumption or calculate energy usage based on operating duration.

---

## 📁 Project Structure

```text
smart-home-automation-system/
│
├── app.py
├── requirements.txt
├── README.md
│
├── templates/
│   └── index.html
│
├── screenshots/
│   ├── login.png
│   ├── dashboard.png
│   └── device-control.png
│
├── smart home automation system.py
└── smart home automation system output.pdf
```

**Note:** The `templates` and `screenshots` folders should be created in the repository. Move `index.html` into the `templates` folder so Flask can load it correctly. The original Python console application and its output PDF are also retained in the repository.

---

## 🎯 Learning Objectives

This project helps in understanding:

- Python programming fundamentals.
- Flask web application development.
- Backend and frontend integration.
- HTML and CSS for web page development.
- JavaScript for interactive user interfaces.
- Flask routing and API endpoints.
- Session-based authentication.
- Device-state management.
- Random number generation.
- Activity logging and timestamps.
- Basic automation concepts.
- Responsive web interface development.

---

## ⚠️ Limitations

- The application is a software-based simulation.
- No physical IoT devices are connected.
- Temperature and motion readings are randomly generated.
- Login credentials are hard-coded.
- The Flask secret key is configured in the source code.
- Device states and activity logs are stored in memory.
- Data may reset when the application restarts.
- Energy consumption is based on predefined estimates.
- The Flask development server is intended for local testing, not production deployment.

---

## 🔮 Future Scope

The project can be enhanced in the future through:

- Integration with ESP32 or Raspberry Pi.
- Connection to real smart home appliances.
- Real-time temperature and motion sensors.
- Wi-Fi-based device communication.
- Secure user authentication and password hashing.
- Database integration for permanent data storage.
- Real-time energy monitoring.
- Mobile application for remote device control.
- Scheduling and advanced automation features.
- Cloud-based smart home monitoring.

---

## 🎓 Project Purpose

This project is developed for educational purposes to understand the basic concepts of smart home automation and web application development.

It demonstrates how Python, Flask, HTML, CSS, and JavaScript can be integrated to create an interactive web-based system for household device monitoring and control.

---

## 👨‍💻 Author

**Yogesh Gupta**

**B.Tech – Computer Science and Engineering**

**Project:** Smart Home Automation System

**GitHub Profile:** [Yogesh-9680](https://github.com/Yogesh-9680)

---

## 🔗 GitHub Repository

[Smart Home Automation System](https://github.com/Yogesh-9680/smart-home-automation-system)

---

**Thank you for visiting this project!**
