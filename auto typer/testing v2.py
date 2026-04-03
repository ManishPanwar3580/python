import pyautogui
import keyboard
import time
import random
import threading

typing = False
paused = False
stopped = False

# Take multi-line input properly
print("Paste or type your text below. Press ENTER twice to finish:\n")

lines = []
while True:
    line = input()
    if line == "":
        break
    lines.append(line)

text = "\n".join(lines)

print("\nControls:")
print("F9  → Start typing")
print("F10 → Pause/Resume")
print("F8  → Stop completely")

def type_text():
    global typing, paused, stopped

    print("Starting in 5 seconds... Place your cursor!")
    time.sleep(5)

    for char in text:
        if stopped:
            break

        while paused:
            time.sleep(0.1)

        pyautogui.write(char)
        time.sleep(random.uniform(0.03, 0.12))

    typing = False
    print("\nDone.")

def start_typing():
    global typing, paused, stopped

    if not typing:
        typing = True
        paused = False
        stopped = False
        threading.Thread(target=type_text).start()

def pause_resume():
    global paused
    paused = not paused
    print("Paused" if paused else "Resumed")

def stop_typing():
    global stopped
    stopped = True
    print("Stopped")

keyboard.add_hotkey("F9", start_typing)
keyboard.add_hotkey("F10", pause_resume)
keyboard.add_hotkey("F8", stop_typing)

print("\nWaiting... Press F9 to start.")

keyboard.wait()