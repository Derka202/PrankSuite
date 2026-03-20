# test_prank.py
import keyboard
import time

from pranks.mouse_jitter import MouseJitter

p = MouseJitter()

print("Starting Mouse Jitter...")
p.start()

print("Press CTRL+SHIFT+M to stop the prank")

# hotkey to stop the prank
keyboard.add_hotkey("ctrl+shift+m", p.stop)

# keep program running
try:
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    print("Exiting...")
    p.stop()