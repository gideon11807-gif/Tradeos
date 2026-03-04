# # pages/3_Analytics.py

# import streamlit as st
# from utils.data_manager import load_trades
# from utils.analytics_engine import AnalyticsEngine

# st.set_page_config(page_title="Analytics", page_icon="🔬", layout="wide")
# st.title("🔬 Analytics")

# df = load_trades()

# if df.empty:
#     st.info("No trades yet. Log some trades to unlock analytics.")
#     st.stop()

# engine = AnalyticsEngine(df)

# # ── Extended Metrics ──────────────────────────────────────────────────────────
# st.subheader("Extended Metrics")
# c1, c2, c3 = st.columns(3)
# c1.metric("Profit Factor", engine.profit_factor())
# c2.metric("Sharpe Ratio (R)", engine.sharpe_ratio())
# c3.metric("Total Trades", len(df))

# st.divider()

# # ── By Setup ──────────────────────────────────────────────────────────────────
# st.subheader("Performance by Setup")
# setup_df = engine.stats_by_setup()
# if setup_df.empty:
#     st.caption("No setup data available.")
# else:
#     st.dataframe(setup_df, use_container_width=True, hide_index=True)

# st.divider()

# # ── By Session ────────────────────────────────────────────────────────────────
# st.subheader("Performance by Session")
# session_df = engine.stats_by_session()
# if session_df.empty:
#     st.caption("No session data available.")
# else:
#     st.dataframe(session_df, use_container_width=True, hide_index=True)

# st.divider()

# # ── Emotion vs Performance ────────────────────────────────────────────────────
# if "emotion_score" in df.columns and df["emotion_score"].notna().any():
#     st.subheader("Emotional State vs Actual R")
#     emotion_perf = (
#         df.groupby("emotion_score")["actual_r"]
#         .agg(["mean", "count"])
#         .rename(columns={"mean": "Avg R", "count": "Trades"})
#         .round(3)
#     )
#     emotion_perf.index.name = "Emotion Score"
#     st.dataframe(emotion_perf, use_container_width=True)

# pages/3_Analytics.py

import streamlit as st
from utils.data_manager import load_trades
from utils.analytics_engine import AnalyticsEngine
from utils.theme import apply_theme

st.set_page_config(page_title="Analytics", page_icon="🔬", layout="wide")
apply_theme()
st.title("🔬 Analytics")

df = load_trades()

if df.empty:
    st.info("No trades yet. Log some trades to unlock analytics.")
    st.stop()

engine = AnalyticsEngine(df)

# ── Extended Metrics ──────────────────────────────────────────────────────────
st.subheader("Extended Metrics")
c1, c2, c3 = st.columns(3)
c1.metric("Profit Factor", engine.profit_factor())
c2.metric("Sharpe Ratio (R)", engine.sharpe_ratio())
c3.metric("Total Trades", len(df))

st.divider()

# ── By Setup ──────────────────────────────────────────────────────────────────
st.subheader("Performance by Setup")
setup_df = engine.stats_by_setup()
if setup_df.empty:
    st.caption("No setup data available.")
else:
    st.dataframe(setup_df, use_container_width=True, hide_index=True)

st.divider()

# ── By Session ────────────────────────────────────────────────────────────────
st.subheader("Performance by Session")
session_df = engine.stats_by_session()
if session_df.empty:
    st.caption("No session data available.")
else:
    st.dataframe(session_df, use_container_width=True, hide_index=True)

st.divider()

# ── Emotion vs Performance ────────────────────────────────────────────────────
if "emotion_score" in df.columns and df["emotion_score"].notna().any():
    st.subheader("Emotional State vs Actual R")
    emotion_perf = (
        df.groupby("emotion_score")["actual_r"]
        .agg(["mean", "count"])
        .rename(columns={"mean": "Avg R", "count": "Trades"})
        .round(3)
    )
    emotion_perf.index.name = "Emotion Score"
    st.dataframe(emotion_perf, use_container_width=True)