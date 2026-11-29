import plotly.graph_objects as go

from ui.common import cards, fig_layout, more, page, show
from ui.data import POLICY_NAMES, csv

s = csv("e1_policy_summary").set_index("policy")
best, dyn = s.loc["static_local_search"], s.loc["dynamic_forecast"]

page("Overview", "Should a dark store rearrange its shelves during the day?",
     f"<b>No.</b> A well-optimised fixed layout fills orders faster than moving stock around during the day, "
     f"because the moves use up the same pickers who fill orders. Re-slotting made orders "
     f"<b>{dyn.vs_best_static_pct:.0f} % slower</b>.")

cards([
    {"label": "Best fixed layout", "value": f"{best.mean_fulfil:.0f}", "unit": "s per order",
     "pill": f"{best.sla_breach_rate * 100:.1f} % late", "tone": "good", "note": "Optimised once, offline"},
    {"label": "Re-slot during the day", "value": f"{dyn.mean_fulfil:.0f}", "unit": "s per order",
     "pill": f"{dyn.sla_breach_rate * 100:.1f} % late", "tone": "bad", "note": f"≈ {s.loc['dynamic_forecast'].reslot_seconds / 3600:.1f} h of moving per day"},
    {"label": "Even with a perfect forecast", "value": f"{s.loc['dynamic_perfect_info'].mean_fulfil:.0f}", "unit": "s per order",
     "pill": "no better", "tone": "warn", "note": "So the forecast is not the problem"},
])

order = ["random", "static_abc_affinity", "dynamic_perfect_info", "dynamic_forecast", "static_abc", "static_local_search"]
cols = {"static_local_search": "#0B6E4F", "dynamic_forecast": "#B23A48", "dynamic_perfect_info": "#B23A48"}
fig = go.Figure(go.Bar(y=[POLICY_NAMES[p] for p in order], x=[s.loc[p, "mean_fulfil"] for p in order], orientation="h",
                       marker_color=[cols.get(p, "#9AA7A1") for p in order],
                       text=[f"{s.loc[p, 'mean_fulfil']:.0f} s" for p in order], textposition="outside"))
fig.add_vline(x=180, line_dash="dash", line_color="#9B1C2C", annotation_text="3-minute target", annotation_position="top")
fig.update_xaxes(range=[0, 230])
show(fig_layout(fig, "Average time to fill an order (21 test days, 4 pickers)", "seconds", None, 360, legend_top=False))
more("Report §5 (result 3) and slides 7–8.")
