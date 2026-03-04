# # # utils/theme.py

# # import streamlit as st


# # def apply_theme() -> None:
# #     """
# #     Inject the TradeOS CSS theme into the current Streamlit page.
# #     Call this at the top of every page, right after set_page_config().
# #     """
# #     try:
# #         with open("assets/style.css", "r") as f:
# #             css = f.read()
# #         st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)
# #     except FileNotFoundError:
# #         pass  # Silently skip if running without assets folder
    
#     # utils/theme.py

# import streamlit as st


# def apply_theme() -> None:
#     """
#     Inject the TradeOS CSS theme into the current Streamlit page.
#     Call this at the top of every page, right after set_page_config().
#     """
#     try:
#         with open("assets/style.css", "r", encoding="utf-8") as f:
#             css = f.read()
#         st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)
#     except FileNotFoundError:
#         pass  # Silently skip if running without assets folder

# utils/theme.py

import streamlit as st


def apply_theme() -> None:
    """
    Renders a light/dark toggle in the sidebar and injects the
    corresponding CSS theme. Call right after set_page_config().
    """
    # ── Sidebar toggle ────────────────────────────────────────────────────────
    with st.sidebar:
        st.markdown("---")
        is_light = st.toggle("☀️ Light Mode", value=False, key="theme_toggle")
        st.markdown("---")

    # ── Load correct CSS ──────────────────────────────────────────────────────
    css_file = "assets/style_light.css" if is_light else "assets/style.css"

    try:
        with open(css_file, "r", encoding="utf-8") as f:
            css = f.read()
        st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)
    except FileNotFoundError:
        pass