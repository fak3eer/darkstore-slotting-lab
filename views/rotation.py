import numpy as np
import plotly.graph_objects as go

from ui.common import cards, fig_layout, more, page, show
from ui.data import BUCKETS, bundle, csv, hour_category

top = bundle()["top100"]
ov = np.array([[len(set(top[i]) & set(top[j])) / 100 for j in range(11)] for i in range(11)])
f6 = csv("e6_forecast_quality").set_index("model")

page("Demand", "Does what people buy change during the day?",
     f"<b>Yes, a lot.</b> Only <b>{ov[1, 6] * 100:.0f} of the 100</b> best-sellers at 7–9 am are still best-sellers at 5–7 pm: "
     "breakfast items in the morning, snacks in the evening, noodles and ice cream late at night.")

cards([
    {"label": "Best-sellers shared, morning vs evening", "value": f"{ov[1, 6] * 100:.0f}", "unit": "of 100", "tone": "warn", "pill": "big rotation"},
    {"label": "Forecast: next window's top-100", "value": f"{f6.loc['gbdt', 'top100_hit'] * 100:.0f}", "unit": "% correct",
     "note": f"Simple average gets {f6.loc['seasonal_naive', 'top100_hit'] * 100:.0f} % — almost the same"},
])

hc = hour_category()
hours = [h for h in list(range(5, 24)) + [0, 1] if h in hc.index]
hc = hc.loc[hours]
cats = hc.sum().sort_values(ascending=False).index[:7]
fig = go.Figure()
for c in cats:
    fig.add_trace(go.Scatter(x=[f"{h:02d}:00" for h in hours], y=hc[c] / hc.sum(axis=1) * 100, name=c.replace("_", " "),
                             stackgroup="one", mode="lines", line=dict(width=0.5)))
show(fig_layout(fig, "Share of items picked, by category and hour (top 7 categories)", None, "% of items", 400))
more("Report §5 (result 1) and slide 6.")
