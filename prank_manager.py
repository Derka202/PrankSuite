import random
import time
import os

class PrankManager:

    def __init__(self, pranks, config):
        self.pranks = pranks
        self.config = config

    def get_active_pranks(self):
        active = []

        for prank in self.pranks:
            if not self.config.categories.get(prank.category, False):
                continue

            if not self.config.prank_states.get(prank.name, True):
                continue

            active.append(prank)

        return active

    def run(self):
        while True:
            active_pranks = self.get_active_pranks()

            # Backup escape method: if input breaks then create STOP.txt
            if os.path.exists("STOP.txt") or os.path.exists("stop.txt"):
                print("STOP file detected. Exiting.")
                break

            if active_pranks:
                prank = random.choice(active_pranks)
                print(f"Running: {prank.name}")
                prank.start()

            time.sleep(random.randint(30, 90))