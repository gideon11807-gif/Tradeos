# # utils/calculations.py

# def _calculate_risk_and_delta(entry: float, stop_loss: float, price: float, trade_type: str) -> tuple[float, float]:
#     """Shared logic for computing risk and a price delta based on trade direction."""
#     if trade_type == "Buy":
#         return entry - stop_loss, price - entry
#     return stop_loss - entry, entry - price


# def calculate_r(entry: float, stop_loss: float, take_profit: float, trade_type: str) -> float:
#     """Calculate the planned R-multiple (reward-to-risk ratio)."""
#     risk, reward = _calculate_risk_and_delta(entry, stop_loss, take_profit, trade_type)
#     if risk == 0:
#         return 0.0
#     return round(reward / risk, 2)


# def calculate_profit_r(entry: float, stop_loss: float, exit_price: float, trade_type: str) -> float:
#     """Calculate the actual R-multiple achieved at exit."""
#     risk, result = _calculate_risk_and_delta(entry, stop_loss, exit_price, trade_type)
#     if risk == 0:
#         return 0.0
#     return round(result / risk, 2)

# utils/calculations.py


def _calculate_risk_and_delta(
    entry: float, stop_loss: float, price: float, trade_type: str
) -> tuple[float, float]:
    """Shared directional logic: returns (risk, delta) based on trade type."""
    if trade_type == "Buy":
        return entry - stop_loss, price - entry
    return stop_loss - entry, entry - price


def calculate_r(
    entry: float, stop_loss: float, take_profit: float, trade_type: str
) -> float:
    """Calculate the planned R-multiple (reward-to-risk ratio)."""
    risk, reward = _calculate_risk_and_delta(entry, stop_loss, take_profit, trade_type)
    if risk == 0:
        return 0.0
    return round(reward / risk, 2)


def calculate_profit_r(
    entry: float, stop_loss: float, exit_price: float, trade_type: str
) -> float:
    """Calculate the actual R-multiple achieved at exit."""
    risk, result = _calculate_risk_and_delta(entry, stop_loss, exit_price, trade_type)
    if risk == 0:
        return 0.0
    return round(result / risk, 2)