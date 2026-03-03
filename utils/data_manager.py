# # utils/data_manager.py

# import os
# import pandas as pd
# from datetime import datetime
# from config.settings import DATA_PATH, TRADE_COLUMNS


# def _ensure_data_file() -> None:
#     """Create the CSV with correct headers if it doesn't exist yet."""
#     os.makedirs(os.path.dirname(DATA_PATH), exist_ok=True)
#     if not os.path.exists(DATA_PATH):
#         pd.DataFrame(columns=TRADE_COLUMNS).to_csv(DATA_PATH, index=False)


# def load_trades() -> pd.DataFrame:
#     """
#     Load all trades from CSV.
#     Always returns a DataFrame with the correct columns,
#     even if the file is empty or missing.
#     """
#     _ensure_data_file()
#     df = pd.read_csv(DATA_PATH)

#     # Guarantee every expected column exists (safe for schema migrations)
#     for col in TRADE_COLUMNS:
#         if col not in df.columns:
#             df[col] = None

#     # Parse date column if present
#     if not df.empty and "date" in df.columns:
#         df["date"] = pd.to_datetime(df["date"], errors="coerce")

#     return df[TRADE_COLUMNS]


# def save_trade(trade: dict) -> None:
#     """
#     Append a single trade dict to the CSV.
#     Adds a timestamp if 'date' is not already set.
#     """
#     if "date" not in trade or not trade["date"]:
#         trade["date"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

#     # Ensure all columns present, fill missing with None
#     row = {col: trade.get(col, None) for col in TRADE_COLUMNS}

#     existing = load_trades()
#     updated = pd.concat([existing, pd.DataFrame([row])], ignore_index=True)
#     updated.to_csv(DATA_PATH, index=False)


# def delete_trade(index: int) -> None:
#     """Delete a trade by its DataFrame index."""
#     df = load_trades()
#     if index not in df.index:
#         raise IndexError(f"Trade index {index} not found.")
#     df = df.drop(index=index).reset_index(drop=True)
#     df.to_csv(DATA_PATH, index=False)


# def update_trade(index: int, updated_fields: dict) -> None:
#     """Update specific fields of a trade by its DataFrame index."""
#     df = load_trades()
#     if index not in df.index:
#         raise IndexError(f"Trade index {index} not found.")
#     for field, value in updated_fields.items():
#         if field in TRADE_COLUMNS:
#             df.at[index, field] = value
#     df.to_csv(DATA_PATH, index=False)


# def get_trade_count() -> int:
#     """Return total number of logged trades."""
#     return len(load_trades())


# def get_trades_by_setup(setup: str) -> pd.DataFrame:
#     """Filter trades by setup tag."""
#     df = load_trades()
#     return df[df["setup"] == setup]


# def get_trades_by_session(session: str) -> pd.DataFrame:
#     """Filter trades by session."""
#     df = load_trades()
#     return df[df["session"] == session]

# utils/data_manager.py

import os
import pandas as pd
from datetime import datetime
from config.settings import DATA_PATH, TRADE_COLUMNS


def _ensure_data_file() -> None:
    """Create the CSV with correct headers if it doesn't exist yet."""
    os.makedirs(os.path.dirname(DATA_PATH), exist_ok=True)
    if not os.path.exists(DATA_PATH):
        pd.DataFrame(columns=TRADE_COLUMNS).to_csv(DATA_PATH, index=False)


def load_trades() -> pd.DataFrame:
    """
    Load all trades from CSV.
    Always returns a DataFrame with the correct columns,
    even if the file is empty or missing.
    """
    _ensure_data_file()

    try:
        df = pd.read_csv(DATA_PATH)
    except pd.errors.EmptyDataError:
        # File exists but has no content at all
        return pd.DataFrame(columns=TRADE_COLUMNS)

    if df.empty:
        return pd.DataFrame(columns=TRADE_COLUMNS)

    # Guarantee every expected column exists (safe for schema migrations)
    for col in TRADE_COLUMNS:
        if col not in df.columns:
            df[col] = None

    # Parse date column if present
    if "date" in df.columns:
        df["date"] = pd.to_datetime(df["date"], errors="coerce")

    return df[TRADE_COLUMNS]


def save_trade(trade: dict) -> None:
    """
    Append a single trade dict to the CSV.
    Adds a timestamp if 'date' is not already set.
    """
    if "date" not in trade or not trade["date"]:
        trade["date"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Ensure all columns present, fill missing with None
    row = {col: trade.get(col, None) for col in TRADE_COLUMNS}

    existing = load_trades()
    updated = pd.concat([existing, pd.DataFrame([row])], ignore_index=True)
    updated.to_csv(DATA_PATH, index=False)


def delete_trade(index: int) -> None:
    """Delete a trade by its DataFrame index."""
    df = load_trades()
    if index not in df.index:
        raise IndexError(f"Trade index {index} not found.")
    df = df.drop(index=index).reset_index(drop=True)
    df.to_csv(DATA_PATH, index=False)


def update_trade(index: int, updated_fields: dict) -> None:
    """Update specific fields of a trade by its DataFrame index."""
    df = load_trades()
    if index not in df.index:
        raise IndexError(f"Trade index {index} not found.")
    for field, value in updated_fields.items():
        if field in TRADE_COLUMNS:
            df.at[index, field] = value
    df.to_csv(DATA_PATH, index=False)


def get_trade_count() -> int:
    """Return total number of logged trades."""
    return len(load_trades())


def get_trades_by_setup(setup: str) -> pd.DataFrame:
    """Filter trades by setup tag."""
    df = load_trades()
    return df[df["setup"] == setup]


def get_trades_by_session(session: str) -> pd.DataFrame:
    """Filter trades by session."""
    df = load_trades()
    return df[df["session"] == session]