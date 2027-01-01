"""Check the data against a schema before it is used (Pandera).

Suggested functions:
    build_schema() -> DataFrameSchema   columns, types, ranges, allowed values
    validate_data(df) -> DataFrame      returns df if valid, raises a clear error if not
"""
import pandera.pandas as pa  # noqa: F401  (used once you write the schema)


def build_schema():
    """TODO: return a pa.DataFrameSchema for your cleaned data."""
    raise NotImplementedError


def validate_data(df):
    """TODO: validate `df` with the schema (use lazy=True to report all problems)."""
    raise NotImplementedError
