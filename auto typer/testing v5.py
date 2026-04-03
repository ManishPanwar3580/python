import pyautogui
import time
import random
import threading
import tkinter as tk
from tkinter import scrolledtext
import keyboard

typing = False
paused = False
stopped = False
position = None

# ------------------ FUNCTIONS ------------------

def select_position():
    global position
    status_label.config(text="Move mouse to position and wait 3 sec...")
    root.update()
    time.sleep(3)
    position = pyautogui.position()
    status_label.config(text=f"Position selected: {position}")

def type_text():
    global typing, paused, stopped

    text = text_box.get("1.0", tk.END)
    speed = speed_slider.get()

    # Normalize tabs → spaces (avoid mix issues)
    text = text.replace("\t", "    ")

    if position:
        pyautogui.click(position)

    status_label.config(text="Typing started...")

    lines = text.split("\n")

    for line in lines:
        if stopped:
            break

        while paused:
            time.sleep(0.1)

        # Remove trailing spaces
        clean_line = line.rstrip()

        # Count indentation (leading spaces)
        indent = len(clean_line) - len(clean_line.lstrip(" "))

        # Convert indentation to tabs (4 spaces = 1 tab)
        tabs = indent // 4

        # Apply indentation
        for _ in range(tabs):
            pyautogui.press("tab")

        # Type remaining text
        pyautogui.write(clean_line.lstrip())

        # New line
        pyautogui.press("enter")

        time.sleep(random.uniform(speed/2, speed))

    typing = False
    status_label.config(text="Done")

def start_typing():
    global typing, paused, stopped

    if not typing:
        typing = True
        paused = False
        stopped = False
        threading.Thread(target=type_text, daemon=True).start()
        status_label.config(text="Started")

def pause_resume():
    global paused
    paused = not paused
    status_label.config(text="Paused" if paused else "Resumed")

def stop_typing():
    global stopped
    stopped = True
    status_label.config(text="Stopped")

# ------------------ UI ------------------

root = tk.Tk()
root.title("Auto Typer Pro 🔥")
root.geometry("700x500")

# Text box
text_box = scrolledtext.ScrolledText(root, wrap=tk.WORD, font=("Consolas", 10))
text_box.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

# Buttons
frame = tk.Frame(root)
frame.pack(pady=5)

tk.Button(frame, text="Start", command=start_typing, bg="green", fg="white", width=12).grid(row=0, column=0, padx=5)
tk.Button(frame, text="Pause/Resume", command=pause_resume, bg="orange", width=15).grid(row=0, column=1, padx=5)
tk.Button(frame, text="Stop", command=stop_typing, bg="red", fg="white", width=12).grid(row=0, column=2, padx=5)
tk.Button(frame, text="Select Position", command=select_position, bg="blue", fg="white", width=15).grid(row=0, column=3, padx=5)

# Speed slider
speed_slider = tk.Scale(root, from_=0.01, to=0.2, resolution=0.01,
                        orient=tk.HORIZONTAL,
                        label="Typing Speed (lower = faster)")
speed_slider.set(0.08)
speed_slider.pack(pady=5)

# Status label
status_label = tk.Label(root, text="Ready", fg="blue")
status_label.pack(pady=5)

# ------------------ HOTKEYS ------------------

keyboard.add_hotkey("F9", start_typing)
keyboard.add_hotkey("F10", pause_resume)
keyboard.add_hotkey("F8", stop_typing)

# ------------------ RUN ------------------

root.mainloop()