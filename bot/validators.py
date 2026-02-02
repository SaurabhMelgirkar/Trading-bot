def validate_symbol(symbol):
    if not symbol or not isinstance(symbol, str):
        raise ValueError("Symbol must be a non-empty string (e.g., BTCUSDT).")
    return symbol.upper()

def validate_side(side):
    valid_sides = ["BUY", "SELL"]
    if str(side).upper() not in valid_sides:
        raise ValueError(f"Side must be one of {valid_sides}.")
    return side.upper()

def validate_order_type(order_type):
    valid_types = ["MARKET", "LIMIT", "STOP", "TAKE_PROFIT", "STOP_MARKET", "TAKE_PROFIT_MARKET"]
    if str(order_type).upper() not in valid_types:
        raise ValueError(f"Order type must be one of {valid_types}.")
    return order_type.upper()

def validate_quantity(quantity):
    try:
        qty = float(quantity)
        if qty <= 0:
            raise ValueError
        return qty
    except (ValueError, TypeError):
        raise ValueError("Quantity must be a positive number.")

def validate_price(price, order_type):
    """
    Price is required for LIMIT orders.
    """
    if order_type.upper() in ["LIMIT", "STOP", "TAKE_PROFIT"]:
        try:
            p = float(price)
            if p <= 0:
                raise ValueError
            return p
        except (ValueError, TypeError):
            raise ValueError(f"Price is required and must be positive for {order_type} orders.")
    return None
