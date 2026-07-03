"""
Smart Home Automation System
Single-file console project.
"""

import random
import time

USER="admin"
PASS="1234"

devices={
    "Light":False,
    "Fan":False,
    "AC":False,
    "Door Locked":True
}
logs=[]
energy={"Light":0.06,"Fan":0.08,"AC":1.2}

def log(msg):
    logs.append(time.strftime("%H:%M:%S")+" - "+msg)

def dashboard():
    print("\n=== SMART HOME DASHBOARD ===")
    for k,v in devices.items():
        if k=="Door Locked":
            print(f"{k}: {'LOCKED' if v else 'UNLOCKED'}")
        else:
            print(f"{k}: {'ON' if v else 'OFF'}")
    temp=random.randint(20,38)
    motion=random.choice(["Detected","Not Detected"])
    print("Temperature:",temp,"Â°C")
    print("Motion:",motion)

def toggle(name):
    if name=="Door Locked":
        devices[name]=not devices[name]
        log(f"Door {'LOCKED' if devices[name] else 'UNLOCKED'}")
    else:
        devices[name]=not devices[name]
        log(f"{name} {'ON' if devices[name] else 'OFF'}")

def report():
    total=0
    print("\nEnergy Report")
    for d,w in energy.items():
        if devices[d]:
            total+=w
            print(f"{d}: {w:.2f} kWh")
    print("Estimated Usage:",round(total,2),"kWh")

def automation():
    t=random.randint(20,38)
    print("Temperature:",t)
    if t>30:
        devices["AC"]=True
        log("Automation: AC ON")
    else:
        devices["AC"]=False
        log("Automation: AC OFF")

def show_logs():
    print("\nActivity Logs")
    if not logs:
        print("No logs.")
    else:
        for l in logs[-20:]:
            print(l)

def login():
    print("SMART HOME LOGIN")
    u=input("Username: ")
    p=input("Password: ")
    return u==USER and p==PASS

def menu():
    while True:
        print("""
1 Dashboard
2 Toggle Light
3 Toggle Fan
4 Toggle AC
5 Lock/Unlock Door
6 Automation
7 Energy Report
8 Activity Logs
9 Exit
""")
        ch=input("Choice: ")
        if ch=="1":
            dashboard()
        elif ch=="2":
            toggle("Light")
        elif ch=="3":
            toggle("Fan")
        elif ch=="4":
            toggle("AC")
        elif ch=="5":
            toggle("Door Locked")
        elif ch=="6":
            automation()
        elif ch=="7":
            report()
        elif ch=="8":
            show_logs()
        elif ch=="9":
            print("Goodbye!")
            break
        else:
            print("Invalid choice")

if __name__=="__main__":
    if login():
        print("Login successful.")
        menu()
    else:
        print("Invalid credentials.")
