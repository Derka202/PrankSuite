import tkinter as tk
from .base_prank import BasePrank

class FakeUpdate(BasePrank):
    name = "Fake Update"
    category = "visual"

    def start(self):
        root = tk.Toplevel()
        root.attributes("-fullscreen", True)

        label = tk.Label(
            root,
            text="Installing Updates...\nPlease do not turn off your computer",
            font=("Arial", 24)
        )
        label.pack(expand=True)

        root.after(3000, root.destroy)