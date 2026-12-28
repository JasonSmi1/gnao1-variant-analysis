# Three routes, none dominant

The routes table originally asked one question: *can an editor reach this variant?* That has a
clean answer and a misleading one. Base editing reaches 34 of the 76 pathogenic missense
variants — but reaches only **24** cleanly. The other ten carry a damaging bystander base inside
the editing window:

`S47N · D151N · R209H · L228P · Y231C · E237K · D238G · E246K · E246G · D328G`

## Why the original assignment was incomplete

Prime editing was only ever designed for the 42 transversions, because those are the ones base
editing physically cannot reach. The ten messy transitions were never given a prime-editing
alternative — not because none exists, but because the route-assignment question never asked.

pegRNAs have now been designed and simulation-verified for all ten. Every flap restores the
reference across its full span, eliminating the bystander structurally rather than mitigating
it: for `c.736G>A` the flap spans c.724–c.749 and writes reference at c.737 — the exact base
whose co-editing produces E246G.

## Scored against published design rules

A pooled screen of ~12,000 barcoded pegRNAs ([Patterson et al. 2026](https://doi.org/10.1080/13816810.2025.2576786),
PMID 41208252) gives five PE2 design parameters: edit within 5 nt of the nick, PBS ≥12 nt,
RTT ≥14 nt, no initial templating cytosine, and ≥5 nt of homology remaining after the edit to
limit pegRNA auto-inhibition.

Its Discussion identifies **edit-to-nick distance as the most significant determinant** of
prime-editing efficiency across individual and pooled datasets, regardless of cell line or edit
type. Two caveats belong with that citation: it is demonstrated *in their retinal-disease
oligopool*, not established as universal, and their ≤5 nt optimum contradicts Kim et al., who
found +1 to +14 "largely unremarkable" for 1-bp substitutions — a discrepancy the authors
attribute to sequence context and repair differences in the oligopool design. Cite it as
*"Patterson et al. identify edit-to-nick distance as the most significant determinant in their
pooled retinal-disease screen."*

The first set of designs failed badly: **none met all four headline criteria**. E246K sat 25 nt
from its nick, five times the recommended maximum. The cause was the search objective — the
designer preferred a strict NGG PAM when the evidence makes edit-to-nick geometry the binding
constraint. Re-optimised against the criteria:

| | first pass | re-optimised |
|---|---|---|
| all four headline criteria | 0 of 10 | **8 of 10** |
| geometry (edit ≤5 nt from nick) | 3 of 10 | **9 of 10** |
| median edit-to-nick | 8 nt | **2 nt** |
| RTT | median 20 nt | **14–19 nt, median 15** |
| PBS ≥12 nt | 4 of 10 | **10 of 10** |
| post-edit homology ≥5 nt | 10 of 10 (13 nt) | 10 of 10 (13 nt) |
| **all five** | 0 of 10 | **8 of 10** |
| PAM required | NGG (10) | **NG (10)** |

The two that still fall short fail one criterion each: **S47N** on geometry (nick 6 nt, no closer
PAM) and **D238G** on the initial templating cytosine. **E246K is compliant on all five**: nick
2 nt, PBS 12 nt, RTT 15 nt, no initial C, 13 nt post-edit homology.

## But the trade-off relocates

Every re-optimised design requires the relaxed **NG** PAM; none works on standard SpCas9. This
project measured NG at **19.48%** of genomic positions against **4.94%** for NGG. That is a ratio
of PAM-site frequencies, not of off-target activity — real risk also depends on mismatch
tolerance, guide complexity and the repair environment — but as a conservative proxy it points
one way, and compounds SpCas9-NG's lower intrinsic activity.

| Route | Geometry | PAM | Bystander | Delivery |
|---|---|---|---|---|
| **Base editing, NGG** | n/a | High (NGG) | Known pathogenic E246G; severity vs E246K unknown | Lowest — two components |
| **Prime editing, NGG** | Fails (E246K 25 nt, R209H 19 nt) | High (NGG) | Eliminated | High — three components |
| **Prime editing, NG** | 8 of 10 compliant on all five | Low (~3.9× larger PAM-accessible space) | Eliminated | High — three components |

The middle row is superseded by the third unless the ≤5 nt rule fails in this sequence context —
which, given the Kim et al. discrepancy, is not impossible but is not supported either. The live
comparison is **dirty-but-short base editing versus clean-but-promiscuous prime editing.**

## The ten are not a uniform risk class

Cohort severity data exist for three of them, and they differ sharply:

| Variant | Mean severity | n | Range | Phenotype note |
|---|---|---|---|---|
| E246K | 8.38 | 2 | 8–8.75 | dyskinetic crises most frequent; head control and ambulation typically absent |
| E237K | 6.77 | 5 | 6–8.5 | prominent hyperkinetic features; epilepsy absent |
| **R209H** | **3.5** | 2 | 2.5–4.5 | movement disorder *without* epilepsy — second-mildest recurrent variant in the cohort |

From [Domínguez-Carral et al. 2026, *Annals of Neurology*](https://doi.org/10.1002/ana.78213)
(PMID 41992961), 66 individuals, 4-year follow-up. For comparison, G203R is 8.2 (n = 11,
range 1.25–13).

**R209H has the worst base-editing geometry of the ten and the mildest clinical phenotype of the
recurrent set.** Whatever the risk calculus is for E246K, it is not the same calculus for R209H,
and a single route recommendation across all ten would obscure that.

## The pivot: how bad is the bystander?

Co-editing at `c.736G>A` produces **E246G**, pathogenic in ClinVar (`c.737A>G`, variation ID
427730; RCV000490634 is a submission accession for the same allele). Codon 246 is a four-variant
hotspot — E246K, E246Q, E246G and E246V are all pathogenic or likely pathogenic.

**E246G is not an uncharacterised allele.** Its 0-star ClinVar rating reflects the absence of
applied assertion criteria, not absent evidence. [Momplaisir et al. 2025, *J Biol Chem*](https://doi.org/10.1016/j.jbc.2025.110446)
(PMID 40615045, University of Michigan) identify Rap1GAP1a as a Gαo-GTP effector and report that
hotspot mutations **G203E, R209H/C and E246G** disrupt its binding to Gαo, and were ineffective
at increasing Rap1GAP1a activity at the plasma membrane. R209H is singled out as showing
near-normal GPCR coupling and Gβγ dissociation while eliminating Rap1GAP1a binding.

> **A limit on that evidence.** The variants functionally tested in that paper are G203E, R209H,
> E246G, N242T and A221D, with Q205L as a constitutively-active control. **E246K was not tested.**
> It is therefore *not* established that E246K and E246G are equivalent on the Rap1GAP1a axis —
> the bystander product is, on this axis, the better-characterised of the two. The two variants
> are characterised on *different axes*: E246K for dominant-negative impairment of Gβγ
> dissociation, E246G for loss of Rap1GAP1a binding. The swap cannot be described as
> equivalent-for-equivalent in either direction.

Three of this project's 76 variants have functional data in that paper: **E246G, R209H and
A221D** (c.662C>A, likely pathogenic).

## The clinical datum exists for one allele and not the other

**E246G appears nowhere in the Domínguez-Carral cohort** — zero mentions in the full text. A
severity score exists for the starting allele and not for the bystander product. The comparison
the editing decision requires has not been made, and this is the study that would have made it.

**A statistical caveat that constrains all of it.** These means rest on n = 2 for E246K and
R209H. G203R, the best-sampled at n = 11, spans **1.25 to 13** — nearly the full scale.
Intra-genotype variability that wide means a two-patient mean cannot support fine comparisons,
and the apparent closeness of E246K (8.38) to G203R (8.2) carries almost no information. The
genotype signal is real at cohort level (p < 0.001); the per-variant means are fragile. With
~282 individuals reported worldwide, the cohort size needed to settle an E246K-versus-E246G
comparison may not be reachable on any near-term timeline.

## The conditional conclusion

- If **E246G ≤ E246K** in severity, the bystander cost is closer to neutral in an already-diseased
  cell, and base editing keeps its advantages on delivery load and PAM strictness.
- If **E246G > E246K**, prime editing on NG gains a decisive advantage independent of PAM
  promiscuity.
- If prediction shows **NG prime editing is substantially less efficient** here, "clean but
  inefficient" may still lose to "dirty but efficient" — a low-efficiency prime editor corrects
  few alleles while a partial base edit still produces E246G in some.

The dirty route does not fail because its bystander is uncharacterised. It fails to be *clearly
safe* because its bystander is a functionally characterised pathogenic variant whose severity
relative to E246K is unmeasured — and because the single clinical CNS base-editing study's
bystander-frequency evidence has been retracted, not merely questioned (see below). The clean
route does not win outright by eliminating the bystander; it wins *conditionally*, at the cost of
NG promiscuity and payload, in a disease where the Brunori circuit data suggest where a
correction is delivered may matter as much as which chemistry delivers it.

## Open, and answerable from a keyboard

**DeepPrime** predicts pegRNA efficiency from spacer, PBS and RTT sequence, with rank-order
performance better preserved than absolute efficiency. It would rank these ten designs against
each other — it would not touch the severity question, which is a cohort problem, not a
prediction problem. Primary method: [Yu et al. 2023, *Cell*](https://doi.org/10.1016/j.cell.2023.03.034)
(PMID 37119812). Protocol chapter: [Lee & Kim 2027, *Methods Mol Biol*](https://doi.org/10.1007/978-1-0716-5667-9_3)
(PMID 43015539). Weights were not retrieved here; recorded as an unimplemented ranking step.

### A third route exists for half the ten, and it is not a way out

Five of the ten messy transitions are also ADAR-addressable: S47N, D151N, R209H, E237K and
E246K. That includes both hard cases — E246K, which needs the 38-nt first-pass template, and
R209H, the mildest phenotype of the recurrent set. On a variant count that looks like a
fourth horn to the dilemma. It is not, and the repository's own data says why.

| Variant | Exonic A in reach | Of those, damaging | Nearest damaging | Best accessibility |
|---|---|---|---|---|
| S47N | 17 | 12 | 1 nt | 0.762 |
| D151N | 12 | 11 | 1 nt | 0.690 |
| R209H | 14 | 11 | 2 nt | 0.705 |
| E237K | 12 | 10 | 1 nt | 0.708 |
| E246K | 9 | 9 | 1 nt | 0.767 |

Every one of the five has nine or more exonic adenosines within the guide's reach, nine to
twelve of them at positions where deamination would change the protein, and the nearest such
adenosine one or two nucleotides from the target. Base editing's complaint about these five
was a single bystander in a five-nucleotide window. ADAR's is an order of magnitude more
candidate sites.

**The counts are not directly comparable and should not be read as a predicted edit rate.**
An ADAR guide duplex is far longer than a base editor's window, so more adenosines in reach
is expected from geometry alone, and ADAR editing is strongly dependent on the 5′ neighbour
and on local structure — neither of which this count models. What the table supports is the
weaker and sufficient claim: *the bystander problem does not go away by switching to RNA.*
It gets a larger denominator and an unmeasured numerator.

R209H is worth a separate line. In the mature mRNA fold its target adenosine is base-paired
(p_unpaired 0.068) and only becomes accessible in the pre-mRNA (0.418, mean 0.705). So the
variant with the mildest phenotype of the recurrent set is also the one where the RNA route
depends on catching the transcript before splicing. That is a harder ask than any of the
DNA routes, for the patient group with the least to gain.

This strengthens rather than weakens the explainer's original claim that RNA editing
"reaches nobody new": it reaches nobody new, and for the five where it would have mattered
most, it does not reach them more cleanly either.
