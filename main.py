import requests
import os
import time

BASE_URL = "https://sis.obbserver.com"
LOGIN_URL = f"{BASE_URL}/api/auth/login"
LOG_URL = f"{BASE_URL}/api/attendance/log"

USERNAME = "erwin.galang@obbsco.com"
PASSWORD = "B4L40F!renz@130"

# ----------------------------
# Utilities
# ----------------------------
def clear():
    os.system("cls" if os.name == "nt" else "clear")


def header():
    print("====================================")
    print("        IdentiPy v1.0")
    print("     OBBServer SIS Scanner")
    print("====================================\n")


# ----------------------------
# API
# ----------------------------
def login():
    response = requests.post(LOGIN_URL, json={
        "login": USERNAME,
        "password": PASSWORD
    })

    if response.status_code != 200:
        print("❌ Login failed:", response.text)
        return None

    return response.json()["access_token"]


def log_attendance(token, enrollment_id, log_type):
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }

    payload = {
        "enrollment_id": int(enrollment_id),
        "log_type": log_type
    }

    response = requests.post(LOG_URL, json=payload, headers=headers)

    if response.status_code == 201:
        return response.json()
    else:
        return {"error": response.text, "status": response.status_code}


# ----------------------------
# Screens
# ----------------------------
def home_screen():
    while True:
        clear()
        header()

        print("1 > School In")
        print("2 > School Out")
        print("x > Exit\n")

        choice = input("Select option: ").strip().lower()

        if choice == "1":
            scan_screen("school_in")
        elif choice == "2":
            scan_screen("school_out")
        elif choice == "x":
            print("\n👋 Exiting...")
            break


def scan_screen(log_type):
    while True:
        clear()
        header()

        print("School In" if log_type == "school_in" else "School Out")
        # print("Scan ID _")
        print("(x = back to menu)\n")

        enrollment_id = input("Scan ID: ").strip()

        # 🔙 Return to main menu
        if enrollment_id.lower() == "x":
            return

        if not enrollment_id:
            continue

        result = log_attendance(TOKEN, enrollment_id, log_type)

        show_result(enrollment_id, result)


def show_result(enrollment_id, result):
    clear()
    header()

    if "error" in result:
        print(f"Scan ID {enrollment_id}")
        print("\n❌ ERROR")
        print(result["error"])
    else:
        print(f"Scan ID {enrollment_id}\n")
        print(result["student_name"])
        print(f"({result['section_name']})")

    # ⏳ Show for 5 seconds
    time.sleep(5)


# ----------------------------
# Main
# ----------------------------
if __name__ == "__main__":
    print("🔐 Logging in...")
    TOKEN = login()

    if not TOKEN:
        exit()

    home_screen()