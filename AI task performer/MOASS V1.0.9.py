import os
import json
import webbrowser
import urllib.parse
from datetime import datetime
from groq import Groq
import requests
import keyboard
import customtkinter as ctk
import threading
import speech_recognition as sr


ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

API_KEY = "YOUR_API_KEY"
client = Groq(api_key=API_KEY)

APP_FILE = "apps.json"


# ==============================
# 🔥 SCAN INSTALLED APPS
# ==============================

def scan_apps():

    app_paths = [
        os.getenv("APPDATA") + r"\Microsoft\Windows\Start Menu\Programs",
        r"C:\ProgramData\Microsoft\Windows\Start Menu\Programs"
    ]

    apps = {}

    for path in app_paths:
        for root, dirs, files in os.walk(path):
            for file in files:
                if file.endswith(".lnk"):
                    name = file.replace(".lnk", "").lower()
                    full_path = os.path.join(root, file)
                    apps[name] = full_path

    with open(APP_FILE, "w") as f:
        json.dump(apps, f)

    print(f"✅ Scanned {len(apps)} apps")


def load_apps():
    if not os.path.exists(APP_FILE):
        scan_apps()

    with open(APP_FILE, "r") as f:
        return json.load(f)


APPS = load_apps()


# ==============================
# 🔥 OPEN APPLICATION
# ==============================

def open_application(app_name):

    app_name = app_name.lower().strip()

    # Direct match
    if app_name in APPS:
        os.startfile(APPS[app_name])
        print(f"🚀 Opening {app_name}")
        return

    # Partial match
    for name in APPS:
        if app_name in name:
            os.startfile(APPS[name])
            print(f"🚀 Opening {name}")
            return

    print("❌ App not found")


# ==============================
# OTHER FEATURES (same)
# ==============================

def youtube_search(q):
    webbrowser.open(f"https://www.youtube.com/results?search_query={urllib.parse.quote(q)}")


def youtube_play(song):
    html = requests.get(f"https://www.youtube.com/results?search_query={song}").text
    vid = html.split("watch?v=")[1].split('"')[0]
    webbrowser.open(f"https://www.youtube.com/watch?v={vid}")


def search_google(q):
    webbrowser.open(f"https://google.com/search?q={q}")


def send_whatsapp(phone, msg):
    webbrowser.open(f"https://wa.me/{phone}?text={urllib.parse.quote(msg)}")


# ==============================
# EXECUTION
# ==============================

def execute_command(prompt):

    p = prompt.lower()

    if p.startswith("open"):
        open_application(p.replace("open", "").strip())
        return

    if "search" in p and "youtube" in p:
        youtube_search(p.replace("search", "").replace("on youtube", "").strip())
        return

    if p.startswith("search"):
        search_google(p.replace("search", "").strip())
        return

    if "whatsapp" in p:
        try:
            parts = p.split("to")
            msg = parts[0].replace("send", "").strip()
            phone = parts[1].replace("on whatsapp", "").strip()
            send_whatsapp(phone, msg)
        except:
            print("❌ WhatsApp failed")


# ==============================
# UI
# ==============================

def create_ui():

    root = ctk.CTk()

    root.geometry("600x200")
    root.attributes("-topmost", True)

    frame = ctk.CTkFrame(root, corner_radius=20)
    frame.pack(expand=True, fill="both", padx=20, pady=20)

    entry = ctk.CTkEntry(frame, width=400, height=40)
    entry.pack(pady=40)

    def run():
        cmd = entry.get()
        entry.delete(0, "end")
        root.withdraw()
        threading.Thread(target=execute_command, args=(cmd,)).start()

    entry.bind("<Return>", lambda e: run())
    root.bind("<Escape>", lambda e: root.withdraw())

    root.withdraw()
    return root, entry


# ==============================
# MAIN
# ==============================

def start():

    root, entry = create_ui()

    def show():
        root.deiconify()
        root.focus_force()
        entry.focus_set()

    keyboard.add_hotkey("ctrl+m", show)

    print("🚀 MOASS READY")

    root.mainloop()


if __name__ == "__main__":
    start()