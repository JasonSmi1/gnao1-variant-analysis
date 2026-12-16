"""
Which GNAO1 pathogenic variants a base editor could revert, and with which guide.

A base editor makes one chemical change: it deaminates A->G or C->T inside a
narrow window of the protospacer. So the question for each variant is:

  1. Is the needed correction a transition? (transversions need prime editing)
  2. Is there a protospacer that puts the target base in the editing window
     with a PAM the enzyme recognises?
  3. If the editor edits *every* editable base in that window, what protein
     comes out? A guide is only clean if the answer is wild-type.

Step 3 is the one that is easy to skip and expensive to get wrong: several
GNAO1 hotspots have a neighbouring editable base whose co-editing produces a
*different* pathogenic variant.
"""
from __future__ import annotations
import os
import sys
from dataclasses import dataclass, asdict

# Make the module importable whether it is run as a script, imported from the repo root,
# or run under python -I (which drops the script's own directory from sys.path).
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from gnao1_coords import Gnao1Locus, rc, translate

# IUPAC codes, for matching PAM patterns against real sequence.
IUPAC = {"N": "ACGT", "R": "AG", "Y": "CT", "V": "ACG", "W": "AT", "M": "AC",
         "K": "GT", "S": "CG", "B": "CGT", "D": "AGT", "H": "ACT",
         "A": "A", "C": "C", "G": "G", "T": "T"}

# (name, PAM pattern 3' of the spacer, spacer length). Ordered by preference:
# the earlier an enzyme appears, the better characterised it is.
NUCLEASES = [
    ("SpCas9",     "NGG",    20),
    ("SpCas9-NG",  "NG",     20),
    ("SpG",        "NGN",    20),
    ("SpRY(NRN)",  "NRN",    20),
    ("SpRY(NYN)",  "NYN",    20),
    ("SaCas9-KKH", "NNNRRT", 21),
    ("Nme2Cas9",   "NNNNCC", 23),
]

CANONICAL_WINDOW = (4, 8)    # positions an ABE/CBE edits efficiently
EXTENDED_WINDOW = (3, 9)     # positions it edits at lower frequency


def pam_match(seq: str, pattern: str) -> bool:
    return len(seq) == len(pattern) and all(c in IUPAC[p] for c, p in zip(seq, pattern))


def reversion_plan(ref: str, alt: str) -> tuple[str, str | None, str | None]:
    """Which editor class reverts alt->ref, and which strand the deaminase works on.

    Returns (editor_class, strand, target_base). 'PE_only' means the correction
    is a transversion, which no base editor can make.
    """
    match (ref.upper(), alt.upper()):
        case ("G", "A"): return "ABE", "+", "A"   # deaminate the A on the forward strand
        case ("C", "T"): return "ABE", "-", "A"   # the reverse strand carries the A
        case ("T", "C"): return "CBE", "+", "C"
        case ("A", "G"): return "CBE", "-", "C"
    return "PE_only", None, None


@dataclass
class Guide:
    # NOTE: `spacer` is read from the REFERENCE genome, so at the target position it
    # carries the healthy base, not the patient's. It is the genomic protospacer, NOT
    # the oligo to order. Call patient_spacer() for that. Reporting this field as "the
    # guide" is a real and easy mistake: see CHANGELOG.md entries 6 and 10.
    spacer: str
    pam: str
    target_pos_in_spacer: int
    in_canonical_window: bool
    spacer_start_f: int
    spacer_end_f: int
    pam_start_f: int
    pam_end_f: int
    window_bases: str
    nuclease: str = ""
    bystanders_4_8: int = 0


def patient_spacer(guide: "Guide", alt: str) -> str:
    """The 20-mer to order: `guide.spacer` with the patient's allele at the target.

    `guide.spacer` comes from the reference genome and therefore carries the healthy
    base. For a base editor the whole point is that the patient's allele supplies the
    substrate, so the guide must match the patient. On the minus strand the coding-strand
    ALT is complemented.
    """
    minus = guide.pam_start_f < guide.spacer_start_f
    b = rc(alt) if minus else alt
    i = guide.target_pos_in_spacer - 1
    return guide.spacer[:i] + b + guide.spacer[i + 1:]


def scan_base_editor(locus: Gnao1Locus, target_pos: int, strand: str,
                     spacer_len: int, pam_pattern: str,
                     window=CANONICAL_WINDOW, ext=EXTENDED_WINDOW) -> list[Guide]:
    """Every protospacer placing `target_pos` in the extended window with a valid PAM.

    Slides the protospacer along so the target occupies each position in turn,
    reads the real genomic sequence at that placement, and keeps the placements
    whose PAM matches.
    """
    out, pam_len = [], len(pam_pattern)
    for pos in range(1, spacer_len + 1):
        if not (ext[0] <= pos <= ext[1]):
            continue
        if strand == "+":
            s_start = target_pos - (pos - 1)
            s_end = s_start + spacer_len - 1
            p_start, p_end = s_end + 1, s_end + pam_len
            spacer, pam = locus.slice(s_start, s_end), locus.slice(p_start, p_end)
        else:
            # On the minus strand, spacer position 1 is the highest forward coordinate.
            s_end = target_pos + (pos - 1)
            s_start = s_end - spacer_len + 1
            p_end, p_start = s_start - 1, s_start - pam_len
            spacer, pam = rc(locus.slice(s_start, s_end)), rc(locus.slice(p_start, p_end))
        if not pam_match(pam, pam_pattern):
            continue
        out.append(Guide(
            spacer=spacer, pam=pam, target_pos_in_spacer=pos,
            in_canonical_window=window[0] <= pos <= window[1],
            spacer_start_f=s_start, spacer_end_f=s_end,
            pam_start_f=p_start, pam_end_f=p_end,
            window_bases=spacer[ext[0] - 1:ext[1]],
        ))
    return out


def best_guide(locus: Gnao1Locus, target_pos: int, ref: str, alt: str) -> tuple[str, Guide | None, list[Guide]]:
    """Rank guides across all nucleases: canonical window first, then fewest bystanders."""
    cls, strand, target_base = reversion_plan(ref, alt)
    if cls == "PE_only":
        return cls, None, []
    hits: list[Guide] = []
    for name, pam, slen in NUCLEASES:
        for g in scan_base_editor(locus, target_pos, strand, slen, pam):
            g.nuclease = name
            g.bystanders_4_8 = sum(
                1 for i, b in enumerate(g.spacer[3:8], start=4)
                if b == target_base and i != g.target_pos_in_spacer
            )
            hits.append(g)
    order = {n: i for i, (n, _, _) in enumerate(NUCLEASES)}
    hits.sort(key=lambda g: (not g.in_canonical_window, g.bystanders_4_8, order[g.nuclease]))
    return cls, (hits[0] if hits else None), hits


def window_outcomes(locus: Gnao1Locus, guide: Guide, variant_pos: int, variant_alt: str,
                    editor: str = "ABE") -> dict:
    """Translate every edit the editor could make in the window, on the mutant allele.

    This is the check that catches a guide whose over-editing produces a third,
    novel protein rather than restoring wild-type.
    """
    target_base, new_base = ("A", "G") if editor == "ABE" else ("C", "T")

    def pos_to_forward(p: int) -> int:
        return (guide.spacer_start_f + p - 1) if guide.spacer_start_f <= guide.spacer_end_f and \
            guide.pam_start_f > guide.spacer_end_f else (guide.spacer_end_f - (p - 1))

    edits_all = {variant_pos: variant_alt}
    for p in range(CANONICAL_WINDOW[0], CANONICAL_WINDOW[1] + 1):
        if guide.spacer[p - 1] == target_base:
            f = pos_to_forward(p)
            edits_all[f] = new_base if guide.pam_start_f > guide.spacer_end_f else rc(new_base)
    protein = translate(locus.cds_with_edits(edits_all))
    return {"protein_after_full_window_edit": protein,
            "restores_wild_type": protein == locus.protein,
            "n_edits": len(edits_all)}


if __name__ == "__main__":
    locus = Gnao1Locus(sys.argv[1] if len(sys.argv) > 1 else "data/sequence")
    locus.verify()
    # c.607G>A, p.Gly203Arg
    pos = locus.c2g[607]
    cls, best, all_hits = best_guide(locus, pos, ref="G", alt="A")
    print(f"c.607G>A at chr16:{pos:,} -> {cls}; {len(all_hits)} valid guides")
    if best:
        print(f"  best: {best.nuclease}  PAM {best.pam}")
        print(f"        reference protospacer (NOT the oligo): {best.spacer}")
        print(f"        target at position {best.target_pos_in_spacer}, "
              f"{best.bystanders_4_8} bystander adenines in window 4-8")
        # The scan reads the REFERENCE genome, so the spacer above carries the healthy base.
        # A guide ordered for a patient must match the patient's allele instead.
        mut = patient_spacer(best, "A")
        print(f"\n  NOTE: that spacer is read from the reference genome.")
        print(f"  The guide to order, matched to the patient's allele, is:")
        print(f"        5'-{mut}-3'")
        print(f"  Wild-type window (positions 4-8): {best.spacer[3:8]}  "
              f"-> contains an editable adenine: {'A' in best.spacer[3:8]}")
