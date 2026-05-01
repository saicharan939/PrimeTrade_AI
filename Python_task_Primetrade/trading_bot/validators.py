def validate_order_type_params(order_type: str, price: float = None, stop_price: float = None):
    """
    Validates that the provided parameters match the requirements for the given order type.
    """
    order_type = order_type.upper()
    if order_type == "LIMIT":
        if price is None or price <= 0:
            raise ValueError("LIMIT orders require a valid positive 'price'.")
    elif order_type == "STOP_LIMIT":
        if price is None or price <= 0:
            raise ValueError("STOP_LIMIT orders require a valid positive 'price'.")
        if stop_price is None or stop_price <= 0:
            raise ValueError("STOP_LIMIT orders require a valid positive 'stop_price'.")
    elif order_type == "MARKET":
        if price is not None or stop_price is not None:
            # We can just ignore them, or raise an error for strictness. Let's just log a warning in orders.py instead.
            pass
    else:
        raise ValueError(f"Unsupported order type: {order_type}")

def validate_quantity(quantity: float):
    if quantity <= 0:
        raise ValueError("Quantity must be greater than 0.")

def validate_symbol(symbol: str):
    if not symbol or len(symbol) < 3:
        raise ValueError("Invalid symbol format.")
    return symbol.upper()

def validate_side(side: str):
    side = side.upper()
    if side not in ["BUY", "SELL"]:
        raise ValueError("Side must be either BUY or SELL.")
    return side
