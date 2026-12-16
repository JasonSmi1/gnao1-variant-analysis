"""
Is the mutated residue one evolution has been able to change?

Fetches GNAO1 orthologues and human paralogues from Ensembl, aligns each one
pairwise to human Gao, and reads off the residue aligned to each human
position. Anchoring everything to human means every count is per human residue,
which is what the variant coordinates are in.

Pairwise-to-reference rather than a true multiple alignment: for a protein this
conserved the two agree, and it needs no external aligner.
"""
from __future__ import annotations
import glob
import json
import re

import numpy as np
import pandas as pd

GNAO1_GENE_ID = "ENSG00000087258"
HUMAN_PROTEIN_ID = "ENSP00000262493"

# Spans ~700 My: primate, rodent, marsupial, reptile, bony fish, cartilaginous
# fish, insect, nematode. Species absent from Ensembl Compara are skipped.
SPECIES = {
    "macaca_mulatta": "Rhesus macaque", "mus_musculus": "Mouse",
    "monodelphis_domestica": "Opossum", "crocodylus_porosus": "Saltwater crocodile",
    "pelodiscus_sinensis": "Chinese softshell turtle", "danio_rerio": "Zebrafish",
    "salmo_salar": "Atlantic salmon", "takifugu_rubripes": "Fugu",
    "callorhinchus_milii": "Elephant shark", "petromyzon_marinus": "Sea lamprey",
    "drosophila_melanogaster": "Fruit fly", "caenorhabditis_elegans": "Nematode",
}


def load_ensembl_calls():
    """Load the sci-bio-gene-protein-lookup kernel, which provides the Ensembl calls."""
    d = sorted(glob.glob("/root/.claude/plugins/synced/*/sci-bio-gene-protein-lookup"
                         "/skills/sci-bio-gene-protein-lookup"))
    if not d:
        raise RuntimeError("Ensembl lookup skill not found; fetch sequences another way")
    ns: dict = {}
    exec(open(d[0] + "/kernel.py").read(), ns)
    return ns


def fetch_sequences(ns) -> dict:
    """Human Gao plus its orthologues and human paralogues, as {label: {seq, kind, id}}."""
    seqs = {"Human (Gao)": {"seq": ns["ensembl_sequence"](
        stable_id=HUMAN_PROTEIN_ID, seq_type="protein")["seq"], "kind": "self", "id": HUMAN_PROTEIN_ID}}

    orth = ns["ensembl_homology"](gene_id=GNAO1_GENE_ID, homology_type="orthologues", max_homologies=400)
    for sp, label in SPECIES.items():
        hits = [h for h in orth["homologies"] if h["species"] == sp]
        if not hits:
            continue
        pid = ([h for h in hits if h["type"] == "ortholog_one2one"] or hits)[0]["protein_id"]
        r = ns["ensembl_sequence"](stable_id=pid, seq_type="protein")
        if r["found"]:
            seqs[label] = {"seq": r["seq"], "kind": "ortholog", "id": pid}

    para = ns["ensembl_homology"](gene_id=GNAO1_GENE_ID, homology_type="paralogues", max_homologies=100)
    for h in para["homologies"]:
        r = ns["ensembl_sequence"](stable_id=h["protein_id"], seq_type="protein")
        if not r["found"]:
            continue
        sym = (ns["ensembl_lookup"](h["id"]).get("record") or {}).get("display_name", h["id"])
        seqs[f"{sym} (paralogue)"] = {"seq": r["seq"], "kind": "paralog", "id": h["protein_id"]}
    return seqs


def anchor_to_human(human: str, other: str) -> str:
    """Residue of `other` aligned to each human position; '-' where gapped or uncovered."""
    from Bio import Align
    from Bio.Align import substitution_matrices
    aligner = Align.PairwiseAligner(mode="global")
    aligner.substitution_matrix = substitution_matrices.load("BLOSUM62")
    aligner.open_gap_score, aligner.extend_gap_score = -11, -1
    aln = aligner.align(human, other)[0]
    out = ["-"] * len(human)
    for (h0, h1), (o0, o1) in zip(aln.aligned[0], aln.aligned[1]):
        for k in range(h1 - h0):
            out[h0 + k] = other[o0 + k]
    return "".join(out)


def conservation_table(seqs: dict, hotspot_residues: set[int]) -> pd.DataFrame:
    """Per human residue: how many orthologues and paralogues cover it, and match it."""
    human = seqs["Human (Gao)"]["seq"]
    L = len(human)
    aligned = {k: {"aligned": anchor_to_human(human, v["seq"]), "kind": v["kind"]}
               for k, v in seqs.items() if v["kind"] != "self"}

    def profile(kind):
        cov, ident = np.zeros(L, int), np.zeros(L, int)
        for v in aligned.values():
            if v["kind"] != kind:
                continue
            for i, c in enumerate(v["aligned"]):
                if c != "-":
                    cov[i] += 1
                    ident[i] += (c == human[i])
        return cov, ident

    ocov, oid = profile("ortholog")
    pcov, pid = profile("paralog")
    df = pd.DataFrame({
        "residue": np.arange(1, L + 1), "human_aa": list(human),
        "ortho_n": ocov, "ortho_identical": oid,
        "ortho_frac": np.where(ocov > 0, oid / np.maximum(ocov, 1), np.nan),
        "para_n": pcov, "para_identical": pid,
        "para_frac": np.where(pcov > 0, pid / np.maximum(pcov, 1), np.nan),
    })
    df["hotspot"] = df.residue.isin(hotspot_residues)
    df["invariant_ortho"] = df.ortho_frac == 1.0
    df.attrs["alignment"] = {k: v["aligned"] for k, v in aligned.items()}
    return df


def hotspot_enrichment(df: pd.DataFrame) -> dict:
    """Are variant-carrying residues more conserved than the rest of the protein?"""
    from scipy.stats import fisher_exact, mannwhitneyu
    h, nh = df[df.hotspot], df[~df.hotspot]
    table = [[int(h.invariant_ortho.sum()), int((~h.invariant_ortho).sum())],
             [int(nh.invariant_ortho.sum()), int((~nh.invariant_ortho).sum())]]
    odds, p_fisher = fisher_exact(table, alternative="greater")
    _, p_mw = mannwhitneyu(h.para_frac.dropna(), nh.para_frac.dropna(), alternative="greater")
    return {"table": table, "odds_ratio": odds, "p_invariant_fisher": p_fisher,
            "p_paralogue_identity_mannwhitney": p_mw,
            "hotspot_invariant_frac": float(h.invariant_ortho.mean()),
            "other_invariant_frac": float(nh.invariant_ortho.mean())}


if __name__ == "__main__":
    ns = load_ensembl_calls()
    seqs = fetch_sequences(ns)
    hot = set(pd.read_csv("data/tables/gnao1_hotspot_residues.csv").iloc[:, 0].astype(int))
    df = conservation_table(seqs, hot)
    df.to_csv("gnao1_conservation.csv", index=False)
    print(f"position 203: {df.loc[202, 'ortho_identical']}/{df.loc[202, 'ortho_n']} orthologues, "
          f"{df.loc[202, 'para_identical']}/{df.loc[202, 'para_n']} paralogues identical")
    for k, v in hotspot_enrichment(df).items():
        print(f"  {k}: {v}")
