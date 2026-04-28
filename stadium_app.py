import tkinter as tk
from tkinter import ttk
from group_page import GroupPage
from stadium import Stadium
from group import Group


class StadiumApplication:
    def __init__(self, root: tk.Tk, model: Stadium) -> None:
        root.title("Stadium Application")

        main_frame = ttk.Frame(root)
        main_frame.grid(column=0, row=0)

        self.model = model
        group_names = [
            f"{group.name} seats (${group.price})" for group in self.model.seat_groups
        ]
        self.group_names = tk.StringVar(value=group_names)

        self.listbox = tk.Listbox(main_frame, listvariable=self.group_names)
        self.listbox.grid(column=0, row=0, padx=8)

        ttk.Button(main_frame, text="Open", command=self.open_window).grid(
            column=0, row=1, sticky=(tk.N, tk.S), pady=(8, 0)
        )

    def open_window(self):
        cur_selection = self.listbox.curselection()
        if len(cur_selection) == 1:
            idx = cur_selection[0]
            window = tk.Toplevel()
            GroupPage(window, self.model.seat_groups[idx])


if __name__ == "__main__":
    root = tk.Tk()
    groups = [
        Group("front", 400.0, 300),
        Group("middle", 100.0, 1500),
        Group("back", 60.0, 60),
    ]
    model = Stadium(groups)
    app = StadiumApplication(root, model)
    root.mainloop()
