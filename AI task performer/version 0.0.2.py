import os
import json
import webbrowser
import urllib.parse
from datetime import datetime
from groq import Groq


API_KEY = os.getenv(
    "JARVIS_API_KEY",
    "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"
)

client = Groq(api_key=API_KEY)

def understand_prompt(prompt):

    system_msg = """
Convert the user's command into JSON.
Return ONLY raw JSON (no markdown, no explanations).

Possible intents:
- youtube_search (needs: query)
- open_youtube
- google_search (needs: query)
- create_folder (needs: folder_name)
- organize_desktop
- show_time
- exit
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

    # 🔥 Remove markdown code blocks if present
    if content.startswith("```"):
        parts = content.split("```")
        if len(parts) >= 2:
            content = parts[1]
            if content.startswith("json"):
                content = content[4:]
            content = content.strip()

    try:
        return json.loads(content)
    except Exception:
        print("⚠️ AI returned invalid JSON:")
        print(content)
        return None


def search_youtube(query):
    encoded = urllib.parse.quote(query)
    url = f"https://www.youtube.com/results?search_query={encoded}"
    webbrowser.open(url)
    print("🎬 Searching YouTube:", query)


def open_youtube():
    webbrowser.open("https://www.youtube.com")
    print("🎬 Opening YouTube")


def search_google(query):
    encoded = urllib.parse.quote(query)
    url = f"https://www.google.com/search?q={encoded}"
    webbrowser.open(url)
    print("🌐 Searching Google:", query)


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


def route_task(prompt):

    data = understand_prompt(prompt)

    if not data:
        print("❌ Could not understand command.")
        return

    intent = data.get("intent")

    if intent == "youtube_search":
        search_youtube(data.get("query", ""))

    elif intent == "open_youtube":
        open_youtube()

    elif intent == "google_search":
        search_google(data.get("query", ""))

    elif intent == "create_folder":
        create_folder(data.get("folder_name", "NewFolder"))

    elif intent == "organize_desktop":
        organize_desktop()

    elif intent == "show_time":
        show_time()

    elif intent == "exit":
        print("👋 Goodbye!")
        exit()

    else:
        print("❓ Unknown task.")


# ==============================
# MAIN LOOP
# ==============================

def main():

    print("=" * 55)
    print("        🤖 JARVIS — Prompt Agent v1.0")
    print("        Type 'exit' to quit")
    print("=" * 55)

    while True:
        user_prompt = input("\n🧠 Command: ")
        route_task(user_prompt)


if __name__ == "__main__":
    main()
