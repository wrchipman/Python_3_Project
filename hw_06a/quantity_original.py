class Quantity:
    def __init__(self, high):
        self.high = high
        self.amount = 0

    def __get__(self, instance, owner):
        return self.amount

    def __set__(self, instance, value):
        if value > self.high:
            raise ValueError("too many")
        self.amount = value


class Shelf:
    boxes = Quantity(50)
