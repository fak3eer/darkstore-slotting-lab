import plotly.graph_objects as go
import streamlit as st

from ui.common import cards, fig_layout, more, page, show
from ui.data import csv

e7 = csv("e7_staffing"); e4 = csv("e4_volatility"); e5 = csv("e5_rain")

page("Stress tests", "Does re-slotting help when the store is busy, demand is wilder, or it rains?",
     f"<b>No — it hurts most when the store is busiest</b> ({-e7.improvement_pct.iloc[0]:.0f} % slower with 3 pickers), "
     "because every minute spent moving stock is a minute not spent picking.")

pick = st.segmented_control("Test", ["Crew size", "Wilder demand", "Rain days"], default="Crew size", label_visibility="collapsed") or "Crew size"
if pick == "Crew size":
    fig = go.Figure()
    fig.add_trace(go.Bar(x=e7.pickers.astype(str), y=e7.static_mean_fulfil, name="Fixed layout", marker_color="#0B6E4F"))
    fig.add_trace(go.Bar(x=e7.pickers.astype(str), y=e7.dynamic_mean_fulfil, name="Re-slot during the day", marker_color="#B23A48"))
    fig.add_hline(y=180, line_dash="dash", line_color="#9B1C2C", annotation_text="3-minute target")
    show(fig_layout(fig, "Average time per order by crew size", "pickers on shift", "seconds", 380))
elif pick == "Wilder demand":
    fig = go.Figure()
    x = [f"{v}×" for v in e4.volatility]
    fig.add_trace(go.Bar(x=x, y=e4.static_mean_fulfil, name="Fixed layout", marker_color="#0B6E4F"))
    fig.add_trace(go.Bar(x=x, y=e4.dynamic_mean_fulfil, name="Re-slot during the day", marker_color="#B23A48"))
    show(fig_layout(fig, "Sharper daily peaks do not rescue re-slotting (penalty stays ≈ 14 %)", "how sharp the daily demand peaks are", "seconds", 380))
else:
    d = e5[e5.policy.isin(["static_local_search", "dynamic_forecast"])]
    fig = go.Figure()
    for pol, name, col in [("static_local_search", "Fixed layout", "#0B6E4F"), ("dynamic_forecast", "Re-slot during the day", "#B23A48")]:
        q = d[d.policy == pol].sort_values("raining")
        fig.add_trace(go.Bar(x=["Dry days", "Rain days"], y=q.mean_fulfil, name=name, marker_color=col))
    fig.add_hline(y=180, line_dash="dash", line_color="#9B1C2C", annotation_text="3-minute target")
    show(fig_layout(fig, "Rain adds ~35 % more orders; the fixed layout copes better", None, "seconds", 380))
more("Report §5 (result 5) and slide 10.")
