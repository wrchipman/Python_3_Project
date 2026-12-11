from quantity_fixed import Quantity, Shelf

top = Shelf()
bottom = Shelf()
top.boxes = 30
print(bottom.boxes)
print(top.boxes)
try:
    top.boxes = 60
except ValueError as exc:
    print("ValueError:", exc)
print(isinstance(Shelf.boxes, Quantity))
