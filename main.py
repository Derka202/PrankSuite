import threading
import keyboard
import sys
from prank_manager import PrankManager
from dashboard import Dashboard
from config import Config

# IMPORT PRANKS HERE (modular!)
from pranks import MouseJitter, FakeUpdate
 

# Important escape hotkey
def panic_exit():
    print("PANIC EXIT TRIGGERED")
    sys.exit(0)


def main():

    pranks = [
        MouseJitter(),
        FakeUpdate()
    ]

    config = Config()

    # initialize prank states
    for prank in pranks:
        config.prank_states[prank.name] = True

    manager = PrankManager(pranks, config)
    dashboard = Dashboard(config, pranks)

    # run prank manager in background
    t = threading.Thread(target=manager.run, daemon=True)
    t.start()

    # hotkey to toggle dashboard
    keyboard.add_hotkey("ctrl+shift+alt+p", dashboard.toggle)

    # escape/panic hotkey
    keyboard.add_hotkey("ctrl+alt+shift+q", panic_exit)

    # start UI loop
    dashboard.run()


if __name__ == "__main__":
    main()