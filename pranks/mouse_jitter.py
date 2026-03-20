import pyautogui
import random
import time
import threading
from .base_prank import BasePrank

class MouseJitter(BasePrank):
    name = "Mouse Jitter"
    category = "input"

    def __init__(self):
        self.running = False
        self.thread = None

    def jitter_loop(self):
    while self.running:
        x, y = pyautogui.position()

        dx = random.randint(-50, 50)
        dy = random.randint(-50, 50)

        print(f"Moving mouse by ({dx}, {dy})")

        pyautogui.moveTo(
            x + dx,
            y + dy,
            duration=0.2
        )

        time.sleep(random.uniform(0.5, 1.5))

    def start(self):
        if self.running:
            return  # already running

        self.running = True
        self.thread = threading.Thread(target=self.jitter_loop, daemon=True)
        self.thread.start()

    def stop(self):
        self.running = False