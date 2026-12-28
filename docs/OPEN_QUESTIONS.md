# Open questions

Three kinds: things nobody knows, things **your** YASARA model could settle, and hypotheticals
worth leaving on the table.

---

## Part 1 — Open in the field

**Is the mechanism dominant-negative, gain-of-function, or variant-specific?**
The trial record for Tianasen calls c.607G>A gain-of-function; much of the literature describes
the mechanism as dominant-negative. For *this* variant it may not matter — both imply silencing
the mutant copy. For variants that are genuinely loss-of-function, silencing would make things
worse, and the field has not resolved this per variant.

**Does correcting the gene after infancy help?**
The disease presents in the first months of life. By diagnosis, much of the affected
neurodevelopment has happened. Mouse rescues at R209H and C215Y are encouraging, but they are
mice. A conditional G203R knock-in now exists
([Brunori et al. 2026, *Movement Disorders*](https://doi.org/10.1002/mds.70276), PMID 41902602),
and its results are circuit-dependent in a way that complicates any single-target
framing: pan-neuronal expression is embryonically lethal; forebrain induction raises seizure
susceptibility with under 20% surviving past 12 weeks; striatal induction gives motor deficits
that caffeine improves — while the same dose worsens the forebrain animals. The model shows no
significant change in Gαo, Gβ1, PDE10 or DARPP-32 levels, consistent with dominant-negative and
effector-coupling mechanisms producing severe phenotypes without altered protein abundance.

The implication: where a correction is delivered may matter as much as which editing chemistry
delivers it, and expression-level biomarkers alone would not detect success.

**What fraction of neurons must be corrected?**
Unknown. Because the mechanism is dominant-negative, benefit should accumulate with each cell
fixed and unedited cells are no worse off — but nobody knows the threshold for clinical benefit.

**How much ADAR2 is in the neurons that matter?**
Tissue data says it is present throughout the brain. The Human Protein Atlas reports only the
cell types where a gene is *enhanced*, so cortical and striatal neuron levels could not be
retrieved. This gates the entire RNA-editing idea.

---

## Part 2 — Questions your YASARA model can answer

Ranked by value. Full working instructions in `private/YASARA_AND_BLAST_GUIDE.md`.

### 1. Does the nucleotide fill the space I measured as empty?

**The finding this comes from:** Gly203 has 14 atoms within 6 Å against a median of 21 — it is
the second *roomiest* glycine in the protein, which contradicts the textbook steric explanation.

**The catch, and it is worse than "no nucleotide":** 6K41 is a receptor–Go complex in the
receptor-opened, nucleotide-free state. Chain A carries no het group **and all 121 residues of
the helical domain (60–180) are unmodelled**, along with 55–59, 236–240 and 280–283 — 137
missing residues. The pocket is not merely empty; one wall of it is absent.

**Answered, 28 December 2026 — but not by the method stated here.** This section previously
said: *"superpose a nucleotide-bound relative onto 6K41 chain A … Gαi1 is identical to Gαo
across `FDVGGQRSERKK` (residues 200–211), so superposition over the motif is sound."* Both
halves are wrong.

- The motif sits at **199–210 in Gαi1**, not 200–211. Gαo→Gαi1 is **not** a uniform −1: the
  offset is 0 for 1–118, −1 for 120–312, 0 for 313–354. It covers G203, Q205, R209, E237 and
  E246 — but **not S47**, which maps 1:1.
- The superposition is not sound against 6K41 in any case. Fitted on all 173 aligned Cα pairs
  (2.58 Å RMSD) or on 141 excluding the switch regions (1.95 Å), 6K41's Gln205 lands 13.4–14.6 Å
  from the γ-phosphate against 6.05 Å measured inside Gαi1 itself. The receptor-bound switch II
  is not the active conformation, so the result describes neither state. **A tighter fit would
  only make the meaningless number more precise.**

**The answer, measured inside 1GIA alone with no superposition:** in the nucleotide-bound state,
the backbone at this position is in van der Waals contact with the γ-phosphate; a modelled Cβ
does not clash, but an Arg likely reaches it. Gly202 (= Gαo Gly203) sits 3.59 Å from the nearest
GTPγS atom, O3G, a γ-phosphate oxygen. Full method, numbers and caveats in
[`POSITION_203_NUCLEOTIDE.md`](POSITION_203_NUCLEOTIDE.md).

**What it means:** the space is not empty in the bound state, so the "second roomiest glycine"
measurement was an artifact of an empty, half-absent site. The steric explanation is not
rescued outright either — whether an arginine actually clashes is question 2 below, which is
now the cheapest open item in this repository.

### 2. Where does an arginine side chain at 203 actually point?

I could only place a virtual starting point. A real rotamer, minimised, shows whether the
guanidinium group reaches Lys46 (3.69 Å from the start point) or swings into open solvent.
If the two positive groups end up within ~4 Å, that is electrostatic repulsion in the active
site. **The direct test of the replacement hypothesis.**

**Answered, 28 December 2026 — and the answer is "nowhere".** All 124,416 arginine rotamers on
a 30° χ grid clash in the active conformation; the least-clashing overlaps by 0.85 Å against
**Thr181 O**, a protein backbone carbonyl, where no real arginine in the structure intrudes by
more than 0.09 Å. **Cβ clashes in 100% of rotamers**, and Cβ does not move with χ — so the
exclusion applies to any residue other than glycine, not to arginine in particular, and it is
the switch I / switch II packing that does the excluding, not the nucleotide (virtual Cβ is
4.34 Å from the nearest nucleotide atom).

The charge hypothesis above **cannot be tested this way**: with no sterically allowed
conformation there is no distance to Lys46 to measure. It needs a method that lets the backbone
relax. Full numbers in [`ROTAMER_SCAN_203.md`](ROTAMER_SCAN_203.md).

### 3. Does switch II move differently in the mutant?

Switch II (residues 201–219) is the segment that changes shape when the switch flips. Comparing
its motion between wild-type and mutant over a short simulation is exactly what MD is for.

### 4. Is Gly204 broken the same way as Gly203?

`DVGG` has **two** glycines. Both carry pathogenic variants. Gly204 sits in a *more* crowded
spot (20 atoms within 6 Å, against 14). Nobody in this project asked whether they fail by the
same mechanism.

**Answered, 28 December 2026 — by this measure, identically.** A virtual Cβ at either position
overlaps its surroundings by exactly 0.85 Å: Gly203 against Thr181 O, Gly204 against Gly40 O.
Different partners, same severity. Both are among the nine of fifteen glycines in the chain
that cannot take a Cβ at all. See [`ROTAMER_SCAN_203.md`](ROTAMER_SCAN_203.md).

### 5. Does the Arg209–Glu246 salt bridge close when the nucleotide binds?

In 6K41 they are 8.3 Å apart — too far to be bonded, in a nucleotide-free structure. Both are
mutation hotspots. Does the bridge form in the bound state?

**Caveat added 28 December 2026.** Arg209 lies inside switch II (201–219), so that 8.3 Å was
measured in the same receptor-opened conformation that invalidated question 1's superposition.
Treat it as a number from a non-active state, not as the resting geometry of the salt bridge.

---

## Part 3 — Hypotheticals left on the table

Speculative, in rough order of plausibility. None has been tested; all are stated as ideas.

**A self-limiting RNA guide.** An ADAR guide must pair with the *mutant* sequence to bind. Once
editing succeeds, that position becomes a G and no longer matches — so the therapy progressively
loses grip on the transcripts it has already fixed. A negative feedback loop obtained free from
the chemistry rather than engineered.

**Putting the guide's footprint into the intron on purpose.** ADAR works on unspliced pre-mRNA,
and intronic edits are spliced away. Positioning a guide so its reach falls into intron rather
than neighbouring exon converts dangerous bystanders into harmless ones. **Caveat:** the branch
point adenosine lives in that region and is required for splicing — two of the twelve variants
have one within reach, flagged in `gnao1_adar_premrna_bystanders.csv`.

**Prime editing is inherently safe on the healthy allele.** The template encodes reference
sequence, so acting on a healthy copy writes back what is already there. It still makes a nick,
which carries a small indel risk — but it cannot write the wrong sequence.

**Target G40R instead of G203R for an RNA approach.** G40R has the most design room of the twelve
(10 nt vs 5) and better accessibility. It is also the most mutated residue in the gene by ClinVar
allele count. If an RNA-editing programme were started for GNAO1 today, the analysis here says
start there.

**Treat the CpG finding as a selection rule for other genes.** If recurrence and editability
share a chemical cause in GNAO1, the same should hold across dominant neurodevelopmental
disorders. That predicts which genes are disproportionately base-editable before anyone designs
a single guide.

---

## What would falsify the main claims

Stated plainly, because a claim that nothing could disprove is not a scientific claim.

| Claim | What would kill it |
|---|---|
| The healthy allele is safe from the editor | detecting edits at the wild-type allele in cells — the window could be wider than the canonical 4–8 |
| Recurrence and editability share a cause | a comparable gene where common variants are transversions |
| The guide is specific | GUIDE-seq finding substantial editing at sites my mismatch-only scan missed |
| The charge hypothesis at 203 | a minimised arginine rotamer that points away from Lys46 into solvent |
