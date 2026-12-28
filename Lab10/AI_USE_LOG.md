# AI USE LOG

<!-- SECB3203 prompt log. Policy: PROPOSED - for approval by the SECB3203 course team before circulation to students. Fill in, then run: python tools/check_ai_log.py AI_USE_LOG.md --assessment <key> -->

- Course: SECB3203
- Assessment: Lab 10
- Student name: NORHASLIN BINTI SHARI
- Matric no: A24CS0149
- Group ID: n/a
- AI level: 1
- Tools cited: Microsoft Copilot (GPT-5 Chat Model). Accessed 28 December 2026 from https://copilot.microsoft.com/  

## Declaration (tick exactly one)

- [ ] NIL RETURN: I did not use any generative AI tool for this assessment.
- [/] I used AI. Every interaction that influenced my work is logged below. The log is true and complete.

## Entry 1

- Date: 28 December 2026 (4:52 PM)
- Tool: Microsoft Copilot (GPT-5 Chat Model). Accessed 28 December 2026 from https://copilot.microsoft.com/  
- Purpose: explain, code and hint
- Prompt: explain to me about make_figures..how to do the code, function too
- Output: Part A: Create src/make_figures.py

Your program must:

Set the Matplotlib backend to Agg.
Read data/qc_records.csv.
Read data/expression_ml.csv.
Generate three figures.
Save them at 150 DPI.
Close all figures.

The required outputs are:

Figure	Data
results/gc_hist.png	GC percentages of all records
results/group_scatter.png	gene_A vs gene_B, grouped by condition
results/qc_counts.png	Number of records that passed or were flagged

For quality control, a record passes when both conditions are true:

length >= 500
n_count <= 10

Otherwise, the record is flagged.

Example of the counting logic:

passed = (
    (qc_df["length"] >= 500)
    & (qc_df["n_count"] <= 10)
)
 
counts = {
    "Pass": int(passed.sum()),
    "Flagged": int((~passed).sum()),
}

Code for three figures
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

Code	Purpose
matplotlib.use("Agg")	Generates figures without opening a window
pd.read_csv()	Reads the two datasets
plot_gc_histogram()	Creates the GC histogram
plot_group_scatter()	Creates the gene-expression scatter plot
plot_qc_counts()	Creates the QC bar chart
save_figure(..., dpi=150)	Saves each image at 150 DPI
plt.close(fig)	Closes the figure after saving

- Verified by: i ran pytest, read the docs, compared with data, check with lecturer slides
- My change: i follow ai suggestion
- Used in: make_figures.py


## Entry 2

- Date: 28 December 2026 (5:30 PM)
- Tool: Microsoft Copilot (GPT-5 Chat Model). Accessed 28 December 2026 from https://copilot.microsoft.com/  
- Purpose: explain, hint, debug
- Prompt:show to me how to do these three test
- Output: 
Create:

tests/test_lab10_plots.py

Your tests should inspect the actual Matplotlib Axes.

For example, a test for T1:

import matplotlib.pyplot as plt
 
from src.lab10_plots import plot_gc_histogram
 
 
def test_gc_histogram():
    fig, ax = plt.subplots()
 
    result = plot_gc_histogram([40, 45, 50, 55], ax=ax)
 
    assert result is ax
    assert len(ax.patches) == 10
    assert "GC" in ax.get_xlabel()
    assert "%" in ax.get_xlabel()
 
    plt.close(fig)

Note: Change the import if your functions are stored in a differently named module.

You should also test:

T2: Number of scatter collections and axis labels.
T3: Number of bars, bar heights, and y-axis starting at zero.
- Verified by: i ran pytest and make sure no error found
- My change: i follow ai suggestion
- Used in: test_lab10_plots.py
