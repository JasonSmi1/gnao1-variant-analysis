"""
What sits around residue 203, and whether it is really crowded.

This module produced the result that refuted this project's own structural claim. The
explanation being tested was "arginine at 203 jams the hinge." Two tests, both negative:

  1. Backbone conformation. If Gly203 sat in a region of phi/psi space only glycine can
     occupy, no substitution would be possible. It doesn't - phi is -71 degrees.
  2. Steric crowding. Measured against every other glycine in the same structure rather
     than against intuition, Gly203 is the second *roomiest*, not the tightest.

The control in step 2 is the point. Asking "does this look crowded?" returns whatever you
expect. Ranking it among its peers does not.

Caveat that keeps the question open: PDB 6K41 contains no nucleotide. The GTP this motif
exists to sense is absent, so these counts may understate the real occupancy.
"""
from __future__ import annotations
import math

import gemmi
import numpy as np
import pandas as pd

# Standard residue names, used to tell protein from everything else.
STD = {"ALA","ARG","ASN","ASP","CYS","GLN","GLU","GLY","HIS","ILE","LEU","LYS",
       "MET","PHE","PRO","SER","THR","TRP","TYR","VAL","MSE"}


def load(path: str, chain: str = "A"):
    st = gemmi.read_structure(path)
    st.setup_entities()
    return st[0], st[0][chain]


def residue(chain, seqid: int):
    for r in chain:
        if r.seqid.num == seqid:
            return r
    return None


def atom(res, name: str):
    a = res.find_atom(name, "*")
    return np.array([a.pos.x, a.pos.y, a.pos.z]) if a else None


def dihedral(p0, p1, p2, p3) -> float:
    b0, b1, b2 = p0 - p1, p2 - p1, p3 - p2
    b1n = b1 / np.linalg.norm(b1)
    v = b0 - np.dot(b0, b1n) * b1n
    w = b2 - np.dot(b2, b1n) * b1n
    return math.degrees(math.atan2(np.dot(np.cross(b1n, v), w), np.dot(v, w)))


def backbone_angles(chain, seqid: int) -> tuple[float, float]:
    """(phi, psi). A positive phi would mean a conformation only glycine tolerates."""
    r, rp, rn = residue(chain, seqid), residue(chain, seqid - 1), residue(chain, seqid + 1)
    phi = dihedral(atom(rp, "C"), atom(r, "N"), atom(r, "CA"), atom(r, "C"))
    psi = dihedral(atom(r, "N"), atom(r, "CA"), atom(r, "C"), atom(rn, "N"))
    return phi, psi


def virtual_cb(res) -> np.ndarray | None:
    """Where a side chain would start. Glycine has no CB, so this is constructed."""
    N, CA, C = atom(res, "N"), atom(res, "CA"), atom(res, "C")
    if N is None or CA is None or C is None:
        return None
    b, c = CA - N, C - CA
    return -0.58273431 * np.cross(b, c) + 0.56802827 * b - 0.54067466 * c + CA


def _atom_index(model):
    coords, ch_names, nums = [], [], []
    for ch in model:
        for res in ch:
            if res.name == "HOH":
                continue
            for a in res:
                coords.append([a.pos.x, a.pos.y, a.pos.z])
                ch_names.append(ch.name)
                nums.append(res.seqid.num)
    return np.array(coords), np.array(ch_names), np.array(nums)


def crowding(model, chain_name: str, seqid: int) -> dict | None:
    """Atoms near where a side chain would sit, excluding the residue and its neighbours."""
    cb = virtual_cb(residue(model[chain_name], seqid))
    if cb is None:
        return None
    coords, chs, nums = _atom_index(model)
    d = np.linalg.norm(coords - cb, axis=1)
    keep = ~((chs == chain_name) & (np.abs(nums - seqid) <= 1))
    d = d[keep]
    return {"nearest": float(d.min()), "n_within_5": int((d <= 5).sum()),
            "n_within_6": int((d <= 6).sum()), "n_within_8": int((d <= 8).sum())}


def neighbours(model, chain_name: str, seqid: int, radius: float = 8.0) -> pd.DataFrame:
    """Every residue with an atom within `radius` of the virtual CB, nearest first."""
    cb = virtual_cb(residue(model[chain_name], seqid))
    rows = {}
    for ch in model:
        for res in ch:
            if ch.name == chain_name and abs(res.seqid.num - seqid) <= 1:
                continue
            for a in res:
                d = float(np.linalg.norm(np.array([a.pos.x, a.pos.y, a.pos.z]) - cb))
                key = (ch.name, res.name, res.seqid.num)
                if d <= radius and (key not in rows or d < rows[key][0]):
                    rows[key] = (d, a.name)
    out = [{"chain": c, "residue": rn, "seqid": n, "distance_A": round(d, 2), "atom": an}
           for (c, rn, n), (d, an) in rows.items()]
    return pd.DataFrame(out).sort_values("distance_A").reset_index(drop=True)


def glycine_crowding_table(model, chain_name: str = "A",
                           pathogenic: set[int] | None = None) -> pd.DataFrame:
    """The control: every glycine in the chain, measured the same way."""
    pathogenic = pathogenic or {40, 42, 45, 184, 203, 204, 352}
    rows = []
    for r in model[chain_name]:
        if r.name != "GLY":
            continue
        c = crowding(model, chain_name, r.seqid.num)
        if c:
            rows.append({"residue": r.seqid.num, **c,
                         "carries_pathogenic_variant": r.seqid.num in pathogenic})
    return pd.DataFrame(rows).sort_values("n_within_6", ascending=False).reset_index(drop=True)


def has_nucleotide(model) -> list[str]:
    """Non-protein, non-water components. Empty of nucleotide means the site is unoccupied."""
    return sorted({r.name for ch in model for r in ch
                   if r.name not in STD and r.name != "HOH"})


if __name__ == "__main__":
    import sys
    path = sys.argv[1] if len(sys.argv) > 1 else "structures/6K41.cif"
    model, A = load(path)
    phi, psi = backbone_angles(A, 203)
    print(f"residue 203 is {residue(A, 203).name}; phi {phi:.1f}, psi {psi:.1f}")
    print(f"  a positive phi would mean glycine is required here: {'yes' if phi > 0 else 'NO'}")
    print(f"\nnon-protein components in this structure: {has_nucleotide(model) or 'none'}")
    print("\nnearest neighbours to where a side chain would sit:")
    print(neighbours(model, "A", 203).head(6).to_string(index=False))
    G = glycine_crowding_table(model)
    g203 = G[G.residue == 203].iloc[0]
    rank = int((G.n_within_6 < g203.n_within_6).sum()) + 1
    print(f"\nGly203: {g203.n_within_6} atoms within 6 A, median {G.n_within_6.median():.0f}; "
          f"rank {rank} of {len(G)} glycines (1 = least crowded)")
