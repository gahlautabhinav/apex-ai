import pandas as pd
import pytest

from apexlab.backtest.costs import ZERO_COSTS
from apexlab.backtest.engine import run_backtest


def test_apexlab_linked():
    idx = pd.date_range("2024-01-01", periods=3, freq="B")
    p = pd.DataFrame({"A": [100.0, 110.0, 121.0]}, index=idx)
    w = pd.DataFrame({"A": [1.0, 1.0, 1.0]}, index=idx)
    assert run_backtest(p, w, ZERO_COSTS, exec_lag=0).equity().iloc[-1] == pytest.approx(1.21)
