import os
import json
import webbrowser
import urllib.parse
from datetime import datetime
from groq import Groq
import subprocess
import requests
import keyboard
import customtkinter as ctk
import threading
import speech_recognition as sr


# ==============================
# UI SETTINGS
# ==============================

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


# ==============================
# API SETUP
# ==============================

API_KEY = os.getenv(
    "JARVIS_API_KEY",
    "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"
)

client = Groq(api_key=API_KEY)


# ==============================
# AI UNDERSTANDING
# ==============================

def understand_prompt(prompt):

    system_msg = """
You are an AI that converts natural human commands into JSON.

Return ONLY valid JSON.

Available intents:
- youtube_play (song)
- youtube_search (query)
- spotify_play (song)
- google_search (query)
- send_whatsapp (phone, message)
- open_application (app_name)
- open_website (url)
- create_folder (folder_name)
- organize_desktop
- show_time
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": system_msg},
            {"role": "user", "content": prompt}
        ],
        temperature=0
    )

    content = response.choices[0].message.content.strip()

    if content.startswith("```"):
        parts = content.split("```")
        if len(parts) >= 2:
            content = parts[1]
            if content.startswith("json"):
                content = content[4:]
            content = content.strip()

    try:
        return json.loads(content)
    except:
        return None


# ==============================
# ACTION FUNCTIONS
# ==============================

def youtube_play(song):
    try:
        query = urllib.parse.quote(song)
        search_url = f"https://www.youtube.com/results?search_query={query}"

        response = requests.get(search_url)
        html = response.text

        video_id = html.split("watch?v=")[1].split('"')[0]
        video_url = f"https://www.youtube.com/watch?v={video_id}"

        webbrowser.open(video_url)
        print(f"🎬 Playing: {song}")

    except:
        webbrowser.open(search_url)


def youtube_search(query):
    url = f"https://www.youtube.com/results?search_query={urllib.parse.quote(query)}"
    webbrowser.open(url)
    print(f"🔍 Searching YouTube: {query}")


def play_spotify(song):
    url = f"https://open.spotify.com/search/{urllib.parse.quote(song)}"
    webbrowser.open(url)


def search_google(query):
    url = f"https://www.google.com/search?q={urllib.parse.quote(query)}"
    webbrowser.open(url)


def send_whatsapp(phone, message):
    phone = phone.replace("+", "").replace(" ", "")
    encoded_msg = urllib.parse.quote(message)
    url = f"https://wa.me/{phone}?text={encoded_msg}"
    webbrowser.open(url)
    print(f"📱 WhatsApp opened for {phone}")


def open_application(app_name):
    try:
        os.system(f"start {app_name}")
        print(f"🚀 Opening {app_name}")
    except:
        print("❌ Could not open app")


def open_website(url):
    if not url.startswith("http"):
        url = "https://" + url
    webbrowser.open(url)


def create_folder(name):
    os.makedirs(name, exist_ok=True)


def organize_desktop():
    path = os.path.expanduser("~/Desktop")
    for file in os.listdir(path):
        file_path = os.path.join(path, file)
        if os.path.isfile(file_path):
            ext = file.split(".")[-1]
            folder = os.path.join(path, ext.upper())
            os.makedirs(folder, exist_ok=True)
            os.rename(file_path, os.path.join(folder, file))


def show_time():
    print(datetime.now().strftime("%H:%M:%S"))


# ==============================
# TOOL SYSTEM
# ==============================

TOOLS = {
    "youtube_play": lambda d: youtube_play(d.get("song", "")),
    "youtube_search": lambda d: youtube_search(d.get("query", "")),
    "spotify_play": lambda d: play_spotify(d.get("song", "")),
    "google_search": lambda d: search_google(d.get("query", "")),
    "send_whatsapp": lambda d: send_whatsapp(d.get("phone", ""), d.get("message", "")),
    "open_application": lambda d: open_application(d.get("app_name", "")),
    "open_website": lambda d: open_website(d.get("url", "")),
    "create_folder": lambda d: create_folder(d.get("folder_name", "NewFolder")),
    "organize_desktop": lambda d: organize_desktop(),
    "show_time": lambda d: show_time(),
}


# ==============================
# EXECUTION LOGIC
# ==============================

def execute_command(prompt):

    p = prompt.lower()

    # 🔥 UNIVERSAL APP OPEN
    if p.startswith("open"):
        app = p.replace("open", "").strip()
        open_application(app)
        return

    # 🔥 YouTube search fix
    if "search" in p and "youtube" in p:
        query = p.replace("search", "").replace("on youtube", "").strip()
        youtube_search(query)
        return

    if p.startswith("search"):
        query = p.replace("search", "").strip()
        search_google(query)
        return

    # 🔥 WhatsApp parsing
    if "whatsapp" in p and "send" in p:
        try:
            parts = p.split("to")
            msg = parts[0].replace("send", "").strip()
            phone = parts[1].replace("on whatsapp", "").strip()
            send_whatsapp(phone, msg)
            return
        except:
            print("❌ WhatsApp failed")
            return

    # AI fallback
    data = understand_prompt(prompt)

    if data:
        intent = data.get("intent")
        if intent in TOOLS:
            TOOLS[intent](data)


# ==============================
# VOICE SYSTEM
# ==============================

def handle_voice():

    popup = ctk.CTk()
    popup.title("MOASS Voice")
    popup.geometry("300x120")

    label = ctk.CTkLabel(popup, text="🎤 Listening...", font=("Arial", 18))
    label.pack(pady=30)

    popup.attributes("-topmost", True)
    popup.update()

    recognizer = sr.Recognizer()

    def process():
        with sr.Microphone() as source:
            recognizer.adjust_for_ambient_noise(source, duration=1)

            try:
                audio = recognizer.listen(source, timeout=5, phrase_time_limit=7)
            except:
                label.configure(text="❌ No speech detected")
                popup.after(1200, popup.destroy)
                return

        try:
            text = recognizer.recognize_google(audio)
            label.configure(text=f"🧠 {text}")
            popup.update()

            execute_command(text.lower())

        except:
            label.configure(text="❌ Could not understand")

        popup.after(1200, popup.destroy)

    threading.Thread(target=process).start()
    popup.mainloop()


# ==============================
# UI SYSTEM (PREMIUM)
# ==============================

def create_ui():

    root = ctk.CTk()
    root.title("MOASS")

    width, height = 600, 200

    screen_w = root.winfo_screenwidth()
    screen_h = root.winfo_screenheight()

    x = int((screen_w / 2) - (width / 2))
    y = int((screen_h / 2) - (height / 2))

    root.geometry(f"{width}x{height}+{x}+{y}")
    root.attributes("-topmost", True)

    frame = ctk.CTkFrame(root, corner_radius=20)
    frame.pack(expand=True, fill="both", padx=20, pady=20)

    title = ctk.CTkLabel(frame, text="MOASS", font=("Arial", 24, "bold"))
    title.pack(pady=(15, 5))

    entry = ctk.CTkEntry(frame, width=450, height=40, corner_radius=15, font=("Arial", 16))
    entry.pack(pady=10)

    hint = ctk.CTkLabel(frame, text="Type command or press Ctrl+Shift+M", text_color="gray")
    hint.pack()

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

def start_app():

    root, entry = create_ui()

    def show_popup():
        root.deiconify()
        root.lift()
        root.focus_force()
        entry.focus_set()

    keyboard.add_hotkey("ctrl+m", show_popup)
    keyboard.add_hotkey("ctrl+shift+m", handle_voice)

    print("🚀 MOASS running...")
    print("Ctrl + M → Type command")
    print("Ctrl + Shift + M → Voice command")

    root.mainloop()


# ==============================
# START
# ==============================

if __name__ == "__main__":
    start_app()