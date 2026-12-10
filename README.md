# 🏠 Smart Home Automation System

A Python-based Smart Home Automation System that simulates the control and monitoring of household devices through a simple menu-driven console application.

This project demonstrates the basic concepts of home automation using Python programming. It allows users to control different household devices, view their current status, simulate temperature and motion readings, perform automatic AC control, and view estimated energy usage and activity logs.

---

## 📌 Project Overview

The Smart Home Automation System is a single-file Python application developed for educational purposes.

The application provides a basic login system followed by a menu-driven interface through which users can manage simulated household devices.

The system includes four devices:
- Light
- Fan
- Air Conditioner (AC)
- Door Lock

It also generates random temperature and motion readings to demonstrate basic smart home monitoring and automation.

**Note:** This project is a software simulation. It does not connect to or control real household appliances or physical IoT devices.

---

## ✨ Features

### 1. Basic Login Authentication
- Login using predefined username and password.
- Checks user credentials before providing access.
- Displays a login success or invalid credentials message.

### 2. Smart Home Dashboard
- Displays the current status of all devices.
- Shows Light, Fan and AC as ON or OFF.
- Shows the Door Lock status as LOCKED or UNLOCKED.
- Generates a random temperature reading.
- Displays randomly simulated motion detection status.

### 3. Device Control
Users can change the state of the following devices:

- Light – ON/OFF
- Fan – ON/OFF
- Air Conditioner – ON/OFF
- Door Lock – LOCK/UNLOCK

### 4. Temperature-Based Automation
- Generates a random temperature between 20°C and 38°C.
- Automatically turns ON the AC when temperature is above 30°C.
- Turns OFF the AC when temperature is 30°C or below.
- Records automation actions in the activity log.

### 5. Estimated Energy Report
- Displays predefined energy values for appliances that are currently ON.
- Calculates the total estimated energy usage.
- Displays the estimated usage in kWh.

### 6. Activity Logs
- Records device-control activities.
- Records automatic AC control activities.
- Adds timestamps to activity entries.
- Displays the latest 20 activity records.
- Displays a message when no activity is available.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python 3 | Main programming language |
| random module | Random temperature and motion simulation |
| time module | Generating timestamps |
| Dictionaries | Managing device states and energy values |
| Lists | Storing activity logs |
| Functions | Organizing program operations |
| Conditional Statements | Login and menu selection |
| Loops | Repeated menu interaction |

---

## 💻 System Requirements

- Python 3.6 or later
- Windows, Linux or macOS
- Python IDLE, VS Code or any Python-supported editor
- No additional third-party libraries required

The application uses Python's built-in `random` and `time` modules.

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

### Step 3: Run the Python File

```bash
python "smart home automation system.py"
```

You can also open the Python file in Python IDLE or VS Code and run it.

---

## 🔐 Login Credentials

The application uses predefined login credentials.

| Field | Value |
|---|---|
| Username | admin |
| Password | 1234 |

**Note:** These credentials are hard-coded in the source code. This is basic demonstration-level authentication and is not intended for production security.

---

## 📋 Main Menu Options

After successful login, the application displays the following menu:

| Option | Operation |
|---|---|
| 1 | Smart Home Dashboard |
| 2 | Toggle Light |
| 3 | Toggle Fan |
| 4 | Toggle AC |
| 5 | Lock/Unlock Door |
| 6 | Temperature-Based Automation |
| 7 | Estimated Energy Report |
| 8 | Activity Logs |
| 9 | Exit |

---

## ⚙️ Working of the System

1. The program starts and asks the user to enter login credentials.
2. The entered username and password are checked.
3. After successful login, the main menu is displayed.
4. The user selects an operation.
5. The application updates the selected device state or displays the requested information.
6. The dashboard generates random temperature and motion readings.
7. Temperature-based automation controls the AC according to the generated temperature.
8. Device-control and automation activities are recorded with timestamps.
9. The menu continues until the user selects Exit.

---

## ⚡ Energy Consumption Values

The program uses predefined energy values for calculating estimated usage.

| Device | Predefined Value |
|---|---:|
| Light | 0.06 kWh |
| Fan | 0.08 kWh |
| AC | 1.20 kWh |

The application adds the predefined values of appliances that are currently ON and displays the estimated total.

**Note:** These values are fixed estimates used for demonstration. The program does not measure actual electricity consumption or calculate usage based on operating time.

---

## 📁 Project Structure

```text
smart-home-automation-system/
│
├── smart home automation system.py
├── smart home automation system output.pdf
└── README.md
```

---

## 🎯 Learning Objectives

This project helps in understanding:

- Python programming fundamentals.
- Variables and data types.
- Lists and dictionaries.
- Functions and modular programming.
- Conditional statements and loops.
- User input and output.
- Random number generation.
- Timestamp generation.
- Basic login authentication.
- Device-state management.
- Basic automation concepts.
- Software project development and documentation.

---

## ⚠️ Limitations

- The application is a software-based simulation.
- No physical smart home devices are connected.
- Temperature and motion readings are randomly generated.
- Login credentials are stored directly in the source code.
- Device states and activity logs are stored in memory.
- Data is not permanently stored after program termination.
- Energy consumption is calculated using predefined values.
- The automation feature controls only the simulated AC.

---

## 🔮 Future Scope

The project can be enhanced in the future through:

- Integration with ESP32 or Raspberry Pi.
- Connection to real smart home appliances.
- Real-time temperature and motion sensors.
- Wi-Fi-based device communication.
- Improved authentication and password security.
- Database integration for permanent data storage.
- Graphical User Interface (GUI).
- Mobile application for remote device control.
- Scheduling and advanced automation features.
- Real energy monitoring using compatible hardware.

---

## 🎓 Project Purpose

This project is developed for educational purposes to understand the basic concepts of smart home automation using Python.

It demonstrates how Python programming concepts such as functions, dictionaries, lists, loops, conditional statements and built-in modules can be used to simulate household device management and automation.

---

## 👨‍💻 Author

**Yogesh Gupta**

B.Tech – Computer Science and Engineering

Project: Smart Home Automation System

GitHub: [Yogesh-9680](https://github.com/Yogesh-9680)

---

## 🔗 GitHub Repository

[Smart Home Automation System](https://github.com/Yogesh-9680/smart-home-automation-system)

---

**Thank you for visiting this project!**
