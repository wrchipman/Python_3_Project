def shipping_cost(weight_kg: float, express: bool) -> float:
    if weight_kg <= 0:
        raise ValueError("weight must be positive")
    if weight_kg > 20:
        raise ValueError("parcel too heavy")
    if weight_kg <= 1:
        price = 4.0
    elif weight_kg <= 5:
        price = 7.5
    else:
        price = 15.0
    return price * 1.5 if express else price
