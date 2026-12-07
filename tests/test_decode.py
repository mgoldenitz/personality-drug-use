"""Tests for the decoding rules in scripts/01_decode.py."""
import importlib.util
from pathlib import Path

import pandas as pd
import pytest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "01_decode.py"
spec = importlib.util.spec_from_file_location("decode", SCRIPT)
decode = importlib.util.module_from_spec(spec)
spec.loader.exec_module(decode)


def test_decode_column_rounds_codes_before_matching():
    # The UCI file stores codes with 5 decimals, so extra digits must still match.
    values = pd.Series([-0.951970001, 2.59171], name="Age")
    assert decode.decode_column(values, decode.AGE).tolist() == ["18-24", "65+"]


def test_decode_column_fails_on_an_unknown_code():
    with pytest.raises(AssertionError):
        decode.decode_column(pd.Series([9.0], name="Age"), decode.AGE)


def test_use_level_reads_the_number_after_cl():
    codes = pd.Series(["CL0", "CL3", "CL6"])
    assert decode.use_level(codes).tolist() == [0, 3, 6]


def test_holds_degree_counts_only_degree_levels():
    education = pd.Series(["University degree", "Master's degree", "Doctorate",
                           "Some college, no degree", "Left school at 16"])
    assert decode.holds_degree(education).tolist() == [True, True, True, False, False]
