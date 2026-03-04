# # pages/4_Monte_Carlo.py

# import streamlit as st
# import plotly.graph_objects as go
# import numpy as np
# from utils.data_manager import load_trades
# from utils.monte_carlo import run_monte_carlo, monte_carlo_summary
# from config.settings import DEFAULT_SIMULATIONS

# st.set_page_config(page_title="Monte Carlo", page_icon="🎲", layout="wide")
# st.title("🎲 Monte Carlo Simulation")
# st.caption("Stress-test your edge by resampling your trade history thousands of times.")

# df = load_trades()

# if df.empty or df["actual_r"].dropna().empty:
#     st.info("No trades available. Log some trades first.")
#     st.stop()

# r_values = df["actual_r"].dropna().values

# # ── Controls ──────────────────────────────────────────────────────────────────
# simulations = st.slider("Number of Simulations", 100, 5000, DEFAULT_SIMULATIONS, step=100)

# if st.button("▶ Run Simulation", use_container_width=True):
#     with st.spinner("Running simulations..."):
#         results = run_monte_carlo(r_values, simulations=simulations)
#         summary = monte_carlo_summary(results)

#     # ── Summary Metrics ───────────────────────────────────────────────────────
#     st.subheader("Simulation Summary")
#     c1, c2, c3, c4 = st.columns(4)
#     c1.metric("Median Final R", f"{summary['median_r']}R")
#     c2.metric("10th Percentile", f"{summary['p10_r']}R")
#     c3.metric("90th Percentile", f"{summary['p90_r']}R")
#     c4.metric("Ruin Rate", f"{summary['ruin_rate']}%",
#               help="% of simulations where equity went negative at any point")

#     st.divider()

#     # ── Equity Curves Chart ───────────────────────────────────────────────────
#     st.subheader("Simulated Equity Curves")
#     fig = go.Figure()

#     # Plot a random sample of curves for readability
#     sample_idx = np.random.choice(len(results), size=min(200, len(results)), replace=False)
#     for i in sample_idx:
#         fig.add_trace(go.Scatter(
#             y=results[i],
#             mode="lines",
#             line=dict(width=0.5, color="rgba(100, 180, 255, 0.15)"),
#             showlegend=False,
#             hoverinfo="skip",
#         ))

#     # Overlay median curve
#     median_curve = np.median(results, axis=0)
#     fig.add_trace(go.Scatter(
#         y=median_curve,
#         mode="lines",
#         line=dict(width=2.5, color="#00C896"),
#         name="Median",
#     ))

#     fig.update_layout(
#         xaxis_title="Trade #",
#         yaxis_title="Cumulative R",
#         plot_bgcolor="rgba(0,0,0,0)",
#         paper_bgcolor="rgba(0,0,0,0)",
#         margin=dict(l=0, r=0, t=10, b=0),
#     )
#     st.plotly_chart(fig, use_container_width=True)

# pages/4_Monte_Carlo.py

import streamlit as st
import plotly.graph_objects as go
import numpy as np
from utils.data_manager import load_trades
from utils.monte_carlo import run_monte_carlo, monte_carlo_summary
from utils.theme import apply_theme
from config.settings import DEFAULT_SIMULATIONS

st.set_page_config(page_title="Monte Carlo", page_icon="🎲", layout="wide")
apply_theme()
st.title("🎲 Monte Carlo Simulation")
st.caption("Stress-test your edge by resampling your trade history thousands of times.")

df = load_trades()

if df.empty or df["actual_r"].dropna().empty:
    st.info("No trades available. Log some trades first.")
    st.stop()

r_values = df["actual_r"].dropna().values

# ── Controls ──────────────────────────────────────────────────────────────────
simulations = st.slider("Number of Simulations", 100, 5000, DEFAULT_SIMULATIONS, step=100)

if st.button("▶ Run Simulation", use_container_width=True):
    with st.spinner("Running simulations..."):
        results = run_monte_carlo(r_values, simulations=simulations)
        summary = monte_carlo_summary(results)

    # ── Summary Metrics ───────────────────────────────────────────────────────
    st.subheader("Simulation Summary")
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Median Final R", f"{summary['median_r']}R")
    c2.metric("10th Percentile", f"{summary['p10_r']}R")
    c3.metric("90th Percentile", f"{summary['p90_r']}R")
    c4.metric("Ruin Rate", f"{summary['ruin_rate']}%",
              help="% of simulations where equity went negative at any point")

    st.divider()

    # ── Equity Curves Chart ───────────────────────────────────────────────────
    st.subheader("Simulated Equity Curves")
    fig = go.Figure()

    # Plot a random sample of curves for readability
    sample_idx = np.random.choice(len(results), size=min(200, len(results)), replace=False)
    for i in sample_idx:
        fig.add_trace(go.Scatter(
            y=results[i],
            mode="lines",
            line=dict(width=0.5, color="rgba(100, 180, 255, 0.15)"),
            showlegend=False,
            hoverinfo="skip",
        ))

    # Overlay median curve
    median_curve = np.median(results, axis=0)
    fig.add_trace(go.Scatter(
        y=median_curve,
        mode="lines",
        line=dict(width=2.5, color="#00C896"),
        name="Median",
    ))

    fig.update_layout(
        xaxis_title="Trade #",
        yaxis_title="Cumulative R",
        plot_bgcolor="rgba(0,0,0,0)",
        paper_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=0, r=0, t=10, b=0),
        font=dict(family="DM Sans", color="#8892a4"),
        xaxis=dict(gridcolor="#1f2433", zerolinecolor="#1f2433"),
        yaxis=dict(gridcolor="#1f2433", zerolinecolor="#1f2433"),
    )
    st.plotly_chart(fig, use_container_width=True)