# SECB3203 Lab 11 - Biopython

Student: NORHASLIN BINTI SHARI, A24CS0149

## Setup
    python -m venv .venv
    source .venv/bin/activate        # Windows: .venv\Scripts\activate
    pip install -r requirements.txt

## Run
    python -m pytest                 # all tests
    ruff check src                   # style check

## What is in this repository
- `src/bio_tools.py` : read_records, translate_record, gc_table, pairwise_score, find_orfs, filter_fastq (my code)
- `src/sequence_utils.py`, `src/lookup.py` : given (Weeks 4 and 5). I may replace them with my own versions.
- `data/` : synthetic amplicons.fasta and reads.fastq
- `tests/` : visible tests and my own agreement tests (`test_lab11_agreement.py`)
- `AI_USE_LOG.md` : my AI prompt log (or nil return)

## Notes
All data are synthetic. My code raises a ValueError when the DNA length is not divisible by 3, while Biopython may ignore the extra bases. This is because my code checks the sequence more strictly.
