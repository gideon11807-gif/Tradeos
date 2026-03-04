# utils/session_detector.py
"""
Auto-detect the forex trading session from a trade timestamp.

All session times are defined in UTC, then converted from the
trader's local timezone (Nairobi, UTC+3) automatically.

Session windows (UTC):
  Asia          00:00 - 08:00
  London        07:00 - 16:00
  London-NY     12:00 - 16:00  (overlap, checked before London)
  New York      12:00 - 20:00
  Other         everything else (weekend / off-hours)
"""

from datetime import datetime, timezone, timedelta
import pandas as pd

# Trader local timezone offset
TRADER_UTC_OFFSET = timedelta(hours=3)  # Nairobi EAT = UTC+3

# Session windows in UTC (hour, minute)
SESSION_WINDOWS = [
    ("London-NY Overlap", 12, 0, 16, 0),
    ("New York",          12, 0, 20, 0),
    ("London",             7, 0, 16, 0),
    ("Asia",               0, 0,  8, 0),
]


def _to_utc_hour(dt: datetime) -> float:
    """Convert a naive datetime (assumed local Nairobi) to UTC decimal hour."""
    utc_dt = dt - TRADER_UTC_OFFSET
    return utc_dt.hour + utc_dt.minute / 60


def detect_session(dt) -> str:
    """
    Given a datetime (string, pd.Timestamp, or datetime), return the
    session name: 'Asia', 'London', 'London-NY Overlap', 'New York', or 'Other'.
    """
    if pd.isna(dt) or dt is None:
        return "Other"

    # Normalise to datetime
    if isinstance(dt, str):
        try:
            dt = pd.to_datetime(dt)
        except Exception:
            return "Other"

    if isinstance(dt, pd.Timestamp):
        dt = dt.to_pydatetime()

    # Skip weekends (Saturday=5, Sunday=6 in UTC)
    utc_dt = dt - TRADER_UTC_OFFSET
    if utc_dt.weekday() >= 5:
        return "Other"

    utc_hour = _to_utc_hour(dt)

    for session_name, start_h, start_m, end_h, end_m in SESSION_WINDOWS:
        start = start_h + start_m / 60
        end   = end_h   + end_m   / 60
        if start <= utc_hour < end:
            return session_name

    return "Other"


def apply_session_detection(df: pd.DataFrame) -> pd.DataFrame:
    """
    For every row in df where session is 'Other' or blank,
    auto-detect the session from the 'date' column and fill it in.
    Returns the updated DataFrame.
    """
    if "date" not in df.columns or "session" not in df.columns:
        return df

    df = df.copy()
    needs_detection = df["session"].isna() | (df["session"].astype(str).str.strip() == "Other")

    df.loc[needs_detection, "session"] = df.loc[needs_detection, "date"].apply(detect_session)
    return df