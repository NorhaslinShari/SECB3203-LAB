"""Weeks 9-10 - cleaning, validating, merging and summarising expression tables (pandas 3)."""
import pandas as pd

VALID_CONDITIONS = frozenset({"treated", "control"})


def _gene_columns(df: pd.DataFrame) -> list[str]:
    return [c for c in df.columns if str(c).startswith("gene_")]


def load_expression(path) -> pd.DataFrame:
    """Read an expression CSV. The file on disk is never modified."""
    return pd.read_csv(path)



def validate_table(df: pd.DataFrame) -> list[str]:
    """Return human-readable problems; an empty list means the table is clean."""
    issues: list[str] = []
    for col in ("sample", "condition"):
        if col not in df.columns:
            issues.append(f"missing column: {col}")
    if issues:
        return issues
    ids = df["sample"].astype("string").str.strip().str.upper()
    dupes = sorted(ids[ids.duplicated()].unique())
    if dupes:
        issues.append(f"duplicate sample ids: {', '.join(dupes)}")
    for gene in _gene_columns(df):
        numeric = pd.to_numeric(df[gene], errors="coerce")
        negative = int((numeric < 0).sum())
        if negative:
            issues.append(f"{gene}: {negative} negative values")

        missing = int(numeric.isna().sum())
        if missing:
            issues.append(f"{gene}: {missing} missing values")
    raw = df["condition"].astype("string")
    norm = raw.str.strip().str.lower()
    untidy = int((raw != norm).sum())
    if untidy:
        issues.append(f"condition: {untidy} labels need normalising")
    unknown = sorted(set(norm.dropna()) - VALID_CONDITIONS)
    if unknown:
        issues.append(f"condition: unknown labels {unknown}")
    return issues


def clean_expression(df: pd.DataFrame) -> tuple[pd.DataFrame, dict[str, int]]:
    """Return (cleaned copy, log). The input is never modified.

    Order matters: normalise ids and labels, convert numbers, resolve
    duplicates (keep the most complete row, first on a tie), drop impossible
    rows (negative expression, unknown condition), then fill remaining gaps
    with the column median.
    """
    out = df.copy()
    log = {"rows_in": len(out)}
    out["sample"] = (
        out["sample"].astype("string").str.strip().str.upper()
    )
    out["condition"] = (
        out["condition"].astype("string").str.strip().str.lower()
    )
    genes = _gene_columns(out)
    for gene in genes:
        out[gene] = pd.to_numeric(out[gene], errors="coerce")

    out["_missing"] = out[genes].isna().sum(axis=1)
    out["_order"] = range(len(out))
    before = len(out)
    out = (
        out.sort_values(["sample", "_missing", "_order"])
        .drop_duplicates("sample", keep="first")
    )
    log["duplicates_removed"] = before - len(out)
 
    bad = (out[genes] < 0).any(axis=1) | ~out["condition"].isin(
        VALID_CONDITIONS
    )
    log["invalid_removed"] = int(bad.sum())
    out = out.loc[~bad]
 
    log["missing_filled"] = int(out[genes].isna().sum().sum())
    out[genes] = out[genes].fillna(out[genes].median())
 
    out = (
        out.sort_values("_order")
        .drop(columns=["_missing", "_order"])
        .reset_index(drop=True)
    )
    log["rows_out"] = len(out)
    return out, {
        k: log[k]
        for k in ("rows_in", "rows_out", "duplicates_removed",
                  "invalid_removed", "missing_filled")
    }


def merge_metadata(expr: pd.DataFrame, meta: pd.DataFrame) -> pd.DataFrame:
    """Attach metadata to expression rows (one row per sample on both sides).

    Raises:
        ValueError: if an expression sample has no metadata row.
    """
    missing = set(expr["sample"]) - set(meta["sample"])
    if missing:
        raise ValueError(f"Missing metadata for samples: {sorted(missing)}")
    return expr.merge(
        meta, on="sample", how="left", validate="one_to_one"
    )


def group_summary(df: pd.DataFrame, by: str, cols: list[str]) -> pd.DataFrame:
    """Mean, standard deviation and count of each column per group."""

    agg = df.groupby(by)[cols].agg(["mean", "std", "count"])
    agg.columns = [f"{col}_{stat}" for col, stat in agg.columns]
    return agg.reset_index()


def to_long(df: pd.DataFrame, id_cols: list[str], value_name: str = "expression") -> pd.DataFrame:
    """Wide gene columns to a long table with columns gene and value_name."""
    return df.melt(
        id_vars=id_cols,
        value_vars=_gene_columns(df),
        var_name="gene",
        value_name=value_name,
    )