"""Does intraday re-slotting pay? A dark-store slotting lab.

Final year project — RV College of Engineering, Bengaluru.
Raghav Mahawar (1RV23ME086) · Naman Manoj Jain (1RV23EC083).
Entry point: multipage navigation. Simulation code lives in core/, pages in views/.
"""
import streamlit as st

from ui.common import LOGO, setup_page

st.set_page_config(page_title="Dark-store slotting lab", page_icon=str(LOGO), layout="wide",
                   initial_sidebar_state="auto")
st.logo(str(LOGO), size="large", link="https://rvce.edu.in")
setup_page()

P = st.Page
pages = {
    "": [P("views/home.py", title="Overview", icon=":material/home:", default=True)],
    "The store": [
        P("views/store.py", title="Where should items go?", icon=":material/grid_view:"),
        P("views/rotation.py", title="Demand through the day", icon=":material/schedule:"),
    ],
    "The test": [
        P("views/simulate.py", title="Simulate a day", icon=":material/play_circle:"),
        P("views/pricing.py", title="Cost of moving stock", icon=":material/swap_horiz:"),
        P("views/stress.py", title="Busy, wild or rainy days", icon=":material/thunderstorm:"),
    ],
}
nav = st.navigation(pages, position="sidebar", expanded=True)
with st.sidebar:
    st.caption("Final year project · RVCE  \nRaghav Mahawar · Naman Manoj Jain  \n"
               "Simulated 1,200-SKU dark store; 84 days, 21 held out for testing.")
nav.run()
