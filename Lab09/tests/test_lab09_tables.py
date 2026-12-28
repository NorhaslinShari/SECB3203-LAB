import pandas as pd

from src.tables import clean_expression


def test_clean_expression_does_not_modify_input():
    df = pd.DataFrame({
        "sample": ["s01", "S02"],
        "condition": [" Treated ", "control"],
        "gene_A": [10, None],
        "gene_B": [20, 30],
    })

    original = df.copy(deep=True)

    cleaned, log = clean_expression(df)

    pd.testing.assert_frame_equal(df, original)

    assert cleaned["sample"].tolist() == ["S01", "S02"]
    assert log["rows_in"] == 2


def test_clean_expression_removes_duplicates():
    df = pd.DataFrame({
        "sample": ["s01", "S01", "S02"],
        "condition": ["treated", "treated", "control"],
        "gene_A": [None, 10, 20],
        "gene_B": [30, 40, 50],
    })

    cleaned, log = clean_expression(df)

    assert len(cleaned) == 2
    assert cleaned["sample"].tolist() == ["S01", "S02"]
    assert cleaned["gene_A"].tolist() == [10, 20]
    assert log["duplicates_removed"] == 1


def test_clean_expression_removes_invalid_and_fills_missing():
    df = pd.DataFrame({
        "sample": ["S01", "S02", "S03", "S04"],
        "condition": ["treated", "control", "placebo", "treated"],
        "gene_A": [10, None, 30, -5],
        "gene_B": [20, 40, 50, 60],
    })

    cleaned, log = clean_expression(df)

    assert cleaned["sample"].tolist() == ["S01", "S02"]
    assert cleaned["gene_A"].tolist() == [10, 10]
    assert log["invalid_removed"] == 2
    assert log["missing_filled"] == 1
    assert log["rows_out"] == 2