import tkinter as tk

class Dashboard:

    def __init__(self, config, pranks):
        self.config = config
        self.pranks = pranks
        self.visible = False

        self.root = tk.Tk()
        self.root.title("Prank Control Panel")
        self.root.geometry("400x500")

        self.root.protocol("WM_DELETE_WINDOW", self.hide)

        self.build_ui()
        self.root.withdraw()  # start hidden

    def build_ui(self):

        tk.Label(self.root, text="Categories", font=("Arial", 14)).pack()

        self.category_vars = {}

        for cat in self.config.categories:
            var = tk.BooleanVar(value=self.config.categories[cat])
            cb = tk.Checkbutton(
                self.root,
                text=cat,
                variable=var,
                command=lambda c=cat, v=var: self.toggle_category(c, v)
            )
            cb.pack(anchor="w")

            self.category_vars[cat] = var

        tk.Label(self.root, text="Pranks", font=("Arial", 14)).pack(pady=10)

        self.prank_vars = {}

        for prank in self.pranks:
            var = tk.BooleanVar(
                value=self.config.prank_states.get(prank.name, True)
            )

            cb = tk.Checkbutton(
                self.root,
                text=prank.name,
                variable=var,
                command=lambda p=prank, v=var: self.toggle_prank(p, v)
            )
            cb.pack(anchor="w")

            self.prank_vars[prank.name] = var

    def toggle_category(self, category, var):
        self.config.categories[category] = var.get()

    def toggle_prank(self, prank, var):
        self.config.prank_states[prank.name] = var.get()

    def show(self):
        self.visible = True
        self.root.deiconify()

    def hide(self):
        self.visible = False
        self.root.withdraw()

    def toggle(self):
        if self.visible:
            self.hide()
        else:
            self.show()

    def run(self):
        self.root.mainloop()