# Can any side chain sit at position 203?

Measured 28 December 2026. Reproduce with `python src/rotamer_scan_203.py`.
Structure: `structures/1GIA.cif` (Gαi1 + GTPγS + Mg²⁺). Residue 202 of Gαi1 is the
Gαo Gly203 equivalent — see [`POSITION_203_NUCLEOTIDE.md`](POSITION_203_NUCLEOTIDE.md)
for the mapping.

This closes `OPEN_QUESTIONS.md` Part 2 questions 2 and 4.

## Method and its calibration

Every arginine rotamer on a 30° grid in χ1–χ4, and χ5 over 180° (the guanidinium is
two-fold symmetric): **124,416 conformations**. Side chains are built by NeRF from
bond lengths and angles averaged over the 14 complete arginines in this structure,
not from memory. Rebuilding each of those arginines from its own internal geometry
reproduces it to 0.04–0.47 Å.

A contact counts as a clash below 3.10 Å, relaxed to 2.60 Å where a side-chain
nitrogen meets an N or O and could hydrogen bond. **Calibration: no real arginine
side chain in this structure overlaps those limits by more than 0.09 Å.**

## Result

**0 of 124,416 rotamers are clash-free.** The least-clashing one still overlaps by
**0.85 Å** — about nine times the worst intrusion any real arginine here makes.

| side-chain atom | clashes in |
|---|---|
| **CB** | **100.0%** |
| CG | 100.0% |
| CD | 99.3% |
| NE | 95.3% |
| CZ | 96.6% |
| NH1 | 92.9% |
| NH2 | 93.5% |

**Cβ clashes in every rotamer, and Cβ's position does not depend on χ at all.** The
exclusion is therefore not about where an arginine points. It applies to *any*
residue other than glycine.

**The clash is with the protein, not the nucleotide.** The worst contact is Cβ
against **Thr181 O**, a backbone carbonyl, at 2.25 Å. The virtual Cβ is **4.34 Å**
from the nearest nucleotide atom — no nucleotide clash at all. Residue 202 sits in
switch II; Thr181 sits in switch I. What excludes a side chain is how the two
switches pack in the active conformation.

## Position 203 is crowded, but not exceptional

Virtual Cβ overlap for every glycine in the chain (positive = clash):

| Gαi1 | = Gαo | overlap (Å) | nearest contact |
|---|---|---|---|
| Gly135 | 136 | 1.06 | ASP94 O |
| Gly96 | 96 | 0.97 | SER134 OG |
| Gly45 | 45 | 0.94 | ASN269 ND2 |
| **Gly202** | **203** | **0.85** | THR181 O |
| Gly203 | 204 | 0.85 | GLY40 O |
| Gly40 | 40 | 0.66 | CYS224 O |
| Gly42 | 42 | 0.49 | GLN204 CG |
| Gly292 | 293 | 0.45 | TYR290 OH |
| Gly60 | 60 | 0.25 | GLN171 OE1 |
| Gly125 | 126 | −0.20 | ARG129 NH1 |
| Gly89 | 89 | −0.31 | ARG86 O |
| Gly117 | 117 | −0.53 | ALA71 CB |
| Gly217 | 218 | −0.82 | GLU216 CG |
| Gly112 | 112 | −1.27 | GLU115 OE2 |
| Gly183 | 184 | −1.68 | THR182 CB |

**Gly203 ranks fourth of fifteen.** Nine of the fifteen cannot take a Cβ either.
Three glycines are more constrained than this one.

## What this answers

**Question 2 — where does an arginine at 203 point?** Nowhere. In the active
conformation held rigid, no rotamer fits, so the backbone must deform to
accommodate any side chain. The charge hypothesis — that the guanidinium meets
Lys46 or Arg206 and repels them — **cannot be tested in a rigid model**, because no
sterically allowed conformation exists to measure a distance from. That is not a
negative result for the hypothesis; it means a different method is needed.

**Question 4 — is Gly204 broken the same way as Gly203?** By this measure, yes,
and to the same degree: both overlap by 0.85 Å, Gly203 against Thr181 O and
Gly204 against Gly40 O. Different partners, identical severity.

## What this does not show

- **The backbone was held rigid.** A real G203R relaxes. The finding is that the
  *active conformation* cannot host a side chain here, not that the protein cannot
  fold with one. That the mutation may act by preventing switch II from reaching
  the active conformation is an inference, not a measurement.
- **The steric argument no longer singles out 203.** It excludes side chains there,
  but it excludes them at eight other glycines too. Whatever makes 203 the recurrent
  pathogenic hotspot is not captured by crowding alone — CpG recurrence,
  conservation and effector coupling remain the better explanations.
- **Gαi1 is a proxy for Gαo**, and side-chain geometry is averaged, which carries
  roughly 0.4 Å of uncertainty at the guanidinium tip. Neither affects the Cβ
  result, which is χ-independent and placed to about 0.1 Å.
