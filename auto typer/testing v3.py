import pyautogui
import keyboard
import time
import random
import threading

typing = False
paused = False
stopped = False

print("Paste/type your text (multi-line supported).")
print("Type 'END' on a new line when done:\n")

lines = []
while True:
    line = input()
    if line == "END":
        break
    lines.append(line)

# Keep formatting exactly same
text = "\n".join(lines)

print("\nControls:")
print("F9  → Start typing")
print("F10 → Pause/Resume")
print("F8  → Stop completely")

def type_text():
    global typing, paused, stopped

    print("Starting in 5 seconds... Place cursor!")
    time.sleep(5)

    for char in text:
        if stopped:
            break

        while paused:
            time.sleep(0.1)

        # Handle newline properly
        if char == "\n":
            pyautogui.press("enter")
        else:
            pyautogui.write(char)

        time.sleep(random.uniform(0.03, 0.12))

    print("\nDone typing.")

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