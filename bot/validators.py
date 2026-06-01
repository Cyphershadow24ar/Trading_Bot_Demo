class ValidationError(ValueError):
    """Raised when user-supplied input fails a validation check."""
    pass

def validate_symbol(symbol: str) -> str:
    if not isinstance(symbol, str) or not symbol.strip():
        raise ValidationError("Symbol must be a clean, non-empty string.")
    return symbol.strip().upper()

def validate_side(side: str) -> str:
    if not isinstance(side, str):
        raise ValidationError("Side must be a string.")
    side_upper = side.strip().upper()
    if side_upper not in ('BUY', 'SELL'):
        raise ValidationError("Side must strictly equal 'BUY' or 'SELL'.")
    return side_upper

def validate_order_type(order_type: str) -> str:
    if not isinstance(order_type, str):
        raise ValidationError("Order type must be a string.")
    type_upper = order_type.strip().upper()
    if type_upper not in ('MARKET', 'LIMIT', 'STOP_MARKET'):
        raise ValidationError("Order type must strictly equal 'MARKET' or 'LIMIT'.")
    return type_upper

def validate_quantity(quantity) -> float:
    try:
        qty = float(quantity)
        if qty <= 0:
            raise ValueError
        return qty
    except (ValueError, TypeError):
        raise ValidationError("Quantity must be a positive value greater than zero.")

def validate_price(price) -> float:
    try:
        p = float(price)
        if p <= 0:
            raise ValueError
        return p
    except (ValueError, TypeError):
        raise ValidationError("Price must be a positive value greater than zero.")
