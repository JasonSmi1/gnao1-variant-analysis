#!/usr/bin/env python3
"""Re-derive every headline claim in this repository from source and print a pass/fail table.

Run from the repository root:

    python3 -I src/verify_all.py                 # checks that need only repo files
    python3 -I src/verify_all.py --two-bit path  # adds the genome-wide off-target re-extraction

Nothing here reads the derived prose. Each check recomputes a value from a source file
(the sequence JSONs, the ClinVar download, the coordinate file, the result tables) and
compares it with the number this repository publishes. A check that cannot run is reported
as SKIP, never as a pass.

Writes data/tables/verification_results.csv.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
from collections import Counter

import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T = os.path.join(ROOT, "data", "tables")
SEQ = os.path.join(ROOT, "data", "sequence")
COMP = str.maketrans("ACGT", "TGCA")
rc = lambda s: s.translate(COMP)[::-1]

CHECKS: list[tuple[str, str, str, str, str]] = []


def ck(section: str, claim: str, computed, expected, ok=None) -> None:
    if ok is None:
        ok = computed == expected
    CHECKS.append((section, claim, str(computed), str(expected), "PASS" if ok else "FAIL"))


def skip(section: str, claim: str, why: str) -> None:
    CHECKS.append((section, claim, "-", why, "SKIP"))


def table(name: str) -> pd.DataFrame:
    return pd.read_csv(os.path.join(T, name))


def truthy(s: pd.Series) -> pd.Series:
    return s.astype(str).str.lower().isin(["true", "1", "yes"])


# --------------------------------------------------------------------------- A. sequence
def check_sequence() -> dict:
    seqs = json.load(open(os.path.join(SEQ, "gnao1_sequences.json")))
    maps = json.load(open(os.path.join(SEQ, "gnao1_maps.json")))
    can = seqs["GNAO1-201_canonical"]
    cds, prot = can["cds"].upper(), can["prot"]
    bases = "TCAG"
    aas = "FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG"
    codon = {a + b + c: aas[i] for i, (a, b, c) in
             enumerate((x, y, z) for x in bases for y in bases for z in bases)}
    tr = "".join(codon[cds[i:i + 3]] for i in range(0, len(cds) - 2, 3)).rstrip("*")
    c2g = {int(k): v for k, v in maps["c2g"].items()}

    ck("A sequence", "CDS is 1065 nt", len(cds), 1065)
    ck("A sequence", "protein is 354 aa", len(tr), 354)
    ck("A sequence", "CDS translates to the stored protein", tr == prot, True)
    ck("A sequence", "residue 203 is glycine", tr[202], "G")
    ck("A sequence", "codon 203 reads GGA", cds[606:609], "GGA")
    ck("A sequence", "switch II DVGG sits at residues 201-204", tr[200:204], "DVGG")
    ck("A sequence", "P-loop GAGESGKST sits at residues 40-48", tr[39:48], "GAGESGKST")
    ck("A sequence", "c.607 maps to chr16:56,336,744", c2g[607], 56336744)

    genomic = open(os.path.join(SEQ, "gnao1_genomic.fa")).read().split("\n", 1)[1].replace("\n", "").upper()
    gstart = maps["gene_start"]
    ck("A sequence", "reference base at chr16:56,336,744 is G", genomic[c2g[607] - gstart], "G")
    return {"cds": cds, "prot": tr, "c2g": c2g, "genomic": genomic, "gstart": gstart}


# --------------------------------------------------------------------------- B. variants
def check_variants() -> None:
    plp = table("gnao1_plp_missense.csv")
    ck("B variants", "76 pathogenic/likely-pathogenic coding missense variants", len(plp), 76)
    ck("B variants", "every row is a missense consequence",
       set(plp.consequence.unique()) <= {"missense_variant", "missense"}, True)
    ck("B variants", "34 are transitions", int(truthy(plp.is_transition).sum()), 34)
    ck("B variants", "42 are transversions", int((~truthy(plp.is_transition)).sum()), 42)
    ck("B variants", "they hit 51 distinct residues", plp.codon.nunique(), 51)
    ck("B variants", "12 are G>A on the coding strand", int((plp.substitution == "G>A").sum()), 12)


# --------------------------------------------------------------------------- C. base editing
def check_base_editing(seq: dict) -> None:
    be = table("gnao1_base_editing_feasibility.csv")
    plp = table("gnao1_plp_missense.csv").set_index("hgvs_c")
    ed = be[be.n_valid_guides > 0]
    genomic, gstart, c2g = seq["genomic"], seq["gstart"], seq["c2g"]

    ck("C base editing", "34 variants are base-editable", len(ed), 34)
    ck("C base editing", "the base-editable set is exactly the transition set",
       set(ed.hgvs_c) == set(plp.index[truthy(plp.is_transition)]), True)

    g = ed[ed.hgvs_c == "c.607G>A"].iloc[0]
    ck("C base editing", "c.607G>A guide to order (patient-matched)",
       g.spacer_patient_allele, "GACGTCAGAGGCCAGCGATC")
    ck("C base editing", "c.607G>A reference protospacer",
       g.protospacer_reference_genome, "GACGTCGGAGGCCAGCGATC")
    ck("C base editing", "c.607G>A best nuclease is SpCas9-NG", g.best_nuclease, "SpCas9-NG")
    ck("C base editing", "c.607G>A PAM is TG", g.best_pam, "TG")
    ck("C base editing", "c.607G>A target sits at window position 7", int(g.pos_in_window), 7)
    ck("C base editing", "c.607G>A has zero bystanders", int(g.bystanders_4_8), 0)

    ref = "".join(genomic[c2g[607] - gstart - 6 + i] for i in range(20))
    ck("C base editing", "reference protospacer re-extracted from the genomic sequence",
       ref, "GACGTCGGAGGCCAGCGATC")
    ck("C base editing", "wild-type editing window is GTCGG", ref[3:8], "GTCGG")
    ck("C base editing", "wild-type window holds no editable adenine", "A" in ref[3:8], False)
    ck("C base editing", "patient window holds exactly one adenine",
       g.spacer_patient_allele[3:8].count("A"), 1)

    # every editable row: the patient spacer must differ from reference at exactly one position,
    # carry the editable base there, and agree with the stored bystander count
    diffs, tgt, bys = [], [], []
    for r in ed.itertuples():
        pat, refsp = r.spacer_patient_allele, r.protospacer_reference_genome
        diffs.append(sum(a != b for a, b in zip(pat, refsp)))
        base = "A" if r.editor_class == "ABE" else "C"
        tgt.append(pat[int(r.pos_in_window) - 1] == base)
        bys.append(pat[3:8].count(base) - (1 if 4 <= int(r.pos_in_window) <= 8 else 0)
                   == int(r.bystanders_4_8))
    ck("C base editing", "each patient spacer differs from reference at exactly 1 position",
       sorted(set(diffs)), [1])
    ck("C base editing", "the editable base is present at the stated window position (34/34)",
       sum(tgt), 34)
    ck("C base editing", "bystander counts recompute on the patient allele (34/34)", sum(bys), 34)


# --------------------------------------------------------------------------- D. CpG
def check_cpg() -> None:
    cpg = table("gnao1_cpg_analysis.csv")
    be = table("gnao1_base_editing_feasibility.csv")
    editable = set(be.loc[be.n_valid_guides > 0, "hgvs_c"])
    derived = cpg[truthy(cpg.CpG_deamination)]
    other = cpg[~cpg.index.isin(derived.index)]
    ck("D CpG", "10 variants are CpG-deamination products", len(derived), 10)
    ck("D CpG", "all 10 are base-editable", sum(h in editable for h in derived.hgvs_c), 10)
    ck("D CpG", "24 of the other 66 are base-editable",
       (sum(h in editable for h in other.hgvs_c), len(other)), (24, 66))


# --------------------------------------------------------------------------- E. routes
def check_routes() -> None:
    r = Counter(table("gnao1_therapeutic_routes.csv").route)
    ck("E routes", "routes partition all 76 variants", sum(r.values()), 76)
    ck("E routes", "no variant is unreachable",
       sum(v for k, v in r.items() if "none" in k.lower() or "unreach" in k.lower()), 0)
    ck("E routes", "42 are prime-editing-only", r.get("prime editing only"), 42)
    ck("E routes", "22 are base-editor-only", r.get("base editor only"), 22)
    ck("E routes", "12 are reachable by ADAR or a base editor",
       r.get("ADAR (RNA) or base editor"), 12)


# --------------------------------------------------------------------------- F. prime editing
def check_prime() -> None:
    peg = table("gnao1_pegrna_designs.csv")
    ck("F prime editing", "42 pegRNA designs", len(peg), 42)
    ck("F prime editing", "all 42 simulated flaps restore the reference sequence",
       int(truthy(peg.verified_restores_reference).sum()), 42)
    ck("F prime editing", "38 designs use an NGG PAM", int((peg.pam_class == "NGG").sum()), 38)
    ck("F prime editing", "all 42 have a PE3 second-nick option",
       int((peg.pe3_nick_options > 0).sum()), 42)
    in_s, in_p = truthy(peg.edit_in_spacer), truthy(peg.edit_in_pam)
    ck("F prime editing", "13 designs place the variant inside the protospacer", int(in_s.sum()), 13)
    ck("F prime editing", "9 designs place the variant inside the PAM", int(in_p.sum()), 9)
    ck("F prime editing", "22 designs are inherently allele-selective", int((in_s | in_p).sum()), 22)
    p = peg[peg.hgvs_c == "c.607G>C"].iloc[0]
    ck("F prime editing", "c.607G>C spacer (patient allele)",
       p.spacer_patient_allele, "TACAGGCTGTTTGACGTCCG")
    ck("F prime editing", "c.607G>C PBS is 13 nt", int(p.pbs_len), 13)
    ck("F prime editing", "c.607G>C RTT is 15 nt", int(p.rtt_len), 15)


# --------------------------------------------------------------------------- G. structure
def check_structure() -> None:
    gc = table("gnao1_glycine_crowding.csv")
    ck("G structure", "12 glycines analysed in the coordinate file", len(gc), 12)
    row = gc[gc.residue.astype(str).str.contains("203")].iloc[0]
    ck("G structure", "Gly203 has 14 atoms within 6 A", int(row.n_within_6), 14)
    ck("G structure", "median glycine has 21 atoms within 6 A", int(gc.n_within_6.median()), 21)
    ck("G structure", "Gly203 is the 2nd roomiest of the 12",
       int((gc.n_within_6 < row.n_within_6).sum()) + 1, 2)
    pdb = table("gnao1_pdb_entries.csv")
    ck("G structure", "91 PDB entries map to this protein", len(pdb), 91)
    ck("G structure", "90 of them are cryo-EM",
       int(pdb.method.astype(str).str.upper().str.contains("ELECTRON MICROSCOPY").sum()), 90)
    ck("G structure", "ligand lists are populated for only 3 of 91 (so pocket occupancy "
                      "is an inference for the rest)", int(pdb.ligands.notna().sum()), 3)


# --------------------------------------------------------------------------- H. conservation
def check_conservation() -> None:
    try:
        from scipy.stats import fisher_exact, mannwhitneyu
    except ImportError:
        skip("H conservation", "Fisher and Mann-Whitney statistics", "scipy not installed")
        return
    c = table("gnao1_conservation.csv")
    hs = c[truthy(c.hotspot)]
    nh = c[~c.index.isin(hs.index)]
    r203 = c[c.residue == 203].iloc[0]
    ck("H conservation", "354 residues scored", len(c), 354)
    ck("H conservation", "Gly203 identical in all 10 orthologues covering the position",
       (int(r203.ortho_identical), int(r203.ortho_n)), (10, 10))
    ck("H conservation", "Gly203 identical in all 15 paralogues",
       (int(r203.para_identical), int(r203.para_n)), (15, 15))
    ck("H conservation", "51 hotspot residues", len(hs), 51)
    inv = lambda d: round((d.ortho_identical == d.ortho_n).mean() * 100, 1)
    ck("H conservation", "hotspot residues invariant 88.2% of the time", inv(hs), 88.2)
    ck("H conservation", "other residues invariant 68.3% of the time", inv(nh), 68.3)
    a = int((hs.ortho_identical == hs.ortho_n).sum())
    cc = int((nh.ortho_identical == nh.ortho_n).sum())
    orr, p = fisher_exact([[a, len(hs) - a], [cc, len(nh) - cc]])
    ck("H conservation", "Fisher odds ratio 3.48", round(orr, 2), 3.48)
    ck("H conservation", "Fisher p = 0.0026, TWO-SIDED", f"{p:.4f}", "0.0026")
    _, pm = mannwhitneyu(hs.para_frac.dropna(), nh.para_frac.dropna(), alternative="two-sided")
    ck("H conservation", "paralogue identity 0.852 vs 0.513",
       (round(hs.para_frac.mean(), 3), round(nh.para_frac.mean(), 3)), (0.852, 0.513))
    ck("H conservation", "paralogue identity p = 2.4e-11, TWO-SIDED", f"{pm:.1e}", "2.4e-11")


# --------------------------------------------------------------------------- I. ADAR
def check_adar() -> None:
    ad = table("gnao1_adar_addressable.csv")
    be = table("gnao1_base_editing_feasibility.csv")
    acc = table("gnao1_adar_accessibility.csv")
    ck("I ADAR", "12 variants are ADAR-addressable", len(ad), 12)
    ck("I ADAR", "all of them are G>A on the coding strand", set(ad["sub"].unique()), {"G>A"})
    ck("I ADAR", "the ADAR set is a strict subset of the base-editable set",
       set(ad.hgvs_c) < set(be.loc[be.n_valid_guides > 0, "hgvs_c"]), True)
    ck("I ADAR", "c.607G>A is the least accessible of the 12 in mature mRNA",
       acc.loc[acc["mean_p_unpaired_+/-5nt"].idxmin(), "aa"], "G203R")
    ck("I ADAR", "c.607G>A is the least accessible of the 12 in pre-mRNA",
       acc.loc[acc.pre_mean_p_unpaired.idxmin(), "aa"], "G203R")
    ck("I ADAR", "G40R has the most clear design room (10 nt)",
       (acc.loc[acc.clear_room_nt.idxmax(), "aa"], int(acc.clear_room_nt.max())), ("G40R", 10))


# --------------------------------------------------------------------------- J. off-targets
def check_offtargets(two_bit: str | None) -> None:
    ot = table("gnao1_g203r_offtargets.csv")
    ck("J off-targets", "216 sites within 4 mismatches", len(ot), 216)
    d = dict(ot.mismatches.value_counts().sort_index())
    ck("J off-targets", "mismatch distribution 1/0/18/197 at 1/2/3/4",
       (d.get(1, 0), d.get(2, 0), d.get(3, 0), d.get(4, 0)), (1, 0, 18, 197))
    one = ot[ot.mismatches == 1].iloc[0]
    ck("J off-targets", "the closest match is the GNAO1 reference locus",
       (one.chrom, int(one.start_1based)), ("chr16", 56336738))
    ck("J off-targets", "that site's editing window holds no adenine",
       bool(truthy(pd.Series([one.A_in_window_4_8])).iloc[0]), False)
    cod = ot[truthy(ot.coding)]
    ck("J off-targets", "one coding site at 3 mismatches, and it is POU6F1",
       (int((cod.mismatches == 3).sum()), sorted(set(cod[cod.mismatches == 3].genes.dropna()))),
       (1, ["POU6F1"]))
    ck("J off-targets", "19 coding sites at 4 mismatches", int((cod.mismatches == 4).sum()), 19)
    paras = ("GNAI1", "GNAI2", "GNAI3", "GNAZ", "GNAT1", "GNAT2", "GNAT3", "GNAL",
             "GNAS", "GNAQ", "GNA11", "GNA12", "GNA13", "GNA14", "GNA15")
    ck("J off-targets", "no paralogue is hit within 4 mismatches",
       [g for g in ot.genes.dropna().astype(str) if any(p in g for p in paras)], [])
    for n, chance in ((3, 1.5), (4, 2.0)):
        s = ot[ot.mismatches == n]
        ck("J off-targets", f"mean PAM-proximal mismatches at {n} mm gives no positional protection",
           round(float(s.mm_pam_proximal.astype(float).mean()), 2) >= chance, True)

    if not two_bit or not os.path.exists(two_bit):
        skip("J off-targets", "all 216 protospacers re-extracted from hg38.2bit",
             "pass --two-bit /path/to/hg38.2bit")
        skip("J off-targets", "NG and NGG PAM density genome-wide",
             "pass --two-bit /path/to/hg38.2bit")
        return
    import numpy as np
    from offtarget_scan import TwoBit
    tb = TwoBit(two_bit)
    LET = np.array(list("TCAG"))
    guide = "GACGTCAGAGGCCAGCGATC"
    bad = 0
    mm_ok = 0
    for chrom, grp in ot.groupby("chrom"):
        codes = tb.codes(chrom)
        for r in grp.itertuples():
            s0 = int(r.start_1based) - 1
            blk = "".join(LET[codes[s0:s0 + 22]])
            proto = blk[:20] if r.strand == "+" else rc(blk)[2:22]
            if proto.upper() != str(r.protospacer).upper():
                bad += 1
            if sum(a != b for a, b in zip(proto, guide)) == int(r.mismatches):
                mm_ok += 1
        del codes
    ck("J off-targets", "all 216 protospacers re-extract identically from hg38.2bit", bad, 0)
    ck("J off-targets", "all 216 mismatch counts recompute against the PATIENT-matched guide",
       mm_ok, 216)

    ng = ngg = tot = 0
    for name in [c for c in tb.index if not (c.endswith("_alt") or c.endswith("_fix"))]:
        s = tb.codes(name)
        if len(s) < 3:
            continue
        b1, b2 = s[1:-1], s[2:]
        tot += len(b1)
        g1 = b1 == 3
        ng += int(g1.sum())
        ngg += int((g1 & (b2 == 3)).sum())
        del s
    ck("J off-targets", "NG PAM density is 19.48% of positions", round(100 * ng / tot, 2), 19.48)
    ck("J off-targets", "NGG PAM density is 4.94% of positions", round(100 * ngg / tot, 2), 4.94)


# --------------------------------------------------------------------------- main
def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--two-bit", default=None,
                    help="path to hg38.2bit, to re-extract the off-target sites")
    args = ap.parse_args()

    seq = check_sequence()
    check_variants()
    check_base_editing(seq)
    check_cpg()
    check_routes()
    check_prime()
    check_structure()
    check_conservation()
    check_adar()
    check_offtargets(args.two_bit)

    res = pd.DataFrame(CHECKS, columns=["section", "claim", "computed", "expected", "result"])
    res.to_csv(os.path.join(T, "verification_results.csv"), index=False)

    width = max(len(c) for c in res.claim) + 2
    last = None
    for r in res.itertuples():
        if r.section != last:
            print(f"\n{r.section}")
            last = r.section
        mark = {"PASS": "ok  ", "FAIL": "FAIL", "SKIP": "skip"}[r.result]
        print(f"  {mark} {r.claim:<{width}} {r.computed}")
        if r.result == "FAIL":
            print(f"       expected: {r.expected}")

    n_pass = int((res.result == "PASS").sum())
    n_fail = int((res.result == "FAIL").sum())
    n_skip = int((res.result == "SKIP").sum())
    print(f"\n{'=' * 72}")
    print(f"{n_pass} passed, {n_fail} failed, {n_skip} skipped, of {len(res)} checks")
    if n_skip:
        print("skipped checks are NOT passes - rerun with --two-bit to include them")
    return 1 if n_fail else 0


if __name__ == "__main__":
    raise SystemExit(main())
