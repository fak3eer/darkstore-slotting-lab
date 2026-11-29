# Dark-store slotting lab

**Does intraday re-slotting pay?** A simulation of a 1,200-SKU quick-commerce dark store that tests whether
rearranging shelves during the day (as demand rotates from breakfast to snacks to late-night) beats a fixed,
well-optimised layout once the labour of moving stock is counted.

Final year project, RV College of Engineering, Bengaluru — Centre of Excellence for Logistics and Supply Chain Management.
Raghav Mahawar (1RV23ME086) · Naman Manoj Jain (1RV23EC083).

**Live app:** https://darkstore-slotting-lab.streamlit.app

## Answer

No. On 21 held-out simulated days with 4 pickers, the optimised fixed layout fills an order in 108 s on average
(3.2 % late), while re-slotting during the day takes 121 s (8.1 % late), and a perfect forecast does not help.

## App pages

| Page | Question |
| --- | --- |
| Overview | Should a dark store rearrange its shelves during the day? |
| Where should items go? | Which layout minimises walking? (store heat map) |
| Demand through the day | Does what people buy change during the day? |
| Simulate a day | Live replay of any test day, 3–6 pickers |
| Cost of moving stock | What if moves were priced cheaper? |
| Busy, wild or rainy days | Crew size, demand volatility, rain |

## Layout

```
core/         simulation: layout, demand, forecast, slotting, simulator, experiments (E0–E7)
results/      experiment outputs (CSV) used by the app
data/         small bundle for the live simulator (layouts, test-day orders, re-slot schedules)
ui/, views/   Streamlit app
tests/        pytest smoke tests (pages render; live simulator reproduces experiment E1)
```

## Run

```
pip install -r requirements.txt
streamlit run streamlit_app.py
python core/experiments.py     # full experiments, 15–25 min, rewrites results/
python precompute.py           # rebuilds data/bundle.npz (~1 min)
pytest -q
```

Everything is seeded and reproducible. Demand is synthetic (no public dark-store dataset exists) but the
pipeline accepts the public Instacart dataset via `core/demand.load_instacart`.
