"""Tests for the grouping and effect-size rules in scripts/02_analysis.py."""
import importlib.util
import math
from pathlib import Path

import pandas as pd
import pytest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "02_analysis.py"
spec = importlib.util.spec_from_file_location("analysis", SCRIPT)
analysis = importlib.util.module_from_spec(spec)
spec.loader.exec_module(analysis)


def test_collapse_age_puts_45_and_over_in_one_band():
    ages = pd.Series(["18-24", "35-44", "45-54", "55-64", "65+"])
    out = analysis.collapse_age(ages)
    assert list(out) == ["18-24", "35-44", "45+", "45+", "45+"]
    assert list(out.categories) == ["18-24", "25-34", "35-44", "45+"]


def test_cohens_d_uses_the_pooled_standard_deviation():
    # Means 2 and 3. Variances 2 and 20/3. Pooled variance is 5.5.
    a = pd.Series([1.0, 3.0])
    b = pd.Series([0.0, 2.0, 4.0, 6.0])
    assert analysis.cohens_d(a, b) == pytest.approx((2.0 - 3.0) / math.sqrt(5.5))


def test_cohens_d_is_zero_for_identical_groups():
    a = pd.Series([1.0, 2.0, 5.0])
    assert analysis.cohens_d(a, a.copy()) == pytest.approx(0.0)
