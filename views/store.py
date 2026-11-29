import numpy as np
import plotly.graph_objects as go
import streamlit as st

from ui.common import cards, fig_layout, more, page, show
from ui.data import LAYOUT_KEYS, bundle, csv, store

e0 = csv("e0_static_layouts").set_index("layout")
r, a, af, ls = (e0.loc[k, "train_tour_m"] for k in ("random", "abc", "abc_affinity", "abc_local_search"))

page("The store", "Where should each item go?",
     f"<b>Fast sellers go nearest the packing desk.</b> That alone cuts walking by {(1 - a / r) * 100:.0f} %. "
     f"Fine-tuning on real order baskets saves another {(1 - ls / a) * 100:.0f} %, but "
     f"grouping items that are bought together <b>adds {(af / a - 1) * 100:.0f} %</b> in a store this small.")

cards([
    {"label": "Random shelves", "value": f"{r:.0f}", "unit": "m walked / order", "tone": "bad", "pill": "baseline"},
    {"label": "Fast movers near the desk", "value": f"{a:.0f}", "unit": "m", "tone": "warn", "pill": f"−{(1 - a / r) * 100:.0f} %"},
    {"label": "Optimised layout", "value": f"{ls:.0f}", "unit": "m", "tone": "good", "pill": f"another −{(1 - ls / a) * 100:.0f} %"},
])

choice = st.segmented_control("Layout", list(LAYOUT_KEYS), default="Optimised fixed layout", label_visibility="collapsed")
choice = choice or "Optimised fixed layout"
b, s = bundle(), store()
slot = b[LAYOUT_KEYS[choice]]
vel = b["velocity"] / 63.0                      # units per day over the 63 training days
nA, nS = s.cfg.n_aisles, s.cfg.n_slots
grid = np.zeros((nS, nA))
np.add.at(grid, (s.bin_slot[slot], s.bin_aisle[slot]), vel)
fig = go.Figure(go.Heatmap(z=grid, x=[f"Aisle {i + 1}" for i in range(nA)], y=[f"{(j + 0.5) * 0.42:.1f}" for j in range(nS)],
                           colorscale=[[0, "#F3F6F5"], [0.15, "#BFE3D3"], [0.5, "#2A9D8F"], [1, "#0B3D2E"]],
                           zmin=0, zmax=float(np.quantile(grid, 0.99)), colorbar=dict(title="units/day")))
fig.update_yaxes(title_text="metres into the aisle (packing desk is at the bottom-left)", autorange=True)
show(fig_layout(fig, f"Units picked per day from each shelf bay — {choice}", None, None, 470, legend_top=False))
st.caption("Each cell is one bay (4 shelf levels). Dark = busy. Aisles are 12.6 m deep but only 1.9 m apart, "
           "so pulling a basket into one aisle costs more depth than it saves sideways — why grouping backfires.")
more("Report §4–5 (result 2) and slides 4–5.")
