import os
import shutil
import webbrowser
import urllib.parse
from datetime import datetime


# ==============================
# TASK FUNCTIONS
# ==============================

def open_website(prompt):

    prompt = prompt.lower()

    # -------- YOUTUBE SEARCH --------
    if "youtube" in prompt and "search" in prompt:

        query = prompt.split("search", 1)[1].strip()

        # Remove quotes if present
        if query.startswith("'") and query.endswith("'"):
            query = query[1:-1]

        encoded_query = urllib.parse.quote(query)
        url = f"https://www.youtube.com/results?search_query={encoded_query}"

        webbrowser.open(url)
        print(f"Searching YouTube for: {query}")

    # -------- JUST OPEN YOUTUBE --------
    elif "youtube" in prompt:
        webbrowser.open("https://www.youtube.com")
        print("Opening YouTube")

    # -------- GOOGLE SEARCH --------
    elif "google" in prompt and "search" in prompt:

        query = prompt.split("search", 1)[1].strip()

        if query.startswith("'") and query.endswith("'"):
            query = query[1:-1]

        encoded_query = urllib.parse.quote(query)
        url = f"https://www.google.com/search?q={encoded_query}"

        webbrowser.open(url)
        print(f"Searching Google for: {query}")

    # -------- JUST OPEN GOOGLE --------
    elif "google" in prompt:
        webbrowser.open("https://www.google.com")
        print("Opening Google")

    else:
        print("Website not recognized.")


def create_folder(prompt):

    words = prompt.split()
    folder_name = words[-1]

    try:
        os.makedirs(folder_name, exist_ok=True)
        print(f"Folder '{folder_name}' created.")
    except Exception as e:
        print("Error:", e)


def organize_folder(prompt):

    path = os.path.expanduser("~/Desktop")

    for file in os.listdir(path):
        file_path = os.path.join(path, file)

        if os.path.isfile(file_path):
            ext = file.split(".")[-1]
            folder = os.path.join(path, ext.upper())

            os.makedirs(folder, exist_ok=True)
            shutil.move(file_path, os.path.join(folder, file))

    print("Desktop organized by file type.")


def show_time(prompt):

    now = datetime.now().strftime("%H:%M:%S")
    print("Current time:", now)


def exit_program(prompt):

    print("Goodbye 👋")
    exit()


# ==============================
# TASK ROUTER (Intent Mapping)
# ==============================

def route_task(prompt):

    prompt = prompt.lower()

    if "youtube" in prompt or "google" in prompt:
        open_website(prompt)

    elif "create folder" in prompt:
        create_folder(prompt)

    elif "organize desktop" in prompt:
        organize_folder(prompt)

    elif "time" in prompt:
        show_time(prompt)

    elif "exit" in prompt or "quit" in prompt:
        exit_program(prompt)

    else:
        print("Sorry, I don't understand that command yet.")


# ==============================
# MAIN LOOP
# ==============================

def main():

    print("=" * 50)
    print("   PROMPT TASK EXECUTOR v1.1")
    print("   Type 'exit' to quit")
    print("=" * 50)

    while True:
        user_prompt = input("\n>>> Enter command: ")
        route_task(user_prompt)


if __name__ == "__main__":
    main()
