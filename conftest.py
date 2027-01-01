"""Shared test fixtures. This file sits at the repository root so that
`import src...` works in every test."""
import pandas as pd
import pytest


@pytest.fixture
def toy_df():
    """A tiny DataFrame for unit tests. Replace it with a few rows that look
    like YOUR dataset (same column names), including one bad row if useful."""
    return pd.DataFrame(
        {
            "age": [25, 40, 31, 58],
            "income": [3000.0, 5200.0, None, 4100.0],
            "label": [0, 1, 0, 1],
        }
    )
