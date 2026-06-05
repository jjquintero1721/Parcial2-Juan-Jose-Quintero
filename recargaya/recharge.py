def calculate_recharge(amount: int, premium: bool = False) -> dict:
    if amount < 1000:
        raise ValueError("El monto debe estar entre $1.000 y $50.000")
    return {"amount": amount, "bonus_percent": 0}
