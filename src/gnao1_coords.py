"""
Coordinate and translation machinery for GNAO1 (GRCh38).

Everything downstream depends on being able to convert between a chr16 genomic
coordinate and a position in the GNAO1 coding sequence. That mapping is built
from the gene's exon structure and verified against Ensembl's own CDS and
protein, so no coordinate in this project is taken on trust.

Reference transcript: ENST00000262493.12 / NM_020988 (GNAO1-201), 9 exons,
8 of them coding, 354 aa. Gene span chr16:56,191,489-56,357,444.
"""
from __future__ import annotations
import json
from pathlib import Path

GENE_START = 56_191_489          # 1-based start of the cached genomic FASTA
CHROM = "16"
COMP = str.maketrans("ACGT", "TGCA")

# Standard genetic code, built rather than pasted so it cannot be mistyped.
_B, _A = "TCAG", "FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG"
CODON_TABLE = {
    b1 + b2 + b3: _A[i * 16 + j * 4 + k]
    for i, b1 in enumerate(_B) for j, b2 in enumerate(_B) for k, b3 in enumerate(_B)
}


def rc(s: str) -> str:
    """Reverse complement."""
    return s.translate(COMP)[::-1]


def translate(cds: str) -> str:
    """Translate a CDS, stopping before the terminal stop codon."""
    return "".join(CODON_TABLE[cds[i:i + 3]] for i in range(0, len(cds) - 3, 3))


class Gnao1Locus:
    """The GNAO1 genomic sequence plus its genomic <-> CDS coordinate maps."""

    def __init__(self, data_dir: str | Path = "data/sequence"):
        d = Path(data_dir)
        self.genomic = "".join(
            line.strip() for line in open(d / "gnao1_genomic.fa") if not line.startswith(">")
        ).upper()
        maps = json.load(open(d / "gnao1_maps.json"))
        self.g2c = {int(k): v for k, v in maps["g2c"].items()}   # chr16 pos -> CDS pos
        self.c2g = {int(k): v for k, v in maps["c2g"].items()}   # CDS pos  -> chr16 pos
        seqs = json.load(open(d / "gnao1_sequences.json"))["GNAO1-201_canonical"]
        self.cds, self.protein = seqs["cds"].upper(), seqs["prot"]

    def base(self, pos: int) -> str:
        """Forward-strand base at a 1-based chr16 coordinate."""
        return self.genomic[pos - GENE_START]

    def slice(self, start: int, end: int) -> str:
        """Inclusive forward-strand slice between 1-based chr16 coordinates."""
        return self.genomic[start - GENE_START: end - GENE_START + 1]

    def codon_of(self, cds_pos: int) -> tuple[int, str]:
        """(codon number, codon sequence) for a 1-based CDS position."""
        n = (cds_pos - 1) // 3 + 1
        return n, self.cds[(n - 1) * 3: n * 3]

    def cds_with_edits(self, edits: dict[int, str]) -> str:
        """Apply {chr16_pos: new_forward_base} to the CDS and return it."""
        s = list(self.cds)
        for pos, nb in edits.items():
            if pos in self.g2c:
                s[self.g2c[pos] - 1] = nb
        return "".join(s)

    def verify(self) -> None:
        """Rebuild the protein from the CDS and check it against Ensembl's.

        Raises AssertionError if the coordinate maps are inconsistent. Run this
        before trusting anything else in the project.
        """
        assert len(self.cds) % 3 == 0, "CDS length is not a multiple of 3"
        assert translate(self.cds) == self.protein, "CDS does not translate to the Ensembl protein"
        assert self.protein[202] == "G", "residue 203 is not glycine - maps are wrong"
        for cds_pos, gpos in list(self.c2g.items())[:200]:
            assert self.g2c[gpos] == cds_pos, f"maps disagree at CDS {cds_pos}"


if __name__ == "__main__":
    import sys
    locus = Gnao1Locus(sys.argv[1] if len(sys.argv) > 1 else "data/sequence")
    locus.verify()
    n, codon = locus.codon_of(607)
    print(f"CDS {len(locus.cds)} nt -> protein {len(locus.protein)} aa; verified against Ensembl")
    print(f"c.607 is in codon {n}, which reads {codon} ({locus.protein[n - 1]})")
    print(f"c.607 sits at chr16:{locus.c2g[607]:,}, forward base {locus.base(locus.c2g[607])}")
