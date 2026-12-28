import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import pandas as pd

from src.plots import (
    plot_gc_histogram,
    plot_group_scatter,
    plot_qc_counts,
)


def test_gc_histogram():
    """Check histogram bins, labels and returned Axes."""
    fig, ax = plt.subplots()

    values = [30, 40, 45, 50, 60]
    result = plot_gc_histogram(values, ax=ax)

    assert result is ax
    assert len(ax.patches) == 10
    assert sum(bar.get_height() for bar in ax.patches) == len(values)
    assert "GC" in ax.get_xlabel()
    assert "%" in ax.get_xlabel()
    assert ax.get_ylabel()
    assert ax.get_title()

    plt.close(fig)


def test_group_scatter():
    """Check scatter groups, labels and plotted points."""
    df = pd.DataFrame({
        "gene_A": [2, 4, 6, 8],
        "gene_B": [3, 5, 7, 9],
        "condition": ["Control", "Treated", "Control", "Treated"],
    })

    fig, ax = plt.subplots()
    result = plot_group_scatter(
        df, "gene_A", "gene_B", "condition", ax=ax
    )

    assert result is ax
    assert len(ax.collections) == 2
    assert ax.get_xlabel() == "gene_A"
    assert ax.get_ylabel() == "gene_B"
    assert ax.get_title()

    legend_labels = [
        text.get_text() for text in ax.get_legend().get_texts()
    ]
    assert set(legend_labels) == {"Control", "Treated"}

    plt.close(fig)


def test_qc_counts():
    """Check bar heights and zero-based y-axis."""
    counts = {
        "Pass": 950,
        "Flagged": 960,
        "Other": 955,
    }

    fig, ax = plt.subplots()
    result = plot_qc_counts(counts, ax=ax)

    assert result is ax
    assert len(ax.patches) == len(counts)

    heights = [bar.get_height() for bar in ax.patches]
    assert heights == list(counts.values())

    assert ax.get_ylim()[0] == 0
    assert ax.get_yscale() == "linear"
    assert ax.get_ylabel()
    assert ax.get_title()

    plt.close(fig)