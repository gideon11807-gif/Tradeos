# config/settings.py

APP_NAME = "TradeOS"
APP_ICON = "📈"
DATA_PATH = "data/trades.csv"
DEFAULT_SIMULATIONS = 1000

# Trade sessions
SESSIONS = [
    "London",
    "New York",
    "Asia",
    "London-NY Overlap",
    "Other",
]

# Setup tags — extend as your playbook grows
SETUPS = [
    "London BOS",
    "NY FVG",
    "Asia Range",
    "OB Retest",
    "Liquidity Sweep",
    "CISD",
    "Other",
]

TRADE_TYPES = ["Buy", "Sell"]

# Emotion scale labels (1–5)
EMOTION_LABELS = {
    1: "😤 Revenge / Frustrated",
    2: "😟 Anxious / Unsure",
    3: "😐 Neutral",
    4: "🙂 Confident",
    5: "😎 In the Zone",
}

# CSV column order — the single source of truth for the schema
TRADE_COLUMNS = [
    "date",
    "symbol",
    "session",
    "setup",
    "trade_type",
    "entry",
    "stop_loss",
    "take_profit",
    "exit_price",
    "planned_r",
    "actual_r",
    "emotion_score",
    "notes",
]