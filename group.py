class Group:
    def __init__(self, name: str, price: float, capacity: int) -> None:
        self.name = name
        self.price = price
        self.capacity = capacity
        self.left = capacity
        self.observers = []

    def sell(self, amt: int) -> bool:
        if amt <= self.left:
            self.left = self.left - amt
            self.notify()
            return True
        return False

    def subscribe(self, callback) -> None:
        self.observers.append(callback)

    def notify(self) -> None:
        for observer in self.observers:
            observer()
