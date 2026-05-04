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

        ttk.Label(main_frame, text="Stadium", font=("Helvetica", 18)).grid(
            row=0, column=0, pady=(8, 0)
        )

        self.table = ttk.Treeview(
            main_frame,
            columns=("Name", "Capacity", "Price", "Sold", "Income", "Left"),
            show="headings",
        )
        self.table.grid(column=0, row=1)

        self.table.heading("Name", text="Name")
        self.table.heading("Capacity", text="Capacity")
        self.table.heading("Price", text="Price")
        self.table.heading("Sold", text="Sold")
        self.table.heading("Income", text="Income")
        self.table.heading("Left", text="Left")

        for idx, group in enumerate(self.model.seat_groups):
            group.subscribe(self.update_table)

            sold = group.capacity - group.left
            income = group.price * sold

            self.table.insert(
                "",
                "end",
                id=idx,
                values=(
                    group.name,
                    group.capacity,
                    group.price,
                    sold,
                    income,
                    group.left,
                ),
            )

        button = ttk.Button(main_frame, text="Open", command=self.open_window)
        button.grid(column=0, row=2, sticky=(tk.N, tk.S), pady=(8, 0))

    def open_window(self):
        cur_selection = self.table.selection()
        if len(cur_selection) == 1:
            try:
                idx = int(cur_selection[0])
                window = tk.Toplevel()
                GroupPage(window, self.model.seat_groups[idx])
            except:
                pass

    def update_table(self):
        for idx, group in enumerate(self.model.seat_groups):
            self.table.delete(idx)

            sold = group.capacity - group.left
            income = group.price * sold

            self.table.insert(
                "",
                "end",
                id=idx,
                values=(
                    group.name,
                    group.capacity,
                    group.price,
                    sold,
                    income,
                    group.left,
                ),
            )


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
