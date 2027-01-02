"""Week 12 - Biopython for records, translation, alignment, ORFs and FASTQ filtering."""
from pathlib import Path

from Bio import SeqIO
from Bio.Align import PairwiseAligner
from Bio.Seq import Seq
from Bio.SeqUtils import gc_fraction


def read_records(path, fmt: str = "fasta") -> list:
    """Read all records of a file in the given format (fasta, fastq, genbank...)."""
    return list(SeqIO.parse(path, fmt)) 


def translate_record(record, to_stop: bool = True) -> str:
    """Translate a record; trailing bases that do not fill a codon are ignored."""
    seq = str(record.seq)
    seq = seq[: len(seq) // 3 * 3]  #truncate to multiple of 3
    return str(Seq(seq).translate(to_stop=to_stop))


def gc_table(records) -> list[dict]:
    """One row per record with id, length and GC percentage (2 decimals)."""
    return [
        {"id": record.id, "length": len(record.seq), "gc_percent": round(gc_fraction(record.seq) * 100, 2)}
        for record in records ]


def pairwise_score(a: str, b: str, mode: str = "global") -> float:
    """Alignment score with match +2, mismatch -1, gap open -2, gap extend -0.5."""
    if mode not in ("global", "local"):
        raise ValueError(f"mode must be 'global' or 'local'")
    aligner = PairwiseAligner()
    aligner.mode = mode
    aligner.match_score = 2.0
    aligner.mismatch_score = -1.0
    aligner.open_gap_score = -2.0
    aligner.extend_gap_score = -0.5
    return float(aligner.score(a.upper(), b.upper()))


def find_orfs(seq: str, min_aa: int = 30) -> list[tuple[int, int, str]]:
    """Find ATG...stop open reading frames on both strands.

    Returns (start, strand, protein) tuples sorted by strand then start. start
    is the 0-based nucleotide index on that strand (the reverse complement for
    strand -1). Only ORFs that end in a stop codon and have at least min_aa
    amino acids are reported.
    """
    forward = Seq(seq.upper())  
    orfs: list[tuple[int, int, int, str]] = []
    for strand, strand_seq in (
        (1, forward),
        (-1, forward.reverse_complement()), ):

        s = str(strand_seq)
        for frame in range(3):
            usable = len(s) - (len(s) - frame) % 3
            protein = str(Seq(s[frame:usable]).translate())
            aa_index = 0
            for chunk in protein.split("*")[:-1]:
                first_m = chunk.find("M")
                if (first_m != -1) and len(chunk) - first_m >= min_aa:
                    orfs.append(
                        (frame + 3 * (aa_index + first_m), strand, 
                         chunk[first_m:],
                    ))

                aa_index += len(chunk) + 1
    return sorted(orfs, key=lambda o: (-o[1], o[0]))


def filter_fastq(in_path, out_path, min_mean_q: float = 20.0) -> int:
    """Keep reads whose mean Phred quality is at least min_mean_q; return how many."""
    kept = [ 
        rec for rec in SeqIO.parse(in_path, "fastq")
        if sum(rec.letter_annotations["phred_quality"]) / len(rec) >= min_mean_q ]
    
    out_path = Path(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    SeqIO.write(kept, out_path, "fastq")
    
    return len(kept)
    
