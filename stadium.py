from group import Group


class Stadium:
    def __init__(self, seat_groups: list[Group]) -> None:
        self.seat_groups = seat_groups
