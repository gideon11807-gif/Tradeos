# # # pages/5_MT5_Import.py

# # import streamlit as st
# # import pandas as pd
# # from utils.mt5_parser import parse_mt5_html, parse_mt5_csv, find_duplicates
# # from utils.data_manager import load_trades, save_trade
# # from config.settings import TRADE_COLUMNS

# # st.set_page_config(page_title="MT5 Import", page_icon="📥", layout="wide")
# # st.title("📥 MT5 Trade Import")
# # st.caption("Import your MT5 trade history. Supports HTML reports and CSV/Excel exports.")

# # # ── How to export from MT5 ────────────────────────────────────────────────────
# # with st.expander("📖 How to export from MT5", expanded=False):
# #     st.markdown("""
# #     **HTML Report (recommended):**
# #     1. Open MT5 → **View → Terminal** (Ctrl+T)
# #     2. Click the **Account History** tab
# #     3. Right-click anywhere in the table → **Save as Report**
# #     4. Save as `.htm` or `.html`

# #     **CSV Export:**
# #     1. Same Account History tab
# #     2. Right-click → **Save as Report** → choose `.csv`
# #     3. Or use **File → Export** for Excel format
# #     """)

# # st.divider()

# # # ── File Upload ───────────────────────────────────────────────────────────────
# # uploaded_file = st.file_uploader(
# #     "Upload MT5 export file",
# #     type=["html", "htm", "csv", "xlsx", "xls"],
# #     help="HTML report or CSV/Excel export from MT5 Account History",
# # )

# # if uploaded_file is None:
# #     st.info("Upload an MT5 file above to get started.")
# #     st.stop()

# # # ── Parse ─────────────────────────────────────────────────────────────────────
# # file_bytes = uploaded_file.read()
# # filename = uploaded_file.name.lower()

# # with st.spinner("Parsing MT5 file..."):
# #     if filename.endswith(".html") or filename.endswith(".htm"):
# #         imported_df = parse_mt5_html(file_bytes)
# #         source = "HTML"
# #     else:
# #         imported_df = parse_mt5_csv(file_bytes, filename)
# #         source = "CSV/Excel"

# # if imported_df.empty:
# #     st.error(
# #         "Could not extract any trades from this file. "
# #         "Make sure it's a valid MT5 Account History export."
# #     )
# #     st.stop()

# # st.success(f"✅ Found **{len(imported_df)}** trades in {source} file.")

# # # ── Preview Imported Trades ───────────────────────────────────────────────────
# # st.subheader("Preview — Imported Trades")
# # st.dataframe(imported_df, use_container_width=True, hide_index=True)

# # st.divider()

# # # ── Duplicate Check ───────────────────────────────────────────────────────────
# # existing_df = load_trades()
# # duplicates = find_duplicates(imported_df, existing_df)

# # if not duplicates.empty:
# #     st.warning(f"⚠️ **{len(duplicates)} duplicate trade(s)** detected — these already exist in your journal.")

# #     with st.expander("View duplicate trades"):
# #         st.dataframe(duplicates, use_container_width=True, hide_index=True)

# #     dup_action = st.radio(
# #         "What would you like to do with duplicates?",
# #         options=["Skip duplicates", "Import anyway (keep both)"],
# #         index=0,
# #         horizontal=True,
# #     )
# # else:
# #     dup_action = "Skip duplicates"
# #     st.info("✅ No duplicates detected.")

# # st.divider()

# # # ── Session / Setup Assignment ────────────────────────────────────────────────
# # st.subheader("Assign Session & Setup")
# # st.caption("These will be applied to all imported trades. You can edit individual trades later.")

# # from config.settings import SESSIONS, SETUPS

# # col1, col2 = st.columns(2)
# # with col1:
# #     default_session = st.selectbox("Default Session", SESSIONS, index=SESSIONS.index("Other"))
# # with col2:
# #     default_setup = st.selectbox("Default Setup", SETUPS, index=SETUPS.index("Other"))

# # st.divider()

# # # ── Import Button ─────────────────────────────────────────────────────────────
# # total_to_import = len(imported_df)
# # skipped = 0

# # if not duplicates.empty and dup_action == "Skip duplicates":
# #     # Build a mask of non-duplicate rows
# #     dup_keys = duplicates[["date", "symbol", "trade_type", "entry"]].astype(str).apply(
# #         lambda r: "|".join(r), axis=1
# #     )
# #     all_keys = imported_df[["date", "symbol", "trade_type", "entry"]].astype(str).apply(
# #         lambda r: "|".join(r), axis=1
# #     )
# #     import_mask = ~all_keys.isin(dup_keys)
# #     trades_to_import = imported_df[import_mask]
# #     skipped = len(duplicates)
# # else:
# #     trades_to_import = imported_df

# # st.metric("Trades to Import", len(trades_to_import),
# #           delta=f"-{skipped} duplicates skipped" if skipped else None)

# # if st.button("💾 Confirm Import", use_container_width=True, type="primary"):
# #     if trades_to_import.empty:
# #         st.warning("Nothing to import after applying duplicate rules.")
# #     else:
# #         progress = st.progress(0, text="Importing trades...")
# #         total = len(trades_to_import)

# #         for i, (_, row) in enumerate(trades_to_import.iterrows()):
# #             trade = row.to_dict()
# #             trade["session"] = default_session
# #             trade["setup"] = default_setup
# #             save_trade(trade)
# #             progress.progress((i + 1) / total, text=f"Importing trade {i + 1} of {total}...")

# #         progress.empty()
# #         st.success(f"✅ Successfully imported **{total}** trades into your journal!")
# #         st.balloons()

# #         if skipped:
# #             st.info(f"ℹ️ {skipped} duplicate trade(s) were skipped.")

# # utils/mt5_parser.py

# import pandas as pd
# import numpy as np
# from io import StringIO, BytesIO
# from utils.calculations import calculate_profit_r


# # ── Column name aliases from MT5 exports ─────────────────────────────────────
# HTML_COLUMN_MAP = {
#     "Time":         "date",
#     "Symbol":       "symbol",
#     "Type":         "trade_type",
#     "Price":        "entry",
#     "S / L":        "stop_loss",
#     "S/L":          "stop_loss",
#     "T / P":        "take_profit",
#     "T/P":          "take_profit",
#     "Close Price":  "exit_price",
#     "Profit":       "raw_profit",
# }

# CSV_COLUMN_MAP = {
#     "Time":             "date",
#     "Open Time":        "date",
#     "Symbol":           "symbol",
#     "Type":             "trade_type",
#     "Open Price":       "entry",
#     "Price":            "entry",
#     "S/L":              "stop_loss",
#     "T/P":              "take_profit",
#     "Close Price":      "exit_price",
#     "Close Time":       "close_date",
#     "Profit":           "raw_profit",
#     "Comment":          "notes",
# }

# TRADE_TYPE_MAP = {
#     "buy":        "Buy",
#     "sell":       "Sell",
#     "buy limit":  "Buy",
#     "sell limit": "Sell",
#     "buy stop":   "Buy",
#     "sell stop":  "Sell",
# }


# def _normalise_type(raw: str) -> str:
#     return TRADE_TYPE_MAP.get(str(raw).strip().lower(), "Buy")


# def _safe_float(val) -> float:
#     try:
#         return float(str(val).replace(",", "").strip())
#     except (ValueError, TypeError):
#         return 0.0


# def _build_trade_row(row: pd.Series) -> dict:
#     """Convert a normalised MT5 row into a TradeOS trade dict."""
#     trade_type  = _normalise_type(row.get("trade_type", "buy"))
#     entry       = _safe_float(row.get("entry", 0))
#     stop_loss   = _safe_float(row.get("stop_loss", 0))
#     take_profit = _safe_float(row.get("take_profit", 0))
#     exit_price  = _safe_float(row.get("exit_price", entry))

#     actual_r = calculate_profit_r(entry, stop_loss, exit_price, trade_type)

#     if trade_type == "Buy" and entry != stop_loss:
#         planned_r = round((take_profit - entry) / (entry - stop_loss), 2)
#     elif trade_type == "Sell" and stop_loss != entry:
#         planned_r = round((entry - take_profit) / (stop_loss - entry), 2)
#     else:
#         planned_r = 0.0

#     return {
#         "date":          str(row.get("date", "")),
#         "symbol":        str(row.get("symbol", "")).upper().strip(),
#         "session":       "Other",
#         "setup":         "Other",
#         "trade_type":    trade_type,
#         "entry":         entry,
#         "stop_loss":     stop_loss,
#         "take_profit":   take_profit,
#         "exit_price":    exit_price,
#         "planned_r":     planned_r,
#         "actual_r":      actual_r,
#         "emotion_score": 3,
#         "notes":         str(row.get("notes", "MT5 import")).strip(),
#     }


# # ── HTML Parser ───────────────────────────────────────────────────────────────

# def parse_mt5_html(file_bytes: bytes) -> pd.DataFrame:
#     """
#     Parse an MT5 HTML account history report.
#     Returns a DataFrame of trades in TradeOS schema, or empty DataFrame on failure.
#     """
#     try:
#         html_str = file_bytes.decode("utf-8", errors="replace")
#         tables = pd.read_html(StringIO(html_str))
#     except Exception:
#         return pd.DataFrame()

#     trade_table = None
#     for tbl in tables:
#         cols = [str(c).strip() for c in tbl.columns]
#         if any(c in cols for c in ["Symbol", "Type", "Price", "Profit"]):
#             trade_table = tbl
#             break

#     if trade_table is None:
#         return pd.DataFrame()

#     # Flatten multi-level columns if present
#     trade_table.columns = [
#         " ".join(str(c) for c in col).strip() if isinstance(col, tuple) else str(col).strip()
#         for col in trade_table.columns
#     ]

#     trade_table = trade_table.rename(columns={
#         k: v for k, v in HTML_COLUMN_MAP.items() if k in trade_table.columns
#     })

#     if "symbol" in trade_table.columns:
#         trade_table = trade_table[trade_table["symbol"].notna()]
#         trade_table = trade_table[trade_table["symbol"].astype(str).str.strip() != ""]

#     if "trade_type" in trade_table.columns:
#         trade_table = trade_table[
#             trade_table["trade_type"].astype(str).str.lower().isin(TRADE_TYPE_MAP.keys())
#         ]

#     if trade_table.empty:
#         return pd.DataFrame()

#     trades = [_build_trade_row(row) for _, row in trade_table.iterrows()]
#     return pd.DataFrame(trades)


# # ── CSV / Excel Parser ────────────────────────────────────────────────────────

# def parse_mt5_csv(file_bytes: bytes, filename: str) -> pd.DataFrame:
#     """
#     Parse an MT5 CSV or Excel trade history export.
#     Returns a DataFrame of trades in TradeOS schema, or empty DataFrame on failure.
#     """
#     try:
#         if filename.endswith(".xlsx") or filename.endswith(".xls"):
#             df = pd.read_excel(BytesIO(file_bytes))
#         else:
#             df = None
#             for sep in ["\t", ",", ";"]:
#                 try:
#                     candidate = pd.read_csv(BytesIO(file_bytes), sep=sep)
#                     if len(candidate.columns) > 3:
#                         df = candidate
#                         break
#                 except Exception:
#                     continue
#             if df is None:
#                 return pd.DataFrame()
#     except Exception:
#         return pd.DataFrame()

#     df.columns = [str(c).strip() for c in df.columns]

#     df = df.rename(columns={
#         k: v for k, v in CSV_COLUMN_MAP.items() if k in df.columns
#     })

#     if "trade_type" in df.columns:
#         df = df[
#             df["trade_type"].astype(str).str.lower().isin(TRADE_TYPE_MAP.keys())
#         ]

#     if "symbol" in df.columns:
#         df = df[df["symbol"].notna()]
#         df = df[df["symbol"].astype(str).str.strip() != ""]

#     if df.empty:
#         return pd.DataFrame()

#     trades = [_build_trade_row(row) for _, row in df.iterrows()]
#     return pd.DataFrame(trades)


# # ── Duplicate Detection ───────────────────────────────────────────────────────

# def find_duplicates(imported: pd.DataFrame, existing: pd.DataFrame) -> pd.DataFrame:
#     """
#     Return rows in `imported` that already exist in `existing`.
#     Matches on date + symbol + trade_type + entry.
#     """
#     if existing.empty:
#         return pd.DataFrame()

#     key_cols = ["date", "symbol", "trade_type", "entry"]

#     existing_keys = existing[
#         [c for c in key_cols if c in existing.columns]
#     ].astype(str).apply(lambda r: "|".join(r), axis=1)

#     imported_keys = imported[
#         [c for c in key_cols if c in imported.columns]
#     ].astype(str).apply(lambda r: "|".join(r), axis=1)

#     mask = imported_keys.isin(existing_keys)
#     return imported[mask]

# utils/mt5_parser.py

import pandas as pd
from io import StringIO, BytesIO
from utils.calculations import calculate_profit_r
from utils.session_detector import detect_session


# ── Column name aliases from MT5 exports ─────────────────────────────────────
HTML_COLUMN_MAP = {
    "Time":         "date",
    "Symbol":       "symbol",
    "Type":         "trade_type",
    "Price":        "entry",
    "S / L":        "stop_loss",
    "S/L":          "stop_loss",
    "T / P":        "take_profit",
    "T/P":          "take_profit",
    "Close Price":  "exit_price",
    "Profit":       "raw_profit",
}

CSV_COLUMN_MAP = {
    "Time":         "date",
    "Open Time":    "date",
    "Symbol":       "symbol",
    "Type":         "trade_type",
    "Open Price":   "entry",
    "Price":        "entry",
    "S/L":          "stop_loss",
    "T/P":          "take_profit",
    "Close Price":  "exit_price",
    "Close Time":   "close_date",
    "Profit":       "raw_profit",
    "Comment":      "notes",
}

TRADE_TYPE_MAP = {
    "buy":        "Buy",
    "sell":       "Sell",
    "buy limit":  "Buy",
    "sell limit": "Sell",
    "buy stop":   "Buy",
    "sell stop":  "Sell",
}


def _normalise_type(raw: str) -> str:
    return TRADE_TYPE_MAP.get(str(raw).strip().lower(), "Buy")


def _safe_float(val) -> float:
    try:
        return float(str(val).replace(",", "").strip())
    except (ValueError, TypeError):
        return 0.0


def _build_trade_row(row: pd.Series) -> dict:
    """Convert a normalised MT5 row into a TradeOS trade dict."""
    trade_type  = _normalise_type(row.get("trade_type", "buy"))
    entry       = _safe_float(row.get("entry", 0))
    stop_loss   = _safe_float(row.get("stop_loss", 0))
    take_profit = _safe_float(row.get("take_profit", 0))
    exit_price  = _safe_float(row.get("exit_price", entry))
    date_val    = str(row.get("date", ""))

    actual_r = calculate_profit_r(entry, stop_loss, exit_price, trade_type)

    if trade_type == "Buy" and entry != stop_loss:
        planned_r = round((take_profit - entry) / (entry - stop_loss), 2)
    elif trade_type == "Sell" and stop_loss != entry:
        planned_r = round((entry - take_profit) / (stop_loss - entry), 2)
    else:
        planned_r = 0.0

    # Auto-detect session from timestamp
    session = detect_session(date_val)

    return {
        "date":          date_val,
        "symbol":        str(row.get("symbol", "")).upper().strip(),
        "session":       session,
        "setup":         "Other",
        "trade_type":    trade_type,
        "entry":         entry,
        "stop_loss":     stop_loss,
        "take_profit":   take_profit,
        "exit_price":    exit_price,
        "planned_r":     planned_r,
        "actual_r":      actual_r,
        "emotion_score": 3,
        "notes":         str(row.get("notes", "MT5 import")).strip(),
    }


# ── HTML Parser ───────────────────────────────────────────────────────────────

def parse_mt5_html(file_bytes: bytes) -> pd.DataFrame:
    """Parse an MT5 HTML account history report."""
    try:
        html_str = file_bytes.decode("utf-8", errors="replace")
        tables = pd.read_html(StringIO(html_str))
    except Exception:
        return pd.DataFrame()

    trade_table = None
    for tbl in tables:
        cols = [str(c).strip() for c in tbl.columns]
        if any(c in cols for c in ["Symbol", "Type", "Price", "Profit"]):
            trade_table = tbl
            break

    if trade_table is None:
        return pd.DataFrame()

    trade_table.columns = [
        " ".join(str(c) for c in col).strip() if isinstance(col, tuple) else str(col).strip()
        for col in trade_table.columns
    ]

    trade_table = trade_table.rename(columns={
        k: v for k, v in HTML_COLUMN_MAP.items() if k in trade_table.columns
    })

    if "symbol" in trade_table.columns:
        trade_table = trade_table[trade_table["symbol"].notna()]
        trade_table = trade_table[trade_table["symbol"].astype(str).str.strip() != ""]

    if "trade_type" in trade_table.columns:
        trade_table = trade_table[
            trade_table["trade_type"].astype(str).str.lower().isin(TRADE_TYPE_MAP.keys())
        ]

    if trade_table.empty:
        return pd.DataFrame()

    trades = [_build_trade_row(row) for _, row in trade_table.iterrows()]
    return pd.DataFrame(trades)


# ── CSV / Excel Parser ────────────────────────────────────────────────────────

def parse_mt5_csv(file_bytes: bytes, filename: str) -> pd.DataFrame:
    """Parse an MT5 CSV or Excel trade history export."""
    try:
        if filename.endswith(".xlsx") or filename.endswith(".xls"):
            df = pd.read_excel(BytesIO(file_bytes))
        else:
            df = None
            for sep in ["\t", ",", ";"]:
                try:
                    candidate = pd.read_csv(BytesIO(file_bytes), sep=sep)
                    if len(candidate.columns) > 3:
                        df = candidate
                        break
                except Exception:
                    continue
            if df is None:
                return pd.DataFrame()
    except Exception:
        return pd.DataFrame()

    df.columns = [str(c).strip() for c in df.columns]

    df = df.rename(columns={
        k: v for k, v in CSV_COLUMN_MAP.items() if k in df.columns
    })

    if "trade_type" in df.columns:
        df = df[
            df["trade_type"].astype(str).str.lower().isin(TRADE_TYPE_MAP.keys())
        ]

    if "symbol" in df.columns:
        df = df[df["symbol"].notna()]
        df = df[df["symbol"].astype(str).str.strip() != ""]

    if df.empty:
        return pd.DataFrame()

    trades = [_build_trade_row(row) for _, row in df.iterrows()]
    return pd.DataFrame(trades)


# ── Duplicate Detection ───────────────────────────────────────────────────────

def find_duplicates(imported: pd.DataFrame, existing: pd.DataFrame) -> pd.DataFrame:
    """Return rows in imported that already exist in existing."""
    if existing.empty:
        return pd.DataFrame()

    key_cols = ["date", "symbol", "trade_type", "entry"]

    existing_keys = existing[
        [c for c in key_cols if c in existing.columns]
    ].astype(str).apply(lambda r: "|".join(r), axis=1)

    imported_keys = imported[
        [c for c in key_cols if c in imported.columns]
    ].astype(str).apply(lambda r: "|".join(r), axis=1)

    return imported[imported_keys.isin(existing_keys)]