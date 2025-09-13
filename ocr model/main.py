import pytesseract
import pyperclip
import keyboard
import tkinter as tk
from PIL import ImageGrab

# Set path to tesseract if not in PATH
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def capture_and_copy():
    # Create transparent Tkinter window for selection
    root = tk.Tk()
    root.attributes("-alpha", 0.3)
    root.attributes("-fullscreen", True)
    root.config(cursor="cross")

    rect = {"x1": 0, "y1": 0, "x2": 0, "y2": 0}

    def on_click(event):
        rect["x1"], rect["y1"] = event.x, event.y

    def on_release(event):
        rect["x2"], rect["y2"] = event.x, event.y
        root.quit()

    root.bind("<Button-1>", on_click)
    root.bind("<ButtonRelease-1>", on_release)
    root.mainloop()
    root.destroy()

    # Get coordinates
    x1, y1, x2, y2 = rect["x1"], rect["y1"], rect["x2"], rect["y2"]

    # Capture the selected region
    img = ImageGrab.grab(bbox=(x1, y1, x2, y2))

    # OCR
    text = pytesseract.image_to_string(img)

    # Copy to clipboard
    pyperclip.copy(text)
    print("Copied to clipboard:", text)

# Hotkey: Ctrl+Shift+S
keyboard.add_hotkey("ctrl+shift+q", capture_and_copy)

print("Press Ctrl+Shift+Q to capture region & copy text. Press ESC to quit.")
keyboard.wait("esc")


# HIMANSHU RAWAT