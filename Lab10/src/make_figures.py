"""Generate report figures for Week 11."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import pandas as pd

from plots import (
    plot_gc_histogram,
    plot_group_scatter,
    plot_qc_counts,
    save_figure,
)


def main():
    """Read data and save three report figures."""

    root = Path(__file__).resolve().parent.parent
    data_dir = root / "data"
    results_dir = root / "results"

    # Read the CSV files
    qc_df = pd.read_csv(data_dir / "qc_records.csv")
    expression_df = pd.read_csv(data_dir / "expression_ml.csv")

    # Figure 1: GC histogram
    fig, ax = plt.subplots()

    plot_gc_histogram(qc_df["gc_percent"], ax=ax)

    save_figure(fig, results_dir / "gc_hist.png", dpi=150)
    plt.close(fig)

    # Figure 2: Group scatter plot
    fig, ax = plt.subplots()

    plot_group_scatter(
        expression_df,
        x="gene_A",
        y="gene_B",
        group="condition",
        ax=ax,
    )

    save_figure(fig, results_dir / "group_scatter.png", dpi=150)
    plt.close(fig)

    # Figure 3: QC counts
    passed = (
        (qc_df["length"] >= 500)
        & (qc_df["n_count"] <= 10)
    )

    counts = {
        "Pass": int(passed.sum()),
        "Flagged": int((~passed).sum()),
    }

    fig, ax = plt.subplots()

    plot_qc_counts(counts, ax=ax)

    save_figure(fig, results_dir / "qc_counts.png", dpi=150)
    plt.close(fig)


if __name__ == "__main__":
    main()