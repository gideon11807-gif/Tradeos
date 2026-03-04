# # # # # # pages/log_trade.py

# # # # # import os
# # # # # import pandas as pd
# # # # # import streamlit as st

# # # # # from utils.calculations import calculate_r, calculate_profit_r

# # # # # DATA_PATH = "data/trades.csv"


# # # # # def load_trades() -> pd.DataFrame:
# # # # #     if os.path.exists(DATA_PATH):
# # # # #         return pd.read_csv(DATA_PATH)
# # # # #     return pd.DataFrame()


# # # # # def save_trade(trade: dict) -> None:
# # # # #     df = pd.concat([load_trades(), pd.DataFrame([trade])], ignore_index=True)
# # # # #     os.makedirs(os.path.dirname(DATA_PATH), exist_ok=True)
# # # # #     df.to_csv(DATA_PATH, index=False)


# # # # # st.title("Log Trade")

# # # # # symbol = st.text_input("Symbol")
# # # # # trade_type = st.selectbox("Trade Type", ["Buy", "Sell"])
# # # # # entry = st.number_input("Entry", format="%.5f")
# # # # # stop_loss = st.number_input("Stop Loss", format="%.5f")
# # # # # take_profit = st.number_input("Take Profit", format="%.5f")
# # # # # exit_price = st.number_input("Exit Price", format="%.5f")

# # # # # if st.button("Save Trade"):
# # # # #     if not symbol.strip():
# # # # #         st.error("Please enter a symbol.")
# # # # #     else:
# # # # #         trade = {
# # # # #             "symbol": symbol.strip().upper(),
# # # # #             "trade_type": trade_type,
# # # # #             "entry": entry,
# # # # #             "stop_loss": stop_loss,
# # # # #             "take_profit": take_profit,
# # # # #             "exit_price": exit_price,
# # # # #             "planned_r": calculate_r(entry, stop_loss, take_profit, trade_type),
# # # # #             "actual_r": calculate_profit_r(entry, stop_loss, exit_price, trade_type),
# # # # #         }
# # # # #         save_trade(trade)
# # # # #         st.success(f"Trade for **{trade['symbol']}** saved — Planned R: `{trade['planned_r']}` | Actual R: `{trade['actual_r']}`")

# # # # # pages/log_trade.py

# # # # import os
# # # # import pandas as pd
# # # # import streamlit as st

# # # # from utils.calculations import calculate_r, calculate_profit_r

# # # # DATA_PATH = "data/trades.csv"


# # # # def load_trades() -> pd.DataFrame:
# # # #     if os.path.exists(DATA_PATH):
# # # #         return pd.read_csv(DATA_PATH)
# # # #     return pd.DataFrame()


# # # # def save_trade(trade: dict) -> None:
# # # #     df = pd.concat([load_trades(), pd.DataFrame([trade])], ignore_index=True)
# # # #     os.makedirs(os.path.dirname(DATA_PATH), exist_ok=True)
# # # #     df.to_csv(DATA_PATH, index=False)


# # # # st.title("Log Trade")

# # # # symbol = st.text_input("Symbol")
# # # # trade_type = st.selectbox("Trade Type", ["Buy", "Sell"])
# # # # entry = st.number_input("Entry", format="%.5f")
# # # # stop_loss = st.number_input("Stop Loss", format="%.5f")
# # # # take_profit = st.number_input("Take Profit", format="%.5f")
# # # # exit_price = st.number_input("Exit Price", format="%.5f")

# # # # if st.button("Save Trade"):
# # # #     if not symbol.strip():
# # # #         st.error("Please enter a symbol.")
# # # #     else:
# # # #         trade = {
# # # #             "symbol": symbol.strip().upper(),
# # # #             "trade_type": trade_type,
# # # #             "entry": entry,
# # # #             "stop_loss": stop_loss,
# # # #             "take_profit": take_profit,
# # # #             "exit_price": exit_price,
# # # #             "planned_r": calculate_r(entry, stop_loss, take_profit, trade_type),
# # # #             "actual_r": calculate_profit_r(entry, stop_loss, exit_price, trade_type),
# # # #         }
# # # #         save_trade(trade)
# # # #         st.success(f"Trade for **{trade['symbol']}** saved — Planned R: `{trade['planned_r']}` | Actual R: `{trade['actual_r']}`")

# # # # pages/2_Log_Trade.py

# # # import streamlit as st
# # # from config.settings import SESSIONS, SETUPS, TRADE_TYPES, EMOTION_LABELS
# # # from utils.calculations import calculate_r, calculate_profit_r
# # # from utils.data_manager import save_trade

# # # st.set_page_config(page_title="Log Trade", page_icon="📝", layout="centered")
# # # st.title("📝 Log Trade")

# # # with st.form("trade_form", clear_on_submit=True):
# # #     col1, col2 = st.columns(2)

# # #     with col1:
# # #         symbol = st.text_input("Symbol", placeholder="e.g. EURUSD, XAUUSD")
# # #         trade_type = st.selectbox("Trade Type", TRADE_TYPES)
# # #         session = st.selectbox("Session", SESSIONS)
# # #         setup = st.selectbox("Setup", SETUPS)

# # #     with col2:
# # #         entry = st.number_input("Entry Price", format="%.5f", min_value=0.0)
# # #         stop_loss = st.number_input("Stop Loss", format="%.5f", min_value=0.0)
# # #         take_profit = st.number_input("Take Profit", format="%.5f", min_value=0.0)
# # #         exit_price = st.number_input("Exit Price", format="%.5f", min_value=0.0)

# # #     emotion_score = st.select_slider(
# # #         "Emotional State",
# # #         options=list(EMOTION_LABELS.keys()),
# # #         value=3,
# # #         format_func=lambda x: EMOTION_LABELS[x],
# # #     )
# # #     notes = st.text_area("Notes", placeholder="What happened? Any deviations from your plan?", height=100)

# # #     submitted = st.form_submit_button("💾 Save Trade", use_container_width=True)

# # # if submitted:
# # #     if not symbol.strip():
# # #         st.error("Please enter a symbol.")
# # #     elif entry == stop_loss:
# # #         st.error("Entry and Stop Loss cannot be the same — risk would be zero.")
# # #     else:
# # #         planned_r = calculate_r(entry, stop_loss, take_profit, trade_type)
# # #         actual_r = calculate_profit_r(entry, stop_loss, exit_price, trade_type)

# # #         save_trade({
# # #             "symbol": symbol.strip().upper(),
# # #             "session": session,
# # #             "setup": setup,
# # #             "trade_type": trade_type,
# # #             "entry": entry,
# # #             "stop_loss": stop_loss,
# # #             "take_profit": take_profit,
# # #             "exit_price": exit_price,
# # #             "planned_r": planned_r,
# # #             "actual_r": actual_r,
# # #             "emotion_score": emotion_score,
# # #             "notes": notes.strip(),
# # #         })

# # #         st.success(f"✅ Trade saved for **{symbol.strip().upper()}**")

# # #         m1, m2, m3 = st.columns(3)
# # #         m1.metric("Planned R", f"{planned_r}R")
# # #         m2.metric("Actual R", f"{actual_r}R")
# # #         delta_r = round(actual_r - planned_r, 2)
# # #         m3.metric("vs Plan", f"{delta_r:+}R", delta=delta_r)

# # def load_trades() -> pd.DataFrame:
# #     """
# #     Load all trades from CSV.
# #     Always returns a DataFrame with the correct columns,
# #     even if the file is empty or missing.
# #     """
# #     _ensure_data_file()
    
# #     try:
# #         df = pd.read_csv(DATA_PATH)
# #     except pd.errors.EmptyDataError:
# #         # File exists but has no content at all
# #         return pd.DataFrame(columns=TRADE_COLUMNS)

# #     if df.empty:
# #         return pd.DataFrame(columns=TRADE_COLUMNS)

# #     # Guarantee every expected column exists
# #     for col in TRADE_COLUMNS:
# #         if col not in df.columns:
# #             df[col] = None

# #     # Parse date column
# #     if "date" in df.columns:
# #         df["date"] = pd.to_datetime(df["date"], errors="coerce")

# #     return df[TRADE_COLUMNS]
# # ```

# # The key addition is the `try/except pd.errors.EmptyDataError` — when the CSV has zero bytes or only whitespace, pandas throws that error instead of returning an empty DataFrame.

# # Also quickly check your `trades.csv` file — open it and see if it has the header row. It should look like this and nothing else:
# # ```
# # date,symbol,session,setup,trade_type,entry,stop_loss,take_profit,exit_price,planned_r,actual_r,emotion_score,notes

# # pages/log_trade.py

# import os
# import pandas as pd
# import streamlit as st

# from utils.calculations import calculate_r, calculate_profit_r

# DATA_PATH = "data/trades.csv"


# def load_trades() -> pd.DataFrame:
#     if os.path.exists(DATA_PATH):
#         return pd.read_csv(DATA_PATH)
#     return pd.DataFrame()


# def save_trade(trade: dict) -> None:
#     df = pd.concat([load_trades(), pd.DataFrame([trade])], ignore_index=True)
#     os.makedirs(os.path.dirname(DATA_PATH), exist_ok=True)
#     df.to_csv(DATA_PATH, index=False)


# st.title("Log Trade")

# symbol = st.text_input("Symbol")
# trade_type = st.selectbox("Trade Type", ["Buy", "Sell"])
# entry = st.number_input("Entry", format="%.5f")
# stop_loss = st.number_input("Stop Loss", format="%.5f")
# take_profit = st.number_input("Take Profit", format="%.5f")
# exit_price = st.number_input("Exit Price", format="%.5f")

# if st.button("Save Trade"):
#     if not symbol.strip():
#         st.error("Please enter a symbol.")
#     else:
#         trade = {
#             "symbol": symbol.strip().upper(),
#             "trade_type": trade_type,
#             "entry": entry,
#             "stop_loss": stop_loss,
#             "take_profit": take_profit,
#             "exit_price": exit_price,
#             "planned_r": calculate_r(entry, stop_loss, take_profit, trade_type),
#             "actual_r": calculate_profit_r(entry, stop_loss, exit_price, trade_type),
#         }
#         save_trade(trade)
#         st.success(f"Trade for **{trade['symbol']}** saved — Planned R: `{trade['planned_r']}` | Actual R: `{trade['actual_r']}`")

# pages/2_Log_Trade.py

import streamlit as st
from config.settings import SESSIONS, SETUPS, TRADE_TYPES, EMOTION_LABELS
from utils.calculations import calculate_r, calculate_profit_r
from utils.data_manager import save_trade
from utils.theme import apply_theme

st.set_page_config(page_title="Log Trade", page_icon="📝", layout="centered")
apply_theme()
st.title("📝 Log Trade")

with st.form("trade_form", clear_on_submit=True):
    col1, col2 = st.columns(2)

    with col1:
        symbol = st.text_input("Symbol", placeholder="e.g. EURUSD, XAUUSD")
        trade_type = st.selectbox("Trade Type", TRADE_TYPES)
        session = st.selectbox("Session", SESSIONS)
        setup = st.selectbox("Setup", SETUPS)

    with col2:
        entry = st.number_input("Entry Price", format="%.5f", min_value=0.0)
        stop_loss = st.number_input("Stop Loss", format="%.5f", min_value=0.0)
        take_profit = st.number_input("Take Profit", format="%.5f", min_value=0.0)
        exit_price = st.number_input("Exit Price", format="%.5f", min_value=0.0)

    emotion_score = st.select_slider(
        "Emotional State",
        options=list(EMOTION_LABELS.keys()),
        value=3,
        format_func=lambda x: EMOTION_LABELS[x],
    )
    notes = st.text_area("Notes", placeholder="What happened? Any deviations from your plan?", height=100)

    submitted = st.form_submit_button("💾 Save Trade", use_container_width=True)

if submitted:
    if not symbol.strip():
        st.error("Please enter a symbol.")
    elif entry == stop_loss:
        st.error("Entry and Stop Loss cannot be the same — risk would be zero.")
    else:
        planned_r = calculate_r(entry, stop_loss, take_profit, trade_type)
        actual_r = calculate_profit_r(entry, stop_loss, exit_price, trade_type)

        save_trade({
            "symbol": symbol.strip().upper(),
            "session": session,
            "setup": setup,
            "trade_type": trade_type,
            "entry": entry,
            "stop_loss": stop_loss,
            "take_profit": take_profit,
            "exit_price": exit_price,
            "planned_r": planned_r,
            "actual_r": actual_r,
            "emotion_score": emotion_score,
            "notes": notes.strip(),
        })

        st.success(f"✅ Trade saved for **{symbol.strip().upper()}**")

        m1, m2, m3 = st.columns(3)
        m1.metric("Planned R", f"{planned_r}R")
        m2.metric("Actual R", f"{actual_r}R")
        delta_r = round(actual_r - planned_r, 2)
        m3.metric("vs Plan", f"{delta_r:+}R", delta=delta_r)