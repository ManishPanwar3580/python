from pynput import mouse
import pyautogui
import threading
import time

holding = False
start_pos = None

# 🔽 Smooth + fast downward movement
def move_mouse_down():
    global holding
    while True:
        if holding:
            pyautogui.moveRel(0, 2)  # speed control
        time.sleep(0.002)  # smoothness

# 🖱️ Click listener
def on_click(x, y, button, pressed):
    global holding, start_pos

    if button == mouse.Button.left:
        if pressed:
            holding = True
            start_pos = pyautogui.position()
        else:
            holding = False
            if start_pos:
                # ⚡ instant snap back
                pyautogui.moveTo(start_pos[0], start_pos[1])

# 🚀 Background thread
thread = threading.Thread(target=move_mouse_down)
thread.daemon = True
thread.start()

# 🎧 Start listener
with mouse.Listener(on_click=on_click) as listener:
    listener.join()