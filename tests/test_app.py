"""Smoke tests: every page renders without exceptions, and the live simulator reproduces experiment E1."""
from pathlib import Path

import numpy as np
import pandas as pd
import pytest
from streamlit.testing.v1 import AppTest

ROOT = Path(__file__).resolve().parent.parent
VIEWS = sorted((ROOT / "views").glob("*.py"))


@pytest.mark.parametrize("view", VIEWS, ids=[v.stem for v in VIEWS])
def test_view_renders(view):
    at = AppTest.from_file(str(view), default_timeout=120).run()
    assert not at.exception, at.exception


def test_simulator_reproduces_e1():
    from ui import data as D
    e1 = pd.read_csv(ROOT / "results" / "e1_policy_summary.csv").set_index("policy")
    for p in ["static_local_search", "static_abc", "dynamic_forecast"]:
        m = np.mean([D.simulate(d, p, 4)["mean"] for d in D.test_days()])
        assert abs(m / e1.loc[p, "mean_fulfil"] - 1) < 0.001


def test_app_entry():
    at = AppTest.from_file(str(ROOT / "streamlit_app.py"), default_timeout=120).run()
    assert not at.exception
