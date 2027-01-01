"""Three example tests that pass. Copy the pattern for your own tests, then
delete or rename this file. Run: python -m pytest --cov=src"""
import pytest
import pandera.pandas as pa

from src.config import load_config


# 1. A unit test: call a function with a small input, check the output.
#    tmp_path is a temporary folder that pytest creates and cleans up for you.
def test_load_config_reads_values(tmp_path):
    config_file = tmp_path / "config.toml"
    config_file.write_text("[split]\ntest_size = 0.3\n")
    assert load_config(str(config_file))["split"]["test_size"] == 0.3


# 2. A test that a bad input fails with a clear error.
def test_load_config_missing_file_raises():
    with pytest.raises(FileNotFoundError, match="Config file not found"):
        load_config("does_not_exist.toml")


# 3. A test of a Pandera schema, using the fixture from conftest.py.
def test_schema_rejects_negative_age(toy_df):
    schema = pa.DataFrameSchema({"age": pa.Column(int, pa.Check.ge(0))})
    assert len(schema.validate(toy_df)) == 4           # good data passes
    bad = toy_df.copy()
    bad.loc[0, "age"] = -5
    with pytest.raises(pa.errors.SchemaError):
        schema.validate(bad)                            # bad data fails
