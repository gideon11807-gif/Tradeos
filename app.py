# # main.py

# import streamlit as st

# st.set_page_config(
#     page_title="TradeOS",
#     page_icon="📈",
#     layout="wide",
# )

# st.title("📈 TradeOS")
# st.subheader("Trading Performance Operating System")
# st.caption("Elite Trading Intelligence Platform")

# st.divider()

# col1, col2, col3 = st.columns(3)
# col1.info("📝 Use **Log Trade** to record new trades.")
# col2.info("📊 Use **Analytics** to review performance.")
# col3.info("🎲 Use **Monte Carlo** to stress-test your edge.")

# app.py

import streamlit as st
from config.settings import APP_NAME, APP_ICON

st.set_page_config(
    page_title=APP_NAME,
    page_icon=APP_ICON,
    layout="wide",
    initial_sidebar_state="expanded",
)

st.title(f"{APP_ICON} {APP_NAME}")
st.subheader("Trading Performance Operating System")
st.caption("Track your edge. Understand your habits. Trade like a professional.")

st.divider()

col1, col2, col3, col4 = st.columns(4)
col1.info("📝 **Log Trade**\nRecord a new trade with full context.")
col2.info("📊 **Dashboard**\nKey metrics at a glance.")
col3.info("🔬 **Analytics**\nDeep dive — setups, sessions, habits.")
col4.info("🎲 **Monte Carlo**\nStress-test your edge.")