import cv2
from GazeTracking.gaze_tracking import GazeTracking
import time

class EyeTracker:
    def __init__(self):
        self.gaze = GazeTracking()
        self.cap = cv2.VideoCapture(0)
        self.cap.set(cv2.CAP_PROP_FPS, 30)
        self.last_blink_time = time.time()
        self.calibrated = False

    def calibrate(self):
        start_time = time.time()
        blink_count = 0
        while time.time() - start_time < 10 and blink_count < 3:
            ret, frame = self.cap.read()
            if not ret or frame is None:
                continue
            self.gaze.refresh(frame)
            if self.gaze.is_blinking():
                blink_count += 1
                time.sleep(0.3)  # Debounce
        self.calibrated = True
        return True

    def get_frame(self):
        ret, frame = self.cap.read()
        if ret and frame is not None:
            self.gaze.refresh(frame)
        return ret, frame

    def detect_eye_movement(self):
        if self.gaze.is_blinking():
            time.sleep(0.3)  # Debounce
            return "blink"
        elif self.gaze.is_left():
            time.sleep(0.3)
            return "dot"
        elif self.gaze.is_right():
            time.sleep(0.3)
            return "dash"
        return None

    def get_last_blink_time(self):
        return self.last_blink_time

    def update_last_blink_time(self):
        self.last_blink_time = time.time()

    def release(self):
        self.cap.release()
        cv2.destroyAllWindows()