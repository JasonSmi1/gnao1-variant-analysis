"""Can any side chain sit at Gao position 203?

Builds every arginine rotamer on a 30 deg chi grid at the Gao-Gly203 equivalent in
1GIA (Gai1 + GTPgS) and scores each against the protein and the nucleotide, then
ranks that position against every other glycine in the chain.

Run:  python src/rotamer_scan_203.py
See docs/ROTAMER_SCAN_203.md.
"""
import itertools
import pathlib
import warnings

import numpy as np
from Bio.PDB import MMCIFParser

warnings.filterwarnings("ignore")
ROOT = pathlib.Path(__file__).resolve().parent.parent
SIDE = ["CB", "CG", "CD", "NE", "CZ", "NH1", "NH2"]
POLAR = np.array([n in ("NE", "NH1", "NH2") for n in SIDE])
BONDS = [("CB","CA"),("CG","CB"),("CD","CG"),("NE","CD"),("CZ","NE"),("NH1","CZ"),("NH2","CZ")]
ANGLES = [("CB","CA","N"),("CG","CB","CA"),("CD","CG","CB"),("NE","CD","CG"),
          ("CZ","NE","CD"),("NH1","CZ","NE"),("NH2","CZ","NE")]
# a real side chain in this structure never overlaps these limits by more than 0.09 A
LIM_APOLAR, LIM_HBOND = 3.10, 2.60


def place(a, b, c, bond, angle, tors):
    """NeRF: atom D from A,B,C given |CD|, angle BCD, dihedral ABCD."""
    a, b, c, tors = np.atleast_2d(a), np.atleast_2d(b), np.atleast_2d(c), np.atleast_1d(tors)
    bc = c - b
    bc = bc / np.linalg.norm(bc, axis=-1, keepdims=True)
    n = np.cross(b - a, bc)
    n = n / np.linalg.norm(n, axis=-1, keepdims=True)
    m = np.cross(n, bc)
    d = np.stack([-bond * np.cos(angle) * np.ones_like(tors),
                  bond * np.sin(angle) * np.cos(tors),
                  bond * np.sin(angle) * np.sin(tors)], axis=-1)
    return c + d[..., :1] * bc + d[..., 1:2] * m + d[..., 2:3] * n


def dihedral(p0, p1, p2, p3):
    b0, b1, b2 = p0 - p1, p2 - p1, p3 - p2
    b1 = b1 / np.linalg.norm(b1)
    v, w = b0 - np.dot(b0, b1) * b1, b2 - np.dot(b2, b1) * b1
    return np.arctan2(np.dot(np.cross(b1, v), w), np.dot(v, w))


def angle_at(a, b, c):
    v, w = a - b, c - b
    return np.arccos(np.clip(np.dot(v, w) / np.linalg.norm(v) / np.linalg.norm(w), -1, 1))


def arg_geometry(args):
    """Mean bond lengths, angles and the N-C-CA-CB torsion over real arginines."""
    bond = {x: float(np.mean([np.linalg.norm(r[x].coord - r[y].coord) for r in args]))
            for x, y in BONDS}
    ang = {x: float(np.mean([angle_at(r[x].coord, r[y].coord, r[z].coord) for r in args]))
           for x, y, z in ANGLES}
    tor = float(np.mean([dihedral(r["N"].coord, r["C"].coord, r["CA"].coord, r["CB"].coord)
                         for r in args]))
    return bond, ang, tor


def build_arg(N, CA, C, chis, bond, ang, cbtor):
    k = len(chis[0])
    CB = np.broadcast_to(place(N, C, CA, bond["CB"], ang["CB"], cbtor)[0], (k, 3))
    Nb, CAb = np.broadcast_to(N, (k, 3)), np.broadcast_to(CA, (k, 3))
    CG = place(Nb, CAb, CB, bond["CG"], ang["CG"], chis[0])
    CD = place(CAb, CB, CG, bond["CD"], ang["CD"], chis[1])
    NE = place(CB, CG, CD, bond["NE"], ang["NE"], chis[2])
    CZ = place(CG, CD, NE, bond["CZ"], ang["CZ"], chis[3])
    NH1 = place(CD, NE, CZ, bond["NH1"], ang["NH1"], chis[4])
    NH2 = place(CD, NE, CZ, bond["NH2"], ang["NH2"], chis[4] + np.pi)
    return np.stack([CB, CG, CD, NE, CZ, NH1, NH2], axis=1)


def environment(chain, resnum, radius=13.0):
    """Heavy atoms near a residue, minus that residue and its neighbours' backbone."""
    xyz, el, lbl = [], [], []
    for r in chain:
        for a in r:
            if a.element == "H" or r.resname == "HOH":
                continue
            if r.id[0] == " " and r.id[1] == resnum:
                continue
            if (r.id[0] == " " and r.id[1] in (resnum - 1, resnum + 1)
                    and a.get_name() in ("N", "CA", "C", "O")):
                continue
            xyz.append(a.coord)
            el.append(a.element)
            lbl.append(("NUC" if r.resname in ("GSP", "MG") else "PRO",
                        f"{r.resname}{r.id[1]} {a.get_name()}"))
    xyz, el = np.array(xyz), np.array(el)
    keep = np.linalg.norm(xyz - chain[resnum]["CA"].coord, axis=1) < radius
    return xyz[keep], el[keep], [l for l, k in zip(lbl, keep) if k]


def main():
    chain = MMCIFParser(QUIET=True).get_structure("1GIA", ROOT / "structures/1GIA.cif")[0]["A"]
    args = [r for r in chain if r.id[0] == " " and r.resname == "ARG"
            and all(n in r for n in ["N", "CA", "C"] + SIDE)]
    bond, ang, cbtor = arg_geometry(args)

    # --- calibration: how far do real side chains intrude on these limits? ---
    worst = 0.0
    for r in args:
        exyz, eel, _ = environment(chain, r.id[1])
        sc = np.array([r[x].coord for x in SIDE])
        d = np.linalg.norm(sc[:, None, :] - exyz[None, :, :], axis=-1)
        lim = np.where(POLAR[:, None] & np.isin(eel, ["N", "O"])[None, :], LIM_HBOND, LIM_APOLAR)
        worst = max(worst, float((lim - d).max()))
    print(f"calibration: worst overlap by a real arginine = {worst:.2f} A "
          f"(over {len(args)} side chains)")

    # --- scan every rotamer at the Gao-Gly203 equivalent ---
    target = 202
    g = chain[target]
    grid = np.array(list(itertools.product(*( [np.arange(0, 2*np.pi, np.deg2rad(30))]*4
                                              + [np.arange(0, np.pi, np.deg2rad(30))] ))))
    sc = build_arg(g["N"].coord, g["CA"].coord, g["C"].coord,
                   [grid[:, i] for i in range(5)], bond, ang, cbtor)
    exyz, eel, elbl = environment(chain, target)
    lim = np.where(POLAR[:, None] & np.isin(eel, ["N", "O"])[None, :], LIM_HBOND, LIM_APOLAR)
    best, best_at = np.inf, None
    per_atom = np.zeros(len(SIDE))
    for s in range(0, len(grid), 4000):
        e = min(s + 4000, len(grid))
        d = np.linalg.norm(sc[s:e, :, None, :] - exyz[None, None, :, :], axis=-1)
        ov = lim[None] - d
        per_atom += (ov > 0).any(axis=2).sum(axis=0)
        flat = ov.reshape(e - s, -1)
        i = int(flat.max(axis=1).argmin())
        if flat[i].max() < best:
            best, best_at = float(flat[i].max()), elbl[int(flat[i].argmax()) % len(exyz)]
    print(f"\nrotamers scanned at residue {target} (= Gao 203): {len(grid):,}")
    print(f"  clash-free: {int((per_atom * 0).sum())} "
          f"(every rotamer clashes; CB alone clashes in "
          f"{100 * per_atom[0] / len(grid):.0f}% of them)")
    print(f"  least-clashing rotamer still overlaps by {best:.2f} A, against {best_at[1]}")
    for n, c in zip(SIDE, per_atom):
        print(f"    {n:<4} clashes in {100 * c / len(grid):5.1f}% of rotamers")

    # --- rank every glycine by whether a Cbeta would fit at all ---
    print("\nvirtual-CB overlap for every glycine (positive = clash):")
    rows = []
    for r in chain:
        if r.id[0] != " " or r.resname != "GLY" or not all(n in r for n in ("N", "CA", "C")):
            continue
        cb = place(r["N"].coord, r["C"].coord, r["CA"].coord, bond["CB"], ang["CB"], cbtor)[0]
        exyz, eel, elbl = environment(chain, r.id[1])
        d = np.linalg.norm(exyz - cb, axis=1)
        j = int((LIM_APOLAR - d).argmax())
        nuc = np.array([l[0] == "NUC" for l in elbl])
        rows.append((r.id[1], float(LIM_APOLAR - d[j]), float(d[j]), elbl[j][1],
                     float(d[nuc].min()) if nuc.any() else float("nan")))
    rows.sort(key=lambda x: -x[1])
    print(f"  {'Gai1':>7} {'= Gao':>6} {'overlap':>8} {'dist':>6} {'to nucleotide':>14}  contact")
    for n, ov, dd, who, nuc in rows:
        gao = n + 1 if 119 <= n <= 311 else n
        mark = "  <-- Gao Gly203" if n == target else ""
        print(f"  Gly{n:<4} {gao:>6} {ov:8.2f} {dd:6.2f} {nuc:14.2f}  {who}{mark}")
    rank = [i for i, r in enumerate(rows) if r[0] == target][0] + 1
    print(f"\n  Gly{target} ranks {rank} of {len(rows)} glycines by CB overlap; "
          f"{sum(1 for r in rows if r[1] > 0)} of {len(rows)} clash at all")


if __name__ == "__main__":
    main()
