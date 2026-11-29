import plotly.graph_objects as go
import streamlit as st

from ui.common import cards, fig_layout, more, page, show
from ui.data import BUCKETS, POLICY_NAMES, day_info, simulate, test_days

page("Live simulation", "What happens on one real-looking day?",
     "Pick a test day and a crew size. The simulator replays every order through the store with "
     "<b>the optimised fixed layout</b> and with <b>re-slotting during the day</b>, and times each one.")

days = test_days()
labels = {d: f"Day {d - days[0] + 1}" + (" · rain" if day_info(d)["rain"] else "") + (" · weekend" if day_info(d)["weekend"] else "")
          for d in days}
c1, c2 = st.columns(2)
day = c1.selectbox("Test day", days, index=7, format_func=lambda d: labels[d])
pickers = c2.slider("Pickers on shift", 3, 6, 4)

with st.spinner("Simulating every order…"):
    a = simulate(day, "static_local_search", pickers)
    b = simulate(day, "dynamic_forecast", pickers)
diff = (b["mean"] / a["mean"] - 1) * 100
cards([
    {"label": "Fixed layout", "value": f"{a['mean']:.0f}", "unit": "s per order", "pill": f"{a['breach'] * 100:.1f} % late",
     "tone": "good" if a["breach"] < 0.05 else "warn", "note": f"{a['orders']} orders"},
    {"label": "Re-slot during the day", "value": f"{b['mean']:.0f}", "unit": "s per order", "pill": f"{b['breach'] * 100:.1f} % late",
     "tone": "good" if b["breach"] < 0.05 else ("warn" if b["breach"] < 0.1 else "bad"), "note": f"{b['move_s'] / 60:.0f} min spent moving stock"},
    {"label": "Re-slotting is", "value": f"{abs(diff):.0f} %", "unit": "slower" if diff > 0 else "faster",
     "tone": "bad" if diff > 0 else "good", "pill": "worse" if diff > 0 else "better"},
])

fig = go.Figure()
fig.add_trace(go.Scatter(x=BUCKETS, y=a["by_bucket"], name="Fixed layout", mode="lines+markers", line=dict(color="#0B6E4F", width=3)))
fig.add_trace(go.Scatter(x=BUCKETS, y=b["by_bucket"], name="Re-slot during the day", mode="lines+markers", line=dict(color="#B23A48", width=3)))
fig.add_hline(y=180, line_dash="dash", line_color="#9B1C2C", annotation_text="3-minute target")
show(fig_layout(fig, "Average time to fill an order, by 2-hour window", "window start", "seconds", 380))
with st.expander("Compare all six policies on this day"):
    rows = []
    for p in POLICY_NAMES:
        if p == "dynamic_perfect_info":
            continue
        r = simulate(day, p, pickers)
        rows.append({"Policy": POLICY_NAMES[p], "Mean (s)": f"{r['mean']:.0f}", "95th pct (s)": f"{r['p95']:.0f}",
                     "Late orders": f"{r['breach'] * 100:.1f} %", "Walk (m)": f"{r['walk']:.0f}"})
    st.dataframe(rows, hide_index=True, width="stretch")
more("Report Secs. III–IV and slides 7–8.")
