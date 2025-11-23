import tkinter as tk
from tkinter import messagebox
import threading
import cv2
import time

class MorseCodeGUI:
    def __init__(self, root, eye_tracker, morse_decoder):
        self.root = root
        self.eye_tracker = eye_tracker
        self.morse_decoder = morse_decoder
        self.root.title("Eye-Tracking Morse Code System")
        self.root.geometry("600x400")
        self.is_running = False

        # UI Elements
        self.instructions = tk.Label(root, text="Blink LEFT eye for DOT (.), RIGHT eye for DASH (-). Long pause to submit.")
        self.instructions.pack(pady=10)

        self.feedback_label = tk.Label(root, text="Detected: None")
        self.feedback_label.pack(pady=10)

        self.output_text = tk.Text(root, height=5, width=50)
        self.output_text.pack(pady=10)

        self.calibrate_button = tk.Button(root, text="Calibrate", command=self.calibrate)
        self.calibrate_button.pack(pady=5)

        self.start_button = tk.Button(root, text="Start", command=self.start_tracking)
        self.start_button.pack(pady=5)

    def calibrate(self):
        messagebox.showinfo("Calibration", "Look at the center of the screen and blink both eyes 3 times.")
        if self.eye_tracker.calibrate():
            messagebox.showinfo("Calibration", "Calibration complete!")
        else:
            messagebox.showerror("Calibration", "Calibration failed. Try again.")

    def start_tracking(self):
        if not self.eye_tracker.calibrated:
            messagebox.showwarning("Warning", "Please calibrate first!")
            return
        self.is_running = True
        threading.Thread(target=self.track_eyes, daemon=True).start()

    def track_eyes(self):
        while self.is_running:
            ret, frame = self.eye_tracker.get_frame()
            if not ret:
                continue

            current_time = time.time()
            movement = self.eye_tracker.detect_eye_movement()

            if movement == "blink":
                self.feedback_label.config(text="Detected: Blink")
            elif movement == "dot":
                self.morse_decoder.add_signal("dot")
                self.feedback_label.config(text=f"Detected: DOT (.) - {self.morse_decoder.get_current_morse()}")
            elif movement == "dash":
                self.morse_decoder.add_signal("dash")
                self.feedback_label.config(text=f"Detected: DASH (-) - {self.morse_decoder.get_current_morse()}")

            # Check for letter submission (pause > 1.5s)
            if current_time - self.eye_tracker.get_last_blink_time() > 1.5 and self.morse_decoder.get_current_morse():
                letter = self.morse_decoder.decode()
                if letter:
                    self.output_text.insert(tk.END, letter)
                    self.feedback_label.config(text=f"Output: {letter}")
                self.eye_tracker.update_last_blink_time()

            cv2.imshow("Eye Tracking", frame)
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

        self.eye_tracker.release()

    def on_closing(self):
        self.is_running = False
        self.eye_tracker.release()
        self.root.destroy()