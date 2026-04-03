import os
import json
import webbrowser
import urllib.parse
from datetime import datetime
from groq import Groq
import subprocess
import platform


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

Understand flexible language like:
- "play sunflower on spotify"
- "can you play some music"
- "i want to hear xyz"
- "open youtube for me"
- "launch chrome"

Available intents:
- youtube_search (query)
- youtube_play (song)
- spotify_play (song)
- open_youtube
- google_search (query)
- create_folder (folder_name)
- organize_desktop
- show_time
- open_application (app_name)
- open_website (url)
- exit

Rules:
- If user says "play" → detect platform (spotify/youtube)
- If no platform → default to youtube_play
- Extract clean song name
- Return only JSON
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

    # Remove markdown if present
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
        print("⚠️ AI returned invalid JSON:")
        print(content)
        return None


# ==============================
# ACTION FUNCTIONS
# ==============================

def youtube_play(song):
    query = urllib.parse.quote(song)
    url = f"https://www.youtube.com/results?search_query={query}"
    webbrowser.open(url)
    print(f"🎬 Playing on YouTube: {song}")


def search_youtube(query):
    youtube_play(query)


def open_youtube():
    webbrowser.open("https://www.youtube.com")
    print("🎬 Opening YouTube")


def search_google(query):
    encoded = urllib.parse.quote(query)
    url = f"https://www.google.com/search?q={encoded}"
    webbrowser.open(url)
    print("🌐 Searching Google:", query)


def play_spotify(song):
    query = urllib.parse.quote(song)
    url = f"https://open.spotify.com/search/{query}"
    webbrowser.open(url)
    print(f"🎧 Opening Spotify for: {song}")


def create_folder(name):
    os.makedirs(name, exist_ok=True)
    print(f"📁 Folder '{name}' created.")


def organize_desktop():
    path = os.path.expanduser("~/Desktop")

    for file in os.listdir(path):
        file_path = os.path.join(path, file)

        if os.path.isfile(file_path):
            ext = file.split(".")[-1]
            folder = os.path.join(path, ext.upper())

            os.makedirs(folder, exist_ok=True)
            os.rename(file_path, os.path.join(folder, file))

    print("📂 Desktop organized.")


def show_time():
    now = datetime.now().strftime("%H:%M:%S")
    print("⏰ Current time:", now)


def open_application(app_name):
    try:
        if platform.system() == "Windows":
            subprocess.Popen(app_name)
        else:
            subprocess.Popen([app_name])
        print(f"🚀 Opening {app_name}")
    except:
        print(f"❌ Could not open {app_name}")


def open_website(url):
    if not url.startswith("http"):
        url = "https://" + url
    webbrowser.open(url)
    print("🌐 Opening:", url)


# ==============================
# TOOL REGISTRY
# ==============================

TOOLS = {
    "youtube_play": lambda d: youtube_play(d.get("song", "")),
    "youtube_search": lambda d: search_youtube(d.get("query", "")),
    "spotify_play": lambda d: play_spotify(d.get("song", "")),
    "open_youtube": lambda d: open_youtube(),
    "google_search": lambda d: search_google(d.get("query", "")),
    "create_folder": lambda d: create_folder(d.get("folder_name", "NewFolder")),
    "organize_desktop": lambda d: organize_desktop(),
    "show_time": lambda d: show_time(),
    "open_application": lambda d: open_application(d.get("app_name", "")),
    "open_website": lambda d: open_website(d.get("url", "")),
    "exit": lambda d: exit()
}


# ==============================
# ROUTER
# ==============================

def route_task(prompt):

    data = understand_prompt(prompt)

    if not data:
        print("❌ Could not understand command.")
        return

    intent = data.get("intent")

    if intent in TOOLS:
        TOOLS[intent](data)
    else:
        print("❓ Unknown task:", intent)


# ==============================
# MAIN LOOP
# ==============================

def main():

    print("=" * 60)
    print("        🤖 JARVIS — Prompt Agent v1.3")
    print("        Type 'exit' to quit")
    print("=" * 60)

    while True:
        user_prompt = input("\n🧠 Command: ")
        route_task(user_prompt)


if __name__ == "__main__":
    main()