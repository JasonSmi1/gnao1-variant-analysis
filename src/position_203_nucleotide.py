"""Position 203 against the nucleotide.

Measures, inside a nucleotide-bound Galpha structure, how close the residue
equivalent to Gao Gly203 lies to the GTP gamma-phosphate -- and documents why the
same question cannot be answered from 6K41.

Run:  python src/position_203_nucleotide.py
Needs: biopython, and structures/1GIA.cif and structures/6K41.cif.
See docs/POSITION_203_NUCLEOTIDE.md.
"""
import pathlib
import warnings

import numpy as np
from Bio.PDB import MMCIFParser
from Bio.Data.IUPACData import protein_letters_3to1 as T31

warnings.filterwarnings("ignore")
ROOT = pathlib.Path(__file__).resolve().parent.parent

# Gao -> Gai1, from a BLOSUM62 global alignment of P09471 against P63096.
# NOT a uniform -1: S47 maps 1:1, G203 maps to G202.
BLOCKS = [(1, 118, 0), (120, 312, -1), (313, 354, 0)]


def map_gao_to_gai1(resnum):
    for lo, hi, off in BLOCKS:
        if lo <= resnum <= hi:
            return resnum + off
    raise ValueError(f"Gao residue {resnum} falls in an unaligned gap")


def virtual_cb(res):
    """Ideal-geometry Cbeta from backbone N, CA, C."""
    n, ca, c = res["N"].coord, res["CA"].coord, res["C"].coord
    b, cc = ca - n, c - ca
    return -0.58273431 * np.cross(b, cc) + 0.56802827 * b - 0.54067466 * cc + ca


def main():
    parser = MMCIFParser(QUIET=True)

    # --- why 6K41 cannot answer this ---
    ch_a = parser.get_structure("6K41", ROOT / "structures/6K41.cif")[0]["A"]
    present = sorted(r.id[1] for r in ch_a if r.id[0] == " ")
    missing = [n for n in range(present[0], present[-1] + 1) if n not in set(present)]
    helical = [n for n in missing if 60 <= n <= 180]
    print(f"6K41 chain A: {len(present)} residues modelled, {len(missing)} missing")
    print(f"  helical domain (60-180) missing: {len(helical)}/121 residues")
    print(f"  het groups on chain A: "
          f"{sorted({r.resname for r in ch_a if r.id[0] != ' ' and r.resname != 'HOH'})}")
    print("  -> receptor-opened, nucleotide-free; one wall of the pocket absent.\n")

    # --- the measurement, inside 1GIA alone ---
    model = parser.get_structure("1GIA", ROOT / "structures/1GIA.cif")[0]["A"]
    res = {r.id[1]: r for r in model if r.id[0] == " "}
    gsp = {at.get_name(): at.coord for at in next(r for r in model if r.resname == "GSP")}

    print("Inside 1GIA (Gai1 + GTPgS), no superposition:")
    print(f"{'Gai1':>6} {'= Gao':>7} {'min->nuc':>9} {'CA->PG':>8} {'vCB->nuc':>9}  nearest")
    for gao_num in (203, 205, 209):
        gai_num = map_gao_to_gai1(gao_num)
        r = res[gai_num]
        dmin = min(np.linalg.norm(a.coord - v) for a in r for v in gsp.values())
        dpg = np.linalg.norm(r["CA"].coord - gsp["PG"])
        dcb = min(np.linalg.norm(virtual_cb(r) - v) for v in gsp.values())
        near = min((np.linalg.norm(r["CA"].coord - v), k) for k, v in gsp.items())
        label = f"{T31[r.resname.capitalize()]}{gai_num}"
        print(f"{label:>6} {gao_num:>7} {dmin:9.2f} {dpg:8.2f} {dcb:9.2f}  {near[1]} at {near[0]:.2f}")

    q = res[map_gao_to_gai1(205)]
    print(f"\nGround-state control: Gln204 NE2->PG = "
          f"{np.linalg.norm(q['NE2'].coord - gsp['PG']):.2f} A")
    print("  (this glutamine orients the hydrolytic water in the transition state;")
    print("   it does not contact the gamma-phosphate in the ground state)")


if __name__ == "__main__":
    main()
