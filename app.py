# # # # # main.py

# # # # import streamlit as st

# # # # st.set_page_config(
# # # #     page_title="TradeOS",
# # # #     page_icon="📈",
# # # #     layout="wide",
# # # # )

# # # # st.title("📈 TradeOS")
# # # # st.subheader("Trading Performance Operating System")
# # # # st.caption("Elite Trading Intelligence Platform")

# # # # st.divider()

# # # # col1, col2, col3 = st.columns(3)
# # # # col1.info("📝 Use **Log Trade** to record new trades.")
# # # # col2.info("📊 Use **Analytics** to review performance.")
# # # # col3.info("🎲 Use **Monte Carlo** to stress-test your edge.")

# # # # app.py

# # # import streamlit as st
# # # from config.settings import APP_NAME, APP_ICON

# # # st.set_page_config(
# # #     page_title=APP_NAME,
# # #     page_icon=APP_ICON,
# # #     layout="wide",
# # #     initial_sidebar_state="expanded",
# # # )

# # # st.title(f"{APP_ICON} {APP_NAME}")
# # # st.subheader("Trading Performance Operating System")
# # # st.caption("Track your edge. Understand your habits. Trade like a professional.")

# # # st.divider()

# # # col1, col2, col3, col4 = st.columns(4)
# # # col1.info("📝 **Log Trade**\nRecord a new trade with full context.")
# # # col2.info("📊 **Dashboard**\nKey metrics at a glance.")
# # # col3.info("🔬 **Analytics**\nDeep dive — setups, sessions, habits.")
# # # col4.info("🎲 **Monte Carlo**\nStress-test your edge.")

# # # app.py

# # import streamlit as st
# # from config.settings import APP_NAME, APP_ICON
# # from utils.theme import apply_theme

# # st.set_page_config(
# #     page_title=APP_NAME,
# #     page_icon=APP_ICON,
# #     layout="wide",
# #     initial_sidebar_state="expanded",
# # )
# # apply_theme()

# # # ── Hero ──────────────────────────────────────────────────────────────────────
# # st.markdown("""
# # <div style="padding: 2rem 0 1rem 0;">
# #     <div style="font-size:0.75rem; letter-spacing:0.2em; color:#c9a84c; text-transform:uppercase; margin-bottom:0.5rem;">
# #         Elite Trading Intelligence Platform
# #     </div>
# #     <h1 style="margin:0;">TradeOS</h1>
# #     <p style="color:#8892a4; font-size:1.05rem; margin-top:0.5rem; max-width:520px;">
# #         Track your edge. Understand your habits. Trade like a professional.
# #     </p>
# # </div>
# # """, unsafe_allow_html=True)

# # st.divider()

# # # ── Navigation Cards ──────────────────────────────────────────────────────────
# # col1, col2, col3, col4 = st.columns(4)

# # with col1:
# #     st.markdown("""
# #     <div style="background:#161a21; border:1px solid #1f2433; border-radius:14px; padding:1.4rem; border-top: 2px solid #c9a84c;">
# #         <div style="font-size:1.6rem; margin-bottom:0.5rem;">📊</div>
# #         <div style="font-family:'Rajdhani',sans-serif; font-size:1.1rem; font-weight:600; color:#eef0f4;">Dashboard</div>
# #         <div style="color:#8892a4; font-size:0.82rem; margin-top:0.3rem;">Key metrics at a glance</div>
# #     </div>
# #     """, unsafe_allow_html=True)

# # with col2:
# #     st.markdown("""
# #     <div style="background:#161a21; border:1px solid #1f2433; border-radius:14px; padding:1.4rem; border-top: 2px solid #c9a84c;">
# #         <div style="font-size:1.6rem; margin-bottom:0.5rem;">📝</div>
# #         <div style="font-family:'Rajdhani',sans-serif; font-size:1.1rem; font-weight:600; color:#eef0f4;">Log Trade</div>
# #         <div style="color:#8892a4; font-size:0.82rem; margin-top:0.3rem;">Record with full context</div>
# #     </div>
# #     """, unsafe_allow_html=True)

# # with col3:
# #     st.markdown("""
# #     <div style="background:#161a21; border:1px solid #1f2433; border-radius:14px; padding:1.4rem; border-top: 2px solid #00c896;">
# #         <div style="font-size:1.6rem; margin-bottom:0.5rem;">🔬</div>
# #         <div style="font-family:'Rajdhani',sans-serif; font-size:1.1rem; font-weight:600; color:#eef0f4;">Analytics</div>
# #         <div style="color:#8892a4; font-size:0.82rem; margin-top:0.3rem;">Setups, sessions, habits</div>
# #     </div>
# #     """, unsafe_allow_html=True)

# # with col4:
# #     st.markdown("""
# #     <div style="background:#161a21; border:1px solid #1f2433; border-radius:14px; padding:1.4rem; border-top: 2px solid #00c896;">
# #         <div style="font-size:1.6rem; margin-bottom:0.5rem;">🎲</div>
# #         <div style="font-family:'Rajdhani',sans-serif; font-size:1.1rem; font-weight:600; color:#eef0f4;">Monte Carlo</div>
# #         <div style="color:#8892a4; font-size:0.82rem; margin-top:0.3rem;">Stress-test your edge</div>
# #     </div>
# #     """, unsafe_allow_html=True)
    
#     # app.py

# import streamlit as st
# from config.settings import APP_NAME, APP_ICON
# from utils.theme import apply_theme

# st.set_page_config(
#     page_title=APP_NAME,
#     page_icon=APP_ICON,
#     layout="wide",
#     initial_sidebar_state="expanded",
# )
# apply_theme()

# # ── Hero ──────────────────────────────────────────────────────────────────────
# st.markdown("""
# <div style="padding: 2rem 0 1rem 0;">
#     <div style="font-size:0.75rem; letter-spacing:0.2em; color:#c9a84c; text-transform:uppercase; margin-bottom:0.5rem;">
#         Elite Trading Intelligence Platform
#     </div>
#     <h1 style="margin:0;">TradeOS</h1>
#     <p style="color:#8892a4; font-size:1.05rem; margin-top:0.5rem; max-width:520px;">
#         Track your edge. Understand your habits. Trade like a professional.
#     </p>
# </div>
# """, unsafe_allow_html=True)

# st.divider()

# # ── Interactive Navigation Cards ──────────────────────────────────────────────
# col1, col2, col3, col4, col5 = st.columns(5)

# with col1:
#     st.markdown("""
#     <div style="background:#161a21; border:1px solid #1f2433; border-radius:14px; padding:1.4rem; border-top: 2px solid #c9a84c; margin-bottom:0.5rem;">
#         <div style="font-size:1.6rem; margin-bottom:0.5rem;">📊</div>
#         <div style="font-family:'Rajdhani',sans-serif; font-size:1.1rem; font-weight:600; color:#eef0f4;">Dashboard</div>
#         <div style="color:#8892a4; font-size:0.82rem; margin-top:0.3rem;">Key metrics at a glance</div>
#     </div>
#     """, unsafe_allow_html=True)
#     st.page_link("pages/1_Dashboard.py", label="Open Dashboard →")

# with col2:
#     st.markdown("""
#     <div style="background:#161a21; border:1px solid #1f2433; border-radius:14px; padding:1.4rem; border-top: 2px solid #c9a84c; margin-bottom:0.5rem;">
#         <div style="font-size:1.6rem; margin-bottom:0.5rem;">📝</div>
#         <div style="font-family:'Rajdhani',sans-serif; font-size:1.1rem; font-weight:600; color:#eef0f4;">Log Trade</div>
#         <div style="color:#8892a4; font-size:0.82rem; margin-top:0.3rem;">Record with full context</div>
#     </div>
#     """, unsafe_allow_html=True)
#     st.page_link("pages/2_Log_Trade.py", label="Log a Trade →")

# with col3:
#     st.markdown("""
#     <div style="background:#161a21; border:1px solid #1f2433; border-radius:14px; padding:1.4rem; border-top: 2px solid #00c896; margin-bottom:0.5rem;">
#         <div style="font-size:1.6rem; margin-bottom:0.5rem;">🔬</div>
#         <div style="font-family:'Rajdhani',sans-serif; font-size:1.1rem; font-weight:600; color:#eef0f4;">Analytics</div>
#         <div style="color:#8892a4; font-size:0.82rem; margin-top:0.3rem;">Setups, sessions, habits</div>
#     </div>
#     """, unsafe_allow_html=True)
#     st.page_link("pages/3_Analytics.py", label="View Analytics →")

# with col4:
#     st.markdown("""
#     <div style="background:#161a21; border:1px solid #1f2433; border-radius:14px; padding:1.4rem; border-top: 2px solid #00c896; margin-bottom:0.5rem;">
#         <div style="font-size:1.6rem; margin-bottom:0.5rem;">🎲</div>
#         <div style="font-family:'Rajdhani',sans-serif; font-size:1.1rem; font-weight:600; color:#eef0f4;">Monte Carlo</div>
#         <div style="color:#8892a4; font-size:0.82rem; margin-top:0.3rem;">Stress-test your edge</div>
#     </div>
#     """, unsafe_allow_html=True)
#     st.page_link("pages/4_Monte_Carlo.py", label="Run Simulation →")

# with col5:
#     st.markdown("""
#     <div style="background:#161a21; border:1px solid #1f2433; border-radius:14px; padding:1.4rem; border-top: 2px solid #c9a84c; margin-bottom:0.5rem;">
#         <div style="font-size:1.6rem; margin-bottom:0.5rem;">📥</div>
#         <div style="font-family:'Rajdhani',sans-serif; font-size:1.1rem; font-weight:600; color:#eef0f4;">MT5 Import</div>
#         <div style="color:#8892a4; font-size:0.82rem; margin-top:0.3rem;">Import your MT5 history</div>
#     </div>
#     """, unsafe_allow_html=True)
#     st.page_link("pages/5_MT5_Import.py", label="Import Trades →")

# app.py

import streamlit as st
from config.settings import APP_NAME, APP_ICON
from utils.theme import apply_theme

st.set_page_config(
    page_title=APP_NAME,
    page_icon=APP_ICON,
    layout="wide",
    initial_sidebar_state="expanded",
)
apply_theme()

# ── Hero ──────────────────────────────────────────────────────────────────────
st.markdown("""
<div style="padding: 2rem 0 1rem 0;">
    <div style="font-size:0.75rem; letter-spacing:0.2em; color:#c9a84c; text-transform:uppercase; margin-bottom:0.5rem;">
        Elite Trading Intelligence Platform
    </div>
    <h1 style="margin:0;">TradeOS</h1>
    <p style="color:#8892a4; font-size:1.05rem; margin-top:0.5rem; max-width:520px;">
        Track your edge. Understand your habits. Trade like a professional.
    </p>
</div>
""", unsafe_allow_html=True)

st.divider()

# ── Interactive Navigation Cards ──────────────────────────────────────────────
col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    st.markdown("""
    <div style="background:#161a21; border:1px solid #1f2433; border-radius:14px; padding:1.4rem; border-top: 2px solid #c9a84c; margin-bottom:0.5rem;">
        <div style="font-size:1.6rem; margin-bottom:0.5rem;">📊</div>
        <div style="font-family:'Rajdhani',sans-serif; font-size:1.1rem; font-weight:600; color:#eef0f4;">Dashboard</div>
        <div style="color:#8892a4; font-size:0.82rem; margin-top:0.3rem;">Key metrics at a glance</div>
    </div>
    """, unsafe_allow_html=True)
    st.page_link("pages/Dashboard.py", label="Open Dashboard →")

with col2:
    st.markdown("""
    <div style="background:#161a21; border:1px solid #1f2433; border-radius:14px; padding:1.4rem; border-top: 2px solid #c9a84c; margin-bottom:0.5rem;">
        <div style="font-size:1.6rem; margin-bottom:0.5rem;">📝</div>
        <div style="font-family:'Rajdhani',sans-serif; font-size:1.1rem; font-weight:600; color:#eef0f4;">Log Trade</div>
        <div style="color:#8892a4; font-size:0.82rem; margin-top:0.3rem;">Record with full context</div>
    </div>
    """, unsafe_allow_html=True)
    st.page_link("pages/Log_Trade.py", label="Log a Trade →")

with col3:
    st.markdown("""
    <div style="background:#161a21; border:1px solid #1f2433; border-radius:14px; padding:1.4rem; border-top: 2px solid #00c896; margin-bottom:0.5rem;">
        <div style="font-size:1.6rem; margin-bottom:0.5rem;">🔬</div>
        <div style="font-family:'Rajdhani',sans-serif; font-size:1.1rem; font-weight:600; color:#eef0f4;">Analytics</div>
        <div style="color:#8892a4; font-size:0.82rem; margin-top:0.3rem;">Setups, sessions, habits</div>
    </div>
    """, unsafe_allow_html=True)
    st.page_link("pages/Analytics.py", label="View Analytics →")

with col4:
    st.markdown("""
    <div style="background:#161a21; border:1px solid #1f2433; border-radius:14px; padding:1.4rem; border-top: 2px solid #00c896; margin-bottom:0.5rem;">
        <div style="font-size:1.6rem; margin-bottom:0.5rem;">🎲</div>
        <div style="font-family:'Rajdhani',sans-serif; font-size:1.1rem; font-weight:600; color:#eef0f4;">Monte Carlo</div>
        <div style="color:#8892a4; font-size:0.82rem; margin-top:0.3rem;">Stress-test your edge</div>
    </div>
    """, unsafe_allow_html=True)
    st.page_link("pages/Monte_Carlo.py", label="Run Simulation →")

with col5:
    st.markdown("""
    <div style="background:#161a21; border:1px solid #1f2433; border-radius:14px; padding:1.4rem; border-top: 2px solid #c9a84c; margin-bottom:0.5rem;">
        <div style="font-size:1.6rem; margin-bottom:0.5rem;">📥</div>
        <div style="font-family:'Rajdhani',sans-serif; font-size:1.1rem; font-weight:600; color:#eef0f4;">MT5 Import</div>
        <div style="color:#8892a4; font-size:0.82rem; margin-top:0.3rem;">Import your MT5 history</div>
    </div>
    """, unsafe_allow_html=True)
    st.page_link("pages/5_MT5_Import.py", label="Import Trades →")