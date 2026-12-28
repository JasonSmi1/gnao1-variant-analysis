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
neurodevelopment has happened. Mouse rescues at R209H and C215Y are encouraging, but they are mice. A conditional G203R
knock-in now exists ([Brunori et al. 2026, *Movement Disorders*](https://doi.org/10.1002/mds.70276),
PMID 41902602), and its results are circuit-dependent in a way that complicates any single-target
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

**The catch:** PDB 6K41 contains no nucleotide. The GTP this motif exists to sense is absent.

**How to answer it:** superpose a nucleotide-bound relative onto 6K41 chain A and measure where
the phosphates fall relative to position 203. Gαi1 is identical to Gαo across `FDVGGQRSERKK`
(residues 200–211), so superposition over the motif is sound.

**What either answer means:** if the nucleotide fills the pocket, the steric explanation is
rescued and my measurement was an artifact of an empty site. If it doesn't, the charge
hypothesis strengthens. **Both outcomes are publishable in a student report.**

### 2. Where does an arginine side chain at 203 actually point?

I could only place a virtual starting point. A real rotamer, minimised, shows whether the
guanidinium group reaches Lys46 (3.69 Å from the start point) or swings into open solvent.
If the two positive groups end up within ~4 Å, that is electrostatic repulsion in the active
site. **The direct test of the replacement hypothesis.**

### 3. Does switch II move differently in the mutant?

Switch II (residues 201–219) is the segment that changes shape when the switch flips. Comparing
its motion between wild-type and mutant over a short simulation is exactly what MD is for.

### 4. Is Gly204 broken the same way as Gly203?

`DVGG` has **two** glycines. Both carry pathogenic variants. Gly204 sits in a *more* crowded
spot (20 atoms within 6 Å, against 14). Nobody in this project asked whether they fail by the
same mechanism.

### 5. Does the Arg209–Glu246 salt bridge close when the nucleotide binds?

In 6K41 they are 8.3 Å apart — too far to be bonded, in a nucleotide-free structure. Both are
mutation hotspots. Does the bridge form in the bound state?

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
