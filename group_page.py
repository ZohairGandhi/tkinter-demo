import tkinter as tk
from tkinter import ttk
from group import Group


class GroupPage:
    def __init__(self, root: tk.Toplevel, model: Group) -> None:
        main_frame = ttk.Frame(root)
        main_frame.grid(column=0, row=0)

        self.model = model
        self.sold = tk.IntVar(value=self.model.capacity - self.model.left)
        self.left = tk.IntVar(value=self.model.left)
        self.income = tk.DoubleVar(value=self.model.price * self.sold.get())
        self.sell_amt = tk.IntVar(value=0)

        ttk.Label(main_frame, text="Seat Group:").grid(column=0, row=0, sticky=tk.W)
        ttk.Label(main_frame, text=self.model.name).grid(
            column=1, row=0, sticky=tk.W, padx=(5, 0)
        )

        ttk.Label(main_frame, text="Capacity:").grid(column=0, row=1, sticky=tk.W)
        ttk.Label(main_frame, text=self.model.capacity).grid(
            column=1, row=1, sticky=tk.W, padx=(5, 0)
        )

        ttk.Label(main_frame, text="Price: ($)").grid(column=0, row=2, sticky=tk.W)
        ttk.Label(main_frame, text=self.model.price).grid(
            column=1, row=2, sticky=tk.W, padx=(5, 0)
        )

        ttk.Label(main_frame, text="Sold:").grid(column=0, row=3, sticky=tk.W)
        ttk.Label(main_frame, textvariable=self.sold).grid(
            column=1, row=3, sticky=tk.W, padx=(5, 0)
        )

        ttk.Label(main_frame, text="Left:").grid(column=0, row=4, sticky=tk.W)
        ttk.Label(main_frame, textvariable=self.left).grid(
            column=1, row=4, sticky=tk.W, padx=(5, 0)
        )

        ttk.Label(main_frame, text="Income: ($)").grid(column=0, row=5, sticky=tk.W)
        ttk.Label(main_frame, textvariable=self.income).grid(
            column=1, row=5, sticky=tk.W, padx=(5, 0)
        )

        ttk.Label(main_frame, text="Sell").grid(column=0, row=6, sticky=tk.W)
        ttk.Entry(main_frame, textvariable=self.sell_amt).grid(
            column=1, row=6, sticky=tk.W, padx=(5, 0)
        )

        ttk.Button(main_frame, text="Sell", command=self.sell).grid(
            column=1, row=7, sticky=tk.E, pady=(15, 0)
        )

    def sell(self) -> None:
        try:
            amt = self.sell_amt.get()
            if self.model.sell(amt):
                self.sold.set(self.sold.get() + amt)
                self.left.set(self.model.left)
                self.income.set(self.model.price * self.sold.get())
                self.sell_amt.set(0)
        except:
            pass
