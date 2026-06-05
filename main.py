import pyautogui
import time

time.sleep(5)  # Giving time to switch to the correct window

with open('x.txt', 'r') as f:
    for line in f:
        pyautogui.typewrite(line.strip(), interval=0.03)  # Removes accidental extra spaces
        pyautogui.press("enter")  # Manually presses Enter to ensure new line