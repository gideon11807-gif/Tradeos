# # pages/5_MT5_Import.py

# import streamlit as st
# import pandas as pd
# from utils.mt5_parser import parse_mt5_html, parse_mt5_csv, find_duplicates
# from utils.data_manager import load_trades, save_trade
# from config.settings import TRADE_COLUMNS

# st.set_page_config(page_title="MT5 Import", page_icon="📥", layout="wide")
# st.title("📥 MT5 Trade Import")
# st.caption("Import your MT5 trade history. Supports HTML reports and CSV/Excel exports.")

# # ── How to export from MT5 ────────────────────────────────────────────────────
# with st.expander("📖 How to export from MT5", expanded=False):
#     st.markdown("""
#     **HTML Report (recommended):**
#     1. Open MT5 → **View → Terminal** (Ctrl+T)
#     2. Click the **Account History** tab
#     3. Right-click anywhere in the table → **Save as Report**
#     4. Save as `.htm` or `.html`

#     **CSV Export:**
#     1. Same Account History tab
#     2. Right-click → **Save as Report** → choose `.csv`
#     3. Or use **File → Export** for Excel format
#     """)

# st.divider()

# # ── File Upload ───────────────────────────────────────────────────────────────
# uploaded_file = st.file_uploader(
#     "Upload MT5 export file",
#     type=["html", "htm", "csv", "xlsx", "xls"],
#     help="HTML report or CSV/Excel export from MT5 Account History",
# )

# if uploaded_file is None:
#     st.info("Upload an MT5 file above to get started.")
#     st.stop()

# # ── Parse ─────────────────────────────────────────────────────────────────────
# file_bytes = uploaded_file.read()
# filename = uploaded_file.name.lower()

# with st.spinner("Parsing MT5 file..."):
#     if filename.endswith(".html") or filename.endswith(".htm"):
#         imported_df = parse_mt5_html(file_bytes)
#         source = "HTML"
#     else:
#         imported_df = parse_mt5_csv(file_bytes, filename)
#         source = "CSV/Excel"

# if imported_df.empty:
#     st.error(
#         "Could not extract any trades from this file. "
#         "Make sure it's a valid MT5 Account History export."
#     )
#     st.stop()

# st.success(f"✅ Found **{len(imported_df)}** trades in {source} file.")

# # ── Preview Imported Trades ───────────────────────────────────────────────────
# st.subheader("Preview — Imported Trades")
# st.dataframe(imported_df, use_container_width=True, hide_index=True)

# st.divider()

# # ── Duplicate Check ───────────────────────────────────────────────────────────
# existing_df = load_trades()
# duplicates = find_duplicates(imported_df, existing_df)

# if not duplicates.empty:
#     st.warning(f"⚠️ **{len(duplicates)} duplicate trade(s)** detected — these already exist in your journal.")

#     with st.expander("View duplicate trades"):
#         st.dataframe(duplicates, use_container_width=True, hide_index=True)

#     dup_action = st.radio(
#         "What would you like to do with duplicates?",
#         options=["Skip duplicates", "Import anyway (keep both)"],
#         index=0,
#         horizontal=True,
#     )
# else:
#     dup_action = "Skip duplicates"
#     st.info("✅ No duplicates detected.")

# st.divider()

# # ── Session / Setup Assignment ────────────────────────────────────────────────
# st.subheader("Assign Session & Setup")
# st.caption("These will be applied to all imported trades. You can edit individual trades later.")

# from config.settings import SESSIONS, SETUPS

# col1, col2 = st.columns(2)
# with col1:
#     default_session = st.selectbox("Default Session", SESSIONS, index=SESSIONS.index("Other"))
# with col2:
#     default_setup = st.selectbox("Default Setup", SETUPS, index=SETUPS.index("Other"))

# st.divider()

# # ── Import Button ─────────────────────────────────────────────────────────────
# total_to_import = len(imported_df)
# skipped = 0

# if not duplicates.empty and dup_action == "Skip duplicates":
#     # Build a mask of non-duplicate rows
#     dup_keys = duplicates[["date", "symbol", "trade_type", "entry"]].astype(str).apply(
#         lambda r: "|".join(r), axis=1
#     )
#     all_keys = imported_df[["date", "symbol", "trade_type", "entry"]].astype(str).apply(
#         lambda r: "|".join(r), axis=1
#     )
#     import_mask = ~all_keys.isin(dup_keys)
#     trades_to_import = imported_df[import_mask]
#     skipped = len(duplicates)
# else:
#     trades_to_import = imported_df

# st.metric("Trades to Import", len(trades_to_import),
#           delta=f"-{skipped} duplicates skipped" if skipped else None)

# if st.button("💾 Confirm Import", use_container_width=True, type="primary"):
#     if trades_to_import.empty:
#         st.warning("Nothing to import after applying duplicate rules.")
#     else:
#         progress = st.progress(0, text="Importing trades...")
#         total = len(trades_to_import)

#         for i, (_, row) in enumerate(trades_to_import.iterrows()):
#             trade = row.to_dict()
#             trade["session"] = default_session
#             trade["setup"] = default_setup
#             save_trade(trade)
#             progress.progress((i + 1) / total, text=f"Importing trade {i + 1} of {total}...")

#         progress.empty()
#         st.success(f"✅ Successfully imported **{total}** trades into your journal!")
#         st.balloons()

#         if skipped:
#             st.info(f"ℹ️ {skipped} duplicate trade(s) were skipped.")

# pages/5_MT5_Import.py

import streamlit as st
import pandas as pd
from utils.mt5_parser import parse_mt5_html, parse_mt5_csv, find_duplicates
from utils.data_manager import load_trades, save_trade
from utils.theme import apply_theme
from config.settings import TRADE_COLUMNS

st.set_page_config(page_title="MT5 Import", page_icon="📥", layout="wide")
apply_theme()
st.title("📥 MT5 Trade Import")
st.caption("Import your MT5 trade history. Supports HTML reports and CSV/Excel exports.")

# ── How to export from MT5 ────────────────────────────────────────────────────
with st.expander("📖 How to export from MT5", expanded=False):
    st.markdown("""
    **HTML Report (recommended):**
    1. Open MT5 → **View → Terminal** (Ctrl+T)
    2. Click the **Account History** tab
    3. Right-click anywhere in the table → **Save as Report**
    4. Save as `.htm` or `.html`

    **CSV Export:**
    1. Same Account History tab
    2. Right-click → **Save as Report** → choose `.csv`
    3. Or use **File → Export** for Excel format
    """)

st.divider()

# ── File Upload ───────────────────────────────────────────────────────────────
uploaded_file = st.file_uploader(
    "Upload MT5 export file",
    type=["html", "htm", "csv", "xlsx", "xls"],
    help="HTML report or CSV/Excel export from MT5 Account History",
)

if uploaded_file is None:
    st.info("Upload an MT5 file above to get started.")
    st.stop()

# ── Parse ─────────────────────────────────────────────────────────────────────
file_bytes = uploaded_file.read()
filename = uploaded_file.name.lower()

with st.spinner("Parsing MT5 file..."):
    if filename.endswith(".html") or filename.endswith(".htm"):
        imported_df = parse_mt5_html(file_bytes)
        source = "HTML"
    else:
        imported_df = parse_mt5_csv(file_bytes, filename)
        source = "CSV/Excel"

if imported_df.empty:
    st.error(
        "Could not extract any trades from this file. "
        "Make sure it's a valid MT5 Account History export."
    )
    st.stop()

st.success(f"✅ Found **{len(imported_df)}** trades in {source} file.")

# ── Preview Imported Trades ───────────────────────────────────────────────────
st.subheader("Preview — Imported Trades")
st.dataframe(imported_df, use_container_width=True, hide_index=True)

st.divider()

# ── Duplicate Check ───────────────────────────────────────────────────────────
existing_df = load_trades()
duplicates = find_duplicates(imported_df, existing_df)

if not duplicates.empty:
    st.warning(f"⚠️ **{len(duplicates)} duplicate trade(s)** detected — these already exist in your journal.")

    with st.expander("View duplicate trades"):
        st.dataframe(duplicates, use_container_width=True, hide_index=True)

    dup_action = st.radio(
        "What would you like to do with duplicates?",
        options=["Skip duplicates", "Import anyway (keep both)"],
        index=0,
        horizontal=True,
    )
else:
    dup_action = "Skip duplicates"
    st.info("✅ No duplicates detected.")

st.divider()

# ── Session / Setup Assignment ────────────────────────────────────────────────
st.subheader("Assign Session & Setup")
st.caption("These will be applied to all imported trades. You can edit individual trades later.")

from config.settings import SESSIONS, SETUPS

col1, col2 = st.columns(2)
with col1:
    default_session = st.selectbox("Default Session", SESSIONS, index=SESSIONS.index("Other"))
with col2:
    default_setup = st.selectbox("Default Setup", SETUPS, index=SETUPS.index("Other"))

st.divider()

# ── Import Button ─────────────────────────────────────────────────────────────
total_to_import = len(imported_df)
skipped = 0

if not duplicates.empty and dup_action == "Skip duplicates":
    # Build a mask of non-duplicate rows
    dup_keys = duplicates[["date", "symbol", "trade_type", "entry"]].astype(str).apply(
        lambda r: "|".join(r), axis=1
    )
    all_keys = imported_df[["date", "symbol", "trade_type", "entry"]].astype(str).apply(
        lambda r: "|".join(r), axis=1
    )
    import_mask = ~all_keys.isin(dup_keys)
    trades_to_import = imported_df[import_mask]
    skipped = len(duplicates)
else:
    trades_to_import = imported_df

st.metric("Trades to Import", len(trades_to_import),
          delta=f"-{skipped} duplicates skipped" if skipped else None)

if st.button("💾 Confirm Import", use_container_width=True, type="primary"):
    if trades_to_import.empty:
        st.warning("Nothing to import after applying duplicate rules.")
    else:
        progress = st.progress(0, text="Importing trades...")
        total = len(trades_to_import)

        for i, (_, row) in enumerate(trades_to_import.iterrows()):
            trade = row.to_dict()
            trade["session"] = default_session
            trade["setup"] = default_setup
            save_trade(trade)
            progress.progress((i + 1) / total, text=f"Importing trade {i + 1} of {total}...")

        progress.empty()
        st.success(f"✅ Successfully imported **{total}** trades into your journal!")
        st.balloons()

        if skipped:
            st.info(f"ℹ️ {skipped} duplicate trade(s) were skipped.")