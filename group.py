class Group:
    def __init__(self, name: str, price: float, capacity: int) -> None:
        self.name = name
        self.price = price
        self.capacity = capacity
        self.left = capacity

    def sell(self, amt: int) -> bool:
        self.left = self.left - amt if amt <= self.left else self.left
        return amt <= self.left
