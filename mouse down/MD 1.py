from pynput import mouse
import pyautogui
import threading
import time

holding = False
start_pos = None

def move_mouse_down():
    global holding
    while True:
        if holding:
            x, y = pyautogui.position()
            pyautogui.moveTo(x, y + 2)
        time.sleep(0.01)

def on_click(x, y, button, pressed):
    global holding, start_pos

    if button == mouse.Button.left:
        if pressed:
            holding = True
            start_pos = pyautogui.position()  # store starting point
        else:
            holding = False
            if start_pos:
                pyautogui.moveTo(start_pos[0], start_pos[1])  # return back

# background movement thread
thread = threading.Thread(target=move_mouse_down)
thread.daemon = True
thread.start()

# mouse listener
with mouse.Listener(on_click=on_click) as listener:
    listener.join()