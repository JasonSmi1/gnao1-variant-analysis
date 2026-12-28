# Findings, ranked

What to put in the 2–3 page report, in order. Rank 1 is the thing to lead with; anything below
rank 6 belongs in the repository rather than the report.

The ranking criterion is: **how much does this change what someone thinks?**

---

## Tier 1 — lead with these

### 1. The healthy copy of the gene has no editable base

The closest match to the guide anywhere in 3.1 billion letters is the patient's own **healthy**
*GNAO1* copy, one mismatch away. It will be bound. But its editing window reads `GTCGG` — no
adenine. **The mutation creates the only editable letter.**

**Why it ranks first:** every allele-specific therapy in development for this disease has to
*engineer* selectivity. Here it falls out of the chemistry. The safety argument is structural,
not statistical. Nobody has written this down for GNAO1.

*Figure: `gnao1_g203r_offtarget_profile.png`*

### 2. Recurrence and correctability have the same cause

Ten of the 76 variants sit at CpG sites and carry the signature of methylcytosine decay. **All
ten are base-editable**, against 24 of the other 66. CpG decay makes only transitions; base
editors reverse only transitions. The same chemistry, run in two directions.

**Why it ranks second:** it explains *why* the common variants are the fixable ones, rather than
just observing it. That is a mechanism, not a correlation, and it generalises to other genes.

### 3. Three things I claimed were wrong, and the data said so

The mechanism for why glycine matters at 203 failed two independent tests — then one of those
tests turned out to have been run against the wrong structure (28 December 2026; see
`POSITION_203_NUCLEOTIDE.md`). The crowding measurement came from a receptor-opened,
nucleotide-free complex missing its whole helical domain. In a nucleotide-bound Gα the backbone
at this position is in van der Waals contact with the γ-phosphate. The steric explanation is
not restored — whether an arginine clashes is still untested — but the evidence against it was
weaker than reported. The RNA-editing
proposal turned out to serve fewer patients than base editing. "No therapy has reached patients"
was false by three months.

**Why it ranks third:** a reviewer trusts a report that reports its own failures. This is also
the only part of the project that cannot be obtained by running more code.

*Figures: `gnao1_negative_results.png`, `gnao1_site_203.png`*

---

### 3b. Base editing is clean for 24, not 34

**Base editing cleanly solves 24 variants, not 34.** Ten of the 34 carry a damaging bystander in
the editing window; for c.736G>A the product E246G is itself pathogenic with published functional
evidence (loss of Rap1GAP1a binding). pegRNAs now exist for all ten and are verified in
simulation. **Eight of the ten comply on all five published design parameters**; S47N fails the
geometry criterion (nick 6 nt, no closer PAM) and D238G fails the initial-templating-cytosine
criterion. All ten require an NG PAM. The trade-off relocates from bystander risk to nuclease
promiscuity; it does not resolve. See `docs/ROUTE_TRADEOFFS.md`.

## Tier 2 — strong supporting results

### 4. Evolution has never permitted a change at position 203

Glycine in 10 of 10 covering orthologues — human to fruit fly to nematode — and in all 15 human
paralogues. Variant-carrying residues are invariant 88.2% of the time against 68.3% elsewhere
(Fisher OR 3.48, p = 0.0026, two-sided).

**Why:** independent evidence pointing the same way as the structural analysis, and the most
visually convincing figure in the project.

*Figure: `gnao1_conservation.png`*

### 5. Every pathogenic variant has a route, but not the same one

34 reachable by base editing, 42 by prime editing, 0 unreachable. All 42 pegRNA designs built
and verified by simulation.

**Why:** completes the picture. Also contains the single best teaching example in the project —
`c.607G>A` and `c.607G>C` produce the **same amino acid change in the same child** and need
**completely different tools**.

*Figure: `gnao1_routes.png`*

### 6. The variant and its guide

c.607G>A, chr16:56,336,744. SpCas9-NG, PAM `TG`, guide `5'-GACGTCAGAGGCCAGCGATC-3'`, target at
position 7, zero bystanders. Plain SpCas9 does not work — no NGG in range.

**Why it ranks here and not higher:** it is the project's deliverable, but it is a design, not a
discovery. The surprising things are above it.

---

## Tier 3 — repository, not report

7. Structural measurements: 13 of 22 hotspot residues within 8 Å of the P-loop; Gly203 4.2 Å from it.
8. The off-target list itself (216 sites, annotated).
9. The ADAR accessibility ranking across all 12 addressable variants.
10. The pre-mRNA bystander analysis and branch-point risk flags.
11. The full pegRNA design table.

---

## What's next for this research

In the order a next student should take them.

**1. Let the backbone relax at 203.** The rigid-backbone work is done
(`POSITION_203_NUCLEOTIDE.md`, `ROTAMER_SCAN_203.md`): no arginine rotamer fits, Cβ collides
with Thr181's backbone carbonyl in 100% of conformations, and the nucleotide is not what
excludes it. What that cannot say is how the protein accommodates the substitution in reality,
or whether the charge hypothesis holds — both need a relaxed backbone, which means
minimisation or MD. This is the first thing that genuinely requires a GPU. See
`private/YASARA_AND_BLAST_GUIDE.md`.

**2. Measure ADAR2 in the specific neurons that matter.** Tissue-level data says it's present
throughout the brain; that is not the same as saying it's present in the neurons driving the
seizures. Needs a single-cell atlas query, not a summary database.

**3. Genome-wide off-target screen for the best pegRNAs.** This project screened only the base
editor's guide. The 42 prime-editing designs have had no such screen.

**4. Does the same CpG logic hold in other dominant neurodevelopmental genes?** If recurrence
and editability share a cause in GNAO1, they should elsewhere. This is a one-week analysis
across a panel of genes, and would turn a single-gene observation into a general one.

**5. Anything in a cell.** Everything in this repository is prediction. The first real
experiment outweighs all of it.
