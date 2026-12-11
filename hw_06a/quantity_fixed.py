class Quantity:
    def __init__(self, high):
        self.high = high

    def __set_name__(self, owner, name):
        self.slot = "_" + name

    def __get__(self, instance, owner):
        if instance is None:
            return self
        return getattr(instance, self.slot, 0)

    def __set__(self, instance, value):
        if value > self.high:
            raise ValueError("too many")
        setattr(instance, self.slot, value)


class Shelf:
    boxes = Quantity(50)
