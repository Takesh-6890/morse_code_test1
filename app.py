import tkinter as tk
import sys
import os

# Add GazeTracking to Python's path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), 'GazeTracking')))

from gui import MorseCodeGUI
from eye_tracker import EyeTracker
from morse_decoder import MorseDecoder

def main():
    root = tk.Tk()
    eye_tracker = EyeTracker()
    morse_decoder = MorseDecoder()
    app = MorseCodeGUI(root, eye_tracker, morse_decoder)
    root.protocol("WM_DELETE_WINDOW", app.on_closing)
    root.mainloop()

if __name__ == "__main__":
    main()