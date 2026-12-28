# Position 203 and the nucleotide

Measured 28 December 2026. Reproduce with `python src/position_203_nucleotide.py`.
Structures: `structures/6K41.cif` and `structures/1GIA.cif`
(Coleman et al. 1994, Gαi1 + GTPγS + Mg²⁺, PMID 8073283).

This closes `OPEN_QUESTIONS.md` Part 2 question 1, and corrects the method that
question proposed.

## 1. The Gαo → Gαi1 mapping is not a uniform −1

Global alignment of P09471 (Gαo, 354 aa) against P63096 (Gαi1, **354 aa**):

| Gαo | Gαi1 | offset |
|---|---|---|
| 1–118 | 1–118 | 0 |
| 120–312 | 119–311 | **−1** |
| 313–354 | 313–354 | 0 |

The −1 holds only between 120 and 312. It covers G203, Q205, R209, E237 and E246
— but **not S47**, which maps 1:1. A blanket −1 would mis-map S47N. Author
numbering equals UniProt numbering in both PDB entries. The `FDVGGQRSERKK` motif
sits at **200–211 in Gαo and 199–210 in Gαi1**.

## 2. Why 6K41 cannot carry a steric argument

`6K41` is a receptor–Go complex: receptor (chain R, ligand CZX), Gαo (A), Gβ (B),
Gγ (G), scFv (H). Chain A has no het group, and **all 121 residues of the helical
domain (60–180) are unmodelled**, along with 55–59, 236–240 and 280–283 — 137
missing residues. Modelled segments: 5–54, 183–235, 241–279, 284–354.

The pocket is not merely empty. One wall of it is absent, and the complex is in
the receptor-opened, nucleotide-free state.

Superposing a nucleotide-bound relative onto it does not repair this. Fitted on
all 173 aligned Cα pairs the RMSD is 2.58 Å; excluding switch I/II/III, 1.95 Å
over 141 pairs. In both, 6K41's Gln205 lands 13.4–14.6 Å from the γ-phosphate,
against 6.05 Å measured inside 1GIA itself. The receptor-bound switch II is not
the active conformation, so a distance read off that superposition describes
neither state. **A tighter fit would only produce a more precise meaningless
number**, which is why no better fit was attempted.

## 3. The measurement that works: inside 1GIA, no superposition

Distances in ångström to GTPγS:

| Gαi1 | = Gαo | min atom→nucleotide | Cα→Pγ | virtual Cβ→nucleotide |
|---|---|---|---|---|
| Gly202 | **Gly203** | **3.59** | 4.38 | 4.36 |
| Gln204 | Gln205 | 4.09 | 6.33 | 4.99 |
| Arg208 | Arg209 | 8.04 | 10.39 | 9.48 |

Gly202's nearest contact is **O3G, a γ-phosphate oxygen**, 3.66 Å from Cα.

**The finding, stated at the strength the data support:** in the nucleotide-bound
state, the backbone at this position is in van der Waals contact with the
γ-phosphate; a modelled Cβ does not clash, but an Arg likely reaches it.

## 4. What this changes, and what it does not

The "second roomiest glycine" measurement — 14 atoms within 6 Å against a median
of 21 — was taken in an empty, half-absent site. In the bound state the space is
occupied. So that measurement does not support the conclusion it was offered for.

This does **not** restore the steric explanation as originally stated. "An Arg
likely reaches the γ-phosphate" is not "an Arg clashes with it."

**Followed up the same day** in [`ROTAMER_SCAN_203.md`](ROTAMER_SCAN_203.md), which
changes the reading again: no arginine rotamer fits at all, but what it collides
with is **Thr181's backbone carbonyl, not the nucleotide**. A virtual Cβ sits
4.34 Å from the nearest nucleotide atom and clashes with nothing there. So the
3.59 Å backbone contact recorded above is real and the pocket is genuinely
occupied — but it is not what excludes a side chain at this position.

## Caveats

- **Gαi1 is a proxy for Gαo.** They are 72.6% identical overall and identical
  across `FDVGGQRSERKK`. The local environment is conserved; the protein is not
  the same protein.
- **1GIA is a ground state, not a transition state.** Gln204 sits 6.05 Å from Pγ
  here. Coleman et al. establish that this glutamine orients the hydrolytic water
  in the transition state rather than contacting the γ-phosphate in the ground
  state, so 6.05 Å is the expected ground-state geometry and not a failed control.
  The Gly202 contact does not depend on it.
- **The virtual Cβ uses ideal geometry.** No arginine rotamer was modelled.
- **Whether a nucleotide-bound Gαo structure exists is unresolved here.** The
  structure-search call returned zero entries for every query attempted,
  including `uniprot_accession="P09471"` and a plain text control — although
  6K41's own entity record maps chain A to P09471 at 100% coverage. The search
  was returning empty, not reporting absence. If such a structure exists it would
  remove the Gαi1 proxy entirely, and checking by hand on rcsb.org is worth doing.
