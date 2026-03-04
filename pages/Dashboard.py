# # pages/1_Dashboard.py

# import streamlit as st
# import pandas as pd
# import plotly.graph_objects as go
# from utils.data_manager import load_trades
# from utils.analytics_engine import AnalyticsEngine

# st.set_page_config(page_title="Dashboard", page_icon="📊", layout="wide")
# st.title("📊 Dashboard")

# df = load_trades()

# if df.empty:
#     st.info("No trades logged yet. Head to **Log Trade** to record your first trade.")
#     st.stop()

# engine = AnalyticsEngine(df)

# # ── Key Metrics ──────────────────────────────────────────────────────────────
# st.subheader("Performance Summary")
# c1, c2, c3, c4, c5 = st.columns(5)
# c1.metric("Total Trades", len(df))
# c2.metric("Win Rate", f"{engine.win_rate()}%")
# c3.metric("Expectancy", f"{engine.expectancy()}R")
# c4.metric("Total R", f"{engine.total_r()}R")
# c5.metric("Max Drawdown", f"{engine.max_drawdown()}R")

# st.divider()

# # ── Cumulative R Chart ────────────────────────────────────────────────────────
# st.subheader("Cumulative R Curve")
# cum_r = df["actual_r"].cumsum().reset_index(drop=True)

# fig = go.Figure()
# fig.add_trace(go.Scatter(
#     y=cum_r,
#     x=list(range(1, len(cum_r) + 1)),
#     mode="lines+markers",
#     line=dict(color="#00C896", width=2),
#     marker=dict(size=5),
#     fill="tozeroy",
#     fillcolor="rgba(0, 200, 150, 0.1)",
#     name="Cumulative R",
# ))
# fig.update_layout(
#     xaxis_title="Trade #",
#     yaxis_title="Cumulative R",
#     plot_bgcolor="rgba(0,0,0,0)",
#     paper_bgcolor="rgba(0,0,0,0)",
#     hovermode="x unified",
#     margin=dict(l=0, r=0, t=10, b=0),
# )
# st.plotly_chart(fig, use_container_width=True)

# st.divider()

# # ── Recent Trades ─────────────────────────────────────────────────────────────
# st.subheader("Recent Trades")
# display_cols = ["date", "symbol", "session", "setup", "trade_type", "planned_r", "actual_r", "emotion_score"]
# recent = df[display_cols].tail(10).iloc[::-1]
# st.dataframe(recent, use_container_width=True, hide_index=True)

# pages/1_Dashboard.py

import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from utils.data_manager import load_trades
from utils.analytics_engine import AnalyticsEngine
from utils.theme import apply_theme

st.set_page_config(page_title="Dashboard", page_icon="📊", layout="wide")
apply_theme()
st.title("📊 Dashboard")

df = load_trades()

if df.empty:
    st.info("No trades logged yet. Head to **Log Trade** to record your first trade.")
    st.stop()

engine = AnalyticsEngine(df)

# ── Key Metrics ──────────────────────────────────────────────────────────────
st.subheader("Performance Summary")
c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Total Trades", len(df))
c2.metric("Win Rate", f"{engine.win_rate()}%")
c3.metric("Expectancy", f"{engine.expectancy()}R")
c4.metric("Total R", f"{engine.total_r()}R")
c5.metric("Max Drawdown", f"{engine.max_drawdown()}R")

st.divider()

# ── Cumulative R Chart ────────────────────────────────────────────────────────
st.subheader("Cumulative R Curve")
cum_r = df["actual_r"].cumsum().reset_index(drop=True)

fig = go.Figure()
fig.add_trace(go.Scatter(
    y=cum_r,
    x=list(range(1, len(cum_r) + 1)),
    mode="lines+markers",
    line=dict(color="#00C896", width=2),
    marker=dict(size=5),
    fill="tozeroy",
    fillcolor="rgba(0, 200, 150, 0.1)",
    name="Cumulative R",
))
fig.update_layout(
    xaxis_title="Trade #",
    yaxis_title="Cumulative R",
    plot_bgcolor="rgba(0,0,0,0)",
    paper_bgcolor="rgba(0,0,0,0)",
    hovermode="x unified",
    margin=dict(l=0, r=0, t=10, b=0),
    font=dict(family="DM Sans", color="#8892a4"),
    xaxis=dict(gridcolor="#1f2433", zerolinecolor="#1f2433"),
    yaxis=dict(gridcolor="#1f2433", zerolinecolor="#1f2433"),
)
st.plotly_chart(fig, use_container_width=True)

st.divider()

# ── Recent Trades ─────────────────────────────────────────────────────────────
st.subheader("Recent Trades")
display_cols = ["date", "symbol", "session", "setup", "trade_type", "planned_r", "actual_r", "emotion_score"]
recent = df[display_cols].tail(10).iloc[::-1]
st.dataframe(recent, use_container_width=True, hide_index=True)
