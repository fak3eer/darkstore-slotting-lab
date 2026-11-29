import plotly.graph_objects as go
from plotly.subplots import make_subplots

from ui.common import cards, fig_layout, more, page, show
from ui.data import csv

e3 = csv("e3_move_pricing")
e2 = csv("e2_reslot_cadence")
full = e3[e3.threshold == 1.0].iloc[0]; free = e3[e3.threshold == 0.0].iloc[0]

page("Moving stock", "What if moving stock were cheaper?",
     f"<b>It gets worse, not better.</b> At its true labour cost the optimiser makes only ~{full.moves_per_day:.0f} moves a day and changes nothing. "
     f"Treat moves as free and it makes {free.moves_per_day:.0f} a day, and orders get <b>{free.vs_static_pct:.0f} % slower</b>.")

cards([
    {"label": "Moves at full labour cost", "value": f"{full.moves_per_day:.0f}", "unit": "per day", "pill": f"+{full.vs_static_pct:.1f} % (no change)", "tone": "neutral"},
    {"label": "Moves if treated as free", "value": f"{free.moves_per_day:.0f}", "unit": "per day", "pill": f"+{free.vs_static_pct:.0f} % slower", "tone": "bad"},
    {"label": "Each move costs", "value": "30–60", "unit": "s", "note": "walk between bins + handle twice"},
])

lab = {1.0: "full price", 0.5: "half", 0.25: "quarter", 0.1: "tenth", 0.0: "free"}
fig = make_subplots(specs=[[{"secondary_y": True}]])
x = [lab[t] for t in e3.threshold]
fig.add_trace(go.Bar(x=x, y=e3.moves_per_day, name="moves per day", marker_color="#C9D6D0"), secondary_y=False)
fig.add_trace(go.Scatter(x=x, y=e3.vs_static_pct, name="slower than fixed layout (%)", mode="lines+markers",
                         line=dict(color="#B23A48", width=3)), secondary_y=True)
fig.update_yaxes(title_text="moves per day", secondary_y=False)
fig.update_yaxes(title_text="% slower", secondary_y=True, rangemode="tozero")
show(fig_layout(fig, "How a move is priced vs what happens", "price the optimiser puts on a move", None, 380))
st_c = e2.sort_values("reslots_per_day")
import streamlit as st
st.caption("Re-slotting less often hurts less: once a day " + f"+{st_c.iloc[0].vs_static_pct:.1f} %, every window +{st_c.iloc[-1].vs_static_pct:.1f} %. Never is best.")
more("Report §5 (result 4) and slide 9.")
