"""
Genome-wide off-target scan for a CRISPR guide, against GRCh38.

Finds every position in the genome whose 20-mer is within N mismatches of the
guide and is followed by a matching PAM, then annotates the hits with RefSeq
genes and exons.

Two things this does NOT do, and no sequence scan can:
  - DNA and RNA bulges, which create off-targets a mismatch count cannot see.
  - Guide-independent deamination, where the base editor's deaminase acts
    without the guide at all. That needs RNA-seq in edited cells.

Every hit here is a *predicted* binding site. Confirming them means GUIDE-seq
or CIRCLE-seq followed by deep sequencing at the nominated sites.

Genome file: https://hgdownload.soe.ucsc.edu/goldenPath/hg38/bigZips/hg38.2bit
Annotation:  https://hgdownload.soe.ucsc.edu/goldenPath/hg38/database/refGene.txt.gz
"""
from __future__ import annotations
import gzip
import struct
from collections import defaultdict
from pathlib import Path

import numpy as np
import pandas as pd

# 2bit packs bases two bits each, in this order.
CODE2BASE = np.array(list("TCAG"), dtype="U1")
B2C = {"T": 0, "C": 1, "A": 2, "G": 3}
RCT = str.maketrans("ACGT", "TGCA")


def rc(s: str) -> str:
    return s.translate(RCT)[::-1]


class TwoBit:
    """Minimal reader for the UCSC .2bit format.

    Only what this project needs: the sequence index, and whole chromosomes as
    a uint8 array with N blocks marked 4 so they can never match a base.
    """

    def __init__(self, path: str | Path):
        self.f = open(path, "rb")
        magic, _version, nseq, _reserved = struct.unpack("<IIII", self.f.read(16))
        if magic != 0x1A412743:
            raise ValueError(f"not a 2bit file (magic {magic:#x})")
        self.index: dict[str, int] = {}
        for _ in range(nseq):
            name_len = self.f.read(1)[0]
            name = self.f.read(name_len).decode()
            (offset,) = struct.unpack("<I", self.f.read(4))
            self.index[name] = offset

    def codes(self, name: str) -> np.ndarray:
        """Whole sequence as uint8: T=0 C=1 A=2 G=3, N=4."""
        f = self.f
        f.seek(self.index[name])
        (dna_size,) = struct.unpack("<I", f.read(4))
        (n_blocks,) = struct.unpack("<I", f.read(4))
        n_starts = np.frombuffer(f.read(4 * n_blocks), dtype="<u4")
        n_sizes = np.frombuffer(f.read(4 * n_blocks), dtype="<u4")
        (mask_blocks,) = struct.unpack("<I", f.read(4))
        f.seek(8 * mask_blocks + 4, 1)                      # skip mask blocks + reserved
        raw = np.frombuffer(f.read((dna_size + 3) // 4), dtype=np.uint8)
        out = np.empty(raw.size * 4, dtype=np.uint8)
        out[0::4] = raw >> 6
        out[1::4] = (raw >> 4) & 3
        out[2::4] = (raw >> 2) & 3
        out[3::4] = raw & 3
        out = out[:dna_size]
        for s, l in zip(n_starts, n_sizes):                 # N is stored as T; mark it
            out[s:s + l] = 4
        return out


def scan_genome(two_bit: TwoBit, guide: str, pam_last_base: str = "G",
                max_mismatches: int = 4, chunk: int = 32_000_000,
                primary_only: bool = True, progress=print) -> pd.DataFrame:
    """Scan both strands for near-matches to `guide` followed by an N{pam_last_base} PAM.

    The search is vectorised: for each of the 20 protospacer positions, one
    numpy comparison over the whole chunk accumulates a mismatch count. The
    reverse strand is handled by searching the forward strand for the reverse
    complement of guide+PAM, which avoids building a second copy of the genome.
    """
    g = np.array([B2C[c] for c in guide], dtype=np.uint8)
    gr = np.array([B2C[c] for c in rc(guide)], dtype=np.uint8)
    pam_code = B2C[pam_last_base]
    rc_pam_code = B2C[rc(pam_last_base)]
    W = len(guide) + 2                                      # protospacer + 2-base PAM

    names = list(two_bit.index)
    if primary_only:                                        # alt/fix contigs duplicate primary sequence
        names = [c for c in names if not (c.endswith("_alt") or c.endswith("_fix"))]

    rows, n_scanned = [], 0
    for ci, chrom in enumerate(names):
        full = two_bit.codes(chrom)
        n_scanned += len(full)
        for start in range(0, max(len(full) - W + 1, 0), chunk - W + 1):
            seq = full[start: start + chunk]
            M = len(seq) - W + 1
            if M <= 0:
                break
            for strand, pattern, offset in (("+", g, 0), ("-", gr, 2)):
                mm = np.zeros(M, dtype=np.uint8)
                for i in range(len(guide)):
                    mm += (seq[offset + i: offset + i + M] != pattern[i])
                pam_ok = (seq[W - 1:W - 1 + M] == pam_code) if strand == "+" \
                    else (seq[0:M] == rc_pam_code)
                for j in np.flatnonzero((mm <= max_mismatches) & pam_ok):
                    window = "".join(CODE2BASE[seq[j: j + W]])
                    proto = window[:len(guide)] if strand == "+" else rc(window[2:])
                    pam = window[len(guide):] if strand == "+" else rc(window[:2])
                    rows.append((chrom, int(start + j + offset + 1), strand, proto, pam, int(mm[j])))
        del full
        if progress and (ci % 6 == 0 or ci == len(names) - 1):
            progress(f"  {chrom:<24} {len(rows):>6} hits")

    hits = pd.DataFrame(rows, columns=["chrom", "start_1based", "strand",
                                       "protospacer", "pam", "mismatches"])
    hits = hits.drop_duplicates(subset=["chrom", "start_1based", "strand"]).reset_index(drop=True)
    # An adenine base editor can only act where the window holds an A.
    hits["A_in_window_4_8"] = hits.protospacer.str[3:8].str.contains("A")
    hits["mm_positions"] = [
        ",".join(str(i + 1) for i, (a, b) in enumerate(zip(p, guide)) if a != b)
        for p in hits.protospacer
    ]
    # Mismatches in positions 11-20 disrupt binding far more than PAM-distal ones.
    hits["mm_pam_proximal"] = [
        sum(1 for x in p.split(",") if x and int(x) >= 11) for p in hits.mm_positions
    ]
    hits.attrs["bases_scanned"] = n_scanned
    return hits.sort_values(["mismatches", "chrom", "start_1based"]).reset_index(drop=True)


def load_refgene(path: str | Path) -> dict[str, list]:
    """Parse UCSC refGene.txt.gz into {chrom: [(txStart, txEnd, cdsStart, cdsEnd, gene, exonStarts, exonEnds)]}."""
    by_chrom = defaultdict(list)
    with gzip.open(path, "rt") as f:
        for line in f:
            p = line.rstrip("\n").split("\t")
            by_chrom[p[2]].append((
                int(p[4]), int(p[5]), int(p[6]), int(p[7]), p[12],
                [int(x) for x in p[9].rstrip(",").split(",")],
                [int(x) for x in p[10].rstrip(",").split(",")],
            ))
    return by_chrom


def annotate(hits: pd.DataFrame, by_chrom: dict, guide_len: int = 20) -> pd.DataFrame:
    """Add gene / exonic / coding columns. Coordinates in refGene are 0-based half-open."""
    genes, exonic, coding = [], [], []
    for r in hits.itertuples():
        lo, hi = r.start_1based - 1, r.start_1based - 1 + guide_len
        g, ex, cd = set(), False, False
        for (txs, txe, cs, ce, name, es, ee) in by_chrom.get(r.chrom, ()):
            if txe <= lo or txs >= hi:
                continue
            g.add(name)
            for a, b in zip(es, ee):
                if b > lo and a < hi:
                    ex = True
                    if ce > cs and min(b, ce) > max(a, cs):
                        cd = True
        genes.append(";".join(sorted(g)))
        exonic.append(ex)
        coding.append(cd)
    out = hits.copy()
    out["genes"], out["exonic"], out["coding"] = genes, exonic, coding
    return out


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--two-bit", required=True, help="path to hg38.2bit")
    ap.add_argument("--refgene", required=True, help="path to refGene.txt.gz")
    ap.add_argument("--guide", default="GACGTCAGAGGCCAGCGATC",
                    help="20-nt protospacer, matched to the mutant allele")
    ap.add_argument("--max-mismatches", type=int, default=4)
    ap.add_argument("--out", default="offtargets.csv")
    a = ap.parse_args()

    tb = TwoBit(a.two_bit)
    hits = scan_genome(tb, a.guide, max_mismatches=a.max_mismatches)
    hits = annotate(hits, load_refgene(a.refgene), guide_len=len(a.guide))
    hits.to_csv(a.out, index=False)
    print(f"\n{hits.attrs['bases_scanned']:,} bases scanned; {len(hits)} sites <= {a.max_mismatches} mismatches")
    print(hits.mismatches.value_counts().sort_index().to_string())
    print(f"\nwrote {a.out}")
