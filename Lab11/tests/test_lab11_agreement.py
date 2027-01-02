import pytest
from Bio import BiopythonWarning
from Bio.Seq import Seq
from Bio.SeqUtils import gc_fraction

from src.sequence_utils import gc_content, find_motif
from src.lookup import translate

def test_gc_agreement_N():
    dna = "ATGCNGC"

    with pytest.raises(ValueError):
        gc_content(dna)
    bio_result = gc_fraction(dna) * 100

    assert bio_result == pytest.approx(66.66666666666666)

def test_motif_agreement_overlap():
    dna = "AAAA"
    motif = "AA"

    own_result = find_motif(dna, motif)
    bio_overlap = Seq(dna).count_overlap(motif)
    bio_non_overlap = Seq(dna).count(motif)

    assert len(own_result) == bio_overlap
    assert own_result == [0, 1, 2]
    assert bio_non_overlap == 2
    assert bio_overlap == 3


def test_translate_agreement():
    dna = "ATGGCTG"

    with pytest.raises(ValueError):
        translate(dna)  # This should raise an error because the length is not a multiple of 3

    with pytest.warns(BiopythonWarning):
        bio_result = str(Seq(dna).translate())

    assert bio_result == "MA"