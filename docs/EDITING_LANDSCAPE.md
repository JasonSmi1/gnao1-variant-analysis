# Where base editing and prime editing actually stand

Compiled 16 December 2026 from ClinicalTrials.gov. Every trial below is named by its registry
number so you can check it yourself.

**Read the last section before you present.** It contains a death.

---

## The one-line summary

Base editing is **well into the clinic** — one trial has reached Phase 2, with 175 participants
planned across 78 registered sites. Worth saying precisely: it began on 24 September 2026, the
175 is the planned enrolment rather than people dosed, and only 5 of those 78 sites were listed
as open when I checked.
Prime editing is **just arriving** — three trials, the first begun in October 2024.

But almost everything in both fields goes to **liver or blood**. The brain is nearly untouched,
and the one attempt that most resembles this project ended in the death of the child who
received it.

---

## Base editing

A registry search returns 81 records, but many are false matches on the word "editing" (immune
editing, AI-assisted writing, RNA-editing biomarkers). The genuine programmes I could identify:

| Trial | Target | Route | Status |
|---|---|---|---|
| **VERVE-102** `NCT07839936` | *PCSK9*, high cholesterol | in vivo LNP → liver | **Phase 2, recruiting; 175 planned, 78 registered sites (5 open)** |
| **BEAM-101** `NCT05456880` | sickle cell disease | ex vivo blood stem cells | Phase 1/2, active, 15 patients |
| **BEAM-201** `NCT05885464` | T-cell leukaemia | ex vivo CAR-T | Phase 1/2 |
| **BEAM-304** `NCT07993401` | phenylketonuria, **specific mutations** | in vivo → liver | Phase 1/2, starts Jan 2027, 86 patients |
| **LNP.UCD.ABE** `NCT07667387` | urea cycle disorders, **"variants amenable to corrective editing"** | in vivo LNP → liver | Phase 1/2, recruiting |
| **CS-121** `NCT07176923`, `NCT07371767` | *APOC3* | in vivo LNP → liver | recruiting, **includes children** |
| **CS-101** `NCT06328764` | β-thalassemia | ex vivo blood | enrolling |
| **CS-206** `NCT06565026` | sickle cell disease | ex vivo blood | recruiting |
| `NCT06959771` | CD40L-HyperIgM syndrome | ex vivo blood | **single patient**, NIAID |
| **GEN6050X** `NCT06392724` | Duchenne muscular dystrophy | IV → muscle | Early Phase 1 |
| **AAV-CHD3-R1025W** `NCT06860672` | **neurodevelopmental disorder** | **intrathecal dual-AAV → CNS** | **TERMINATED — see below** |

## Prime editing

Three trials, all from Prime Medicine, all Phase 1/2, the earliest begun October 2024.

| Trial | Target | Route | Status |
|---|---|---|---|
| **PM359** `NCT06559176` | chronic granulomatous disease (*NCF1*) | ex vivo blood stem cells | enrolling by invitation, 12 patients |
| **PM577a** `NCT07748403` | **Wilson disease, `p.H1069Q` — a single missense variant** | in vivo → liver | recruiting, 42 patients |
| **PM647a** `NCT07887347` | alpha-1 antitrypsin deficiency | in vivo LNP → liver | not yet recruiting, 54 patients |

**PM577a is the closest precedent in principle to this project**: prime editing deployed against
one named missense mutation in a monogenic disease, delivered as an LNP-formulated editor by a
single intravenous infusion.

Two differences matter, and a specialist will raise both. It goes to the liver. And Wilson disease
is autosomal **recessive** — the trial requires biallelic *ATP7B* variants with at least one
`p.H1069Q` — so correcting more alleles is simply better. GNAO1 here is a heterozygous
dominant-negative, where the wild-type allele must be left intact. The delivery problem and the
single-base-correction problem are shared; the allele-selectivity problem is ours alone.

All three prime-editing trials in existence are sponsored by one company, Prime Medicine.

---

## The pattern that matters

Sort every trial above by where the drug goes:

- **Liver** — because lipid nanoparticles injected into a vein end up there by default. It is the
  easiest organ in the body to edit.
- **Blood** — because you can take the cells out, edit them on a bench where nothing can go
  wrong invisibly, check the result, and put them back.
- **Muscle** — one trial.
- **Brain** — one trial. It is the subject of the next section.

The brain has neither advantage. You cannot remove neurons, edit them, and return them. And
most delivery vehicles do not cross the blood–brain barrier, so you must inject into the spinal
fluid and hope for distribution.

**That is why GNAO1 is hard, and it is a delivery problem, not an editing problem.**

---

## The CNS trial, and what happened

`NCT06860672` is the closest thing in the world to what this project proposes.

A child aged between 2 and 10, with **Snijders Blok–Campeau syndrome** — a neurodevelopmental
disorder caused by a *heterozygous missense mutation*, `CHD3 c.3073C>T p.(Arg1025Trp)` —
received a single **intrathecal injection of a dual-vector AAV base editor** on **19 February
2025** at Xinhua Hospital, Shanghai.

Read that design again against this project: a dominant missense variant in a neurodevelopmental
gene, corrected by base editing, with the payload split across two AAV vectors to get around the
packaging limit, delivered into the spinal fluid. That is, almost exactly, the therapy described
in this repository as the hypothetical route for GNAO1.

**The child died on 31 March 2025 — forty days after dosing — of thrombotic microangiopathy.**
The registry records the event as *"assessed as definitely related to the study drug."* The trial
was terminated.

Thrombotic microangiopathy is a known complication of high-dose AAV gene therapy, in which small
blood vessels become blocked by clots. It has caused deaths in other AAV programmes. It is one of
the field's central unsolved safety problems, and it is dose-related — the brain needs high doses
because the drug has to spread.

### What this means for this project

1. **The approach in this repository is not hypothetical.** It has been attempted in a child.
2. **The risk is not hypothetical either.** The one attempt most like it was fatal.
3. **It does not invalidate the computational work.** Picking the right base to change is a
   separate question from how to deliver the machine that changes it.
4. **It strengthens the argument for reversible approaches.** The antisense drug now in trial for
   GNAO1 (`NCT07363603`) uses no virus, makes no permanent change, and can simply be stopped. A
   year ago that looked like a limitation. Against this, it looks like a design choice.
5. **Say it in your presentation.** If you present AAV-delivered editing for a child's
   neurodevelopmental disorder without mentioning this, and someone in the room knows, the talk
   is over. If you raise it yourself, you are the person who did the reading.

### How to say it

Soberly, and once. Something like:

> The one trial that tried this exact approach — a base editor delivered by dual AAV into the
> spinal fluid of a child with a dominant missense neurodevelopmental disorder — was terminated
> when the single participant died of a drug-related complication. That is the most honest
> answer I can give to "how close is this?"

Then move on. Do not dwell, do not speculate about what went wrong, and do not use it
rhetorically. A child died.

---

**Update, December 2026.** The preclinical mouse study underpinning this trial — "In vivo base
editing of Chd3 rescues behavioural abnormalities in mice" — was retracted by *Nature* on
15 December 2026. The grounds included data inconsistencies, unresolved ethical-approval
concerns, and confirmed errors in the reported frequencies for **bystander editing at the CHD3
target site and for editing at a candidate off-target site**; the editors state they lost
confidence in the reliability of the study.

That is this project's own subject matter. The single clinical attempt at CNS base editing rested
on evidence about precisely the quantity the base-editing route here depends on, and that
evidence has been retracted, not merely questioned. It does not show that base editing is unsafe
or that bystander editing is frequent, and it is one study rather than the field. It means the
empirical basis for judging bystander risk in CNS base editing is weaker than it appeared, and
that the "dirty but short" route cannot be defended by appeal to the field's general clinical
experience.

---

## For comparison: non-editing CNS therapies

Two intrathecal programmes relevant to GNAO1 that do **not** use gene editing:

- **Tianasen (ASO-GNAO1)** `NCT07363603` — antisense oligonucleotide, enrolment criterion
  **c.607G>A**, recruiting since September 2025.
- **RC001** `NCT07675746` — an intrathecal, repeat-dosed RNA-targeted therapy for Dravet syndrome
  (*SCN1A*), recruiting, children aged 2–18. Dravet is a developmental and epileptic
  encephalopathy like GNAO1, so this is a useful comparator for route and population.

Both deliver into spinal fluid. Neither uses a virus. Both can be stopped.

---

## Where this leaves the two technologies

**Base editing** is the more mature tool and is already correcting specific point mutations in
patients — but in liver and blood. Its CNS record is one terminated trial.

**Prime editing** is roughly two years behind, more flexible, and has larger payloads — which
makes the delivery problem worse, not better, for the brain.

For a disease like GNAO1, the binding constraint on both is the same, and it is not the editor.

---

# For a specialist audience

The sections above are the clinical state of play. This part is the mechanistic framing worth
putting in front of cell biologists, who will already know what a nickase is and will be
listening for whether you know *why* the two technologies have different failure modes.

## The architectural difference, and what follows from it

**Base editors** are a deaminase fused to a Cas nickase. The deaminase is catalytically
independent of the Cas protein — it acts on whatever single-stranded DNA the R-loop exposes.
Three consequences follow directly from that architecture, and they are the three things that
matter clinically:

1. **The edit window is a property of the tether, not the targeting.** You get roughly
   protospacer positions 4–8 whether you want them or not, which is why bystander editing is
   intrinsic rather than an engineering oversight.
2. **Chemistry constrains the edit space absolutely.** Deamination of adenine gives inosine,
   read as G; deamination of cytosine gives uracil, read as T. Transversions are not inefficient
   — they are outside the reaction. In this gene that excludes **42 of 76** pathogenic variants
   before any design work begins.
3. **The deaminase does not require the guide to be active.** Guide-independent deamination of
   RNA and of genomic DNA is a real, measured liability of this class, and no sequence-based
   off-target prediction can see it. It is detected by RNA-seq in edited cells, not by
   computation.

**Prime editors** replace the deaminase with a reverse transcriptase and supply the new sequence
on the guide itself. That removes constraints 1 and 2 entirely — arbitrary substitutions, small
insertions and deletions, no window — at the cost of:

1. **A much larger payload**, which is the dominant problem for any AAV-delivered CNS
   application.
2. **Dependence on host DNA repair.** The 3' flap must be resolved and the heteroduplex
   resolved in favour of the edit. Mismatch repair opposes this, which is why PE3 adds a second
   nick and later systems suppress MMR directly.
3. **A corresponding dependence on cell state.** This is the crux for neurodevelopmental
   disease: repair pathway activity differs in post-mitotic cells, and **limited editing
   efficiency in post-mitotic neurons is named as a primary barrier** in the field's own review
   of prime editing for neuropsychiatric disorders ([Ji et al. 2026](https://doi.org/10.1002/nep3.70041)).

**The talking point:** base editing trades edit scope for simplicity and gets to the clinic
first. Prime editing trades simplicity for scope and inherits a repair-dependence that is worst
in exactly the cells a neurodevelopmental disorder needs you to reach.

## Why liver, said properly

It isn't only that LNPs traffic to hepatocytes via ApoE-mediated LDL-receptor uptake. Liver is
also forgiving in ways the CNS is not:

- **Hepatocytes divide**, so repair pathways are active and corrected alleles are retained in a
  renewing population.
- **A partial correction is often sufficient** for a secreted-protein or metabolic phenotype —
  you are restoring a flux, not a circuit.
- **The readout is a serum analyte**, measurable in days.

For GNAO1 none of that holds. Neurons are post-mitotic, the phenotype is circuit-level rather
than metabolic, and the endpoint is a seizure diary over months.

## What the GNAO1 analysis in this repository adds

Three results worth putting to this audience specifically:

**1. Allele discrimination by substrate absence rather than by binding.**
The wild-type protospacer differs from the mutant at a single PAM-distal position, so
binding-based discrimination would be poor. But the wild-type editing window is `GTCGG` — it
contains no adenine. The mutation generates the only ABE substrate in the window. Discrimination
is therefore chemical rather than thermodynamic, which is a categorically stronger guarantee than
mismatch-based selectivity.

**2. The editable variants and the recurrent variants are the same set, for a shared mechanism.**
Deamination of 5-methylcytosine at CpG yields C→T, read as G→A on the opposite strand. Both are
transitions, and transitions are the complete substrate scope of base editing. In this gene
**10 of 10 CpG-derived alleles are base-editable, against 24 of 66 non-CpG alleles.** The
mutational process that drives recurrence and the enzymatic process that reverses it are the same
deamination chemistry running in opposite directions. That predicts, testably, that
CpG-dominated disease genes are disproportionately base-editable.

**3. Allele-selectivity falls out of prime editing for free in a third of cases.**
Of the 42 transversions, 13 place the variant within the protospacer and 9 within the PAM. A
PAM-disrupting variant is the strongest possible case — the enzyme cannot engage the wild-type
allele at all. And for the remaining designs the RTT encodes reference sequence, so engagement
with the wild-type allele writes back what is already there. The failure mode is a nick, not a
miscorrection.

## The honest framing for this audience

The computational question — *which base, with which enzyme, at what cost in bystanders* — is
tractable and largely solved for this gene. The barrier is delivery, and the field's one attempt
at AAV-delivered base editing into a child's CNS ended in a fatal thrombotic microangiopathy.

That is not a reason to stop. It is the reason the next serious proposal for a disease like this
should probably be **non-viral, reversible, and dose-controlled** — which, uncomfortably, points
back at oligonucleotides rather than at editing.

---

## Where the claims in this document come from

Every trial fact above was read from its ClinicalTrials.gov record and re-checked on
16 December 2026, not quoted from memory. The trial counts are what the registry returns for
prime-editing and base-editing interventions on that date; the base-editing figure of roughly a
dozen programmes is my own filtering of 81 returned records, most of which are not editing
trials, so treat it as an estimate rather than a count.

The mechanistic statements are standard for the field and are not individually cited here, with
two exceptions that carry weight in the argument and are:

- Post-mitotic neurons as a primary barrier to prime editing, together with split-AAV, LNP and
  compact-Cas approaches as the active responses to it —
  [Ji et al. 2026, *Neuroprotection*](https://doi.org/10.1002/nep3.70041), a review of prime
  editing in neuropsychiatric disorders. Record retrieved via PubMed.
- Single-base prime editing achieved throughout the mouse brain using split-intein AAV —
  [Günaydın et al. 2025, *Human Gene Therapy*](https://doi.org/10.1177/10430342251401888).

The claims about guide-independent deaminase activity on RNA and DNA, about LNP tropism to
hepatocytes, and about ApoE-mediated uptake are field background rather than results of this
project. They are well established but are stated here without citation; if you put them in a
written report, cite a primary source for each.

Everything about GNAO1 specifically — the 34/42/12 route split, the CpG finding, the
allele-discrimination result, the off-target scan — is computed in this repository and verified in
`VERIFICATION.md`.

---

# Why the post-mitotic problem falls harder on prime editing

This section was added after reading [Ji et al. 2026](https://doi.org/10.1002/nep3.70041) in
full rather than from its abstract. It is the most useful piece of mechanism I found for this
project, and it changes which variant you would choose to go after first.

## The mechanism, stated properly

"Neurons are hard to edit" is true and almost useless. The review is specific, and the specifics
matter:

**Dividing cells copy their DNA, and the repair machinery that runs alongside replication is good
at taking a supplied template and incorporating it.** That is the process a prime editor is
leaning on when it writes a new 3' flap and needs the cell to resolve the heteroduplex in favour
of the edit.

**Mature neurons are post-mitotic and run no such process.** They depend instead on maintenance
repair — base excision repair, mismatch repair, flap processing — pathways evolved to restore
what was already there, not to accept sequence that has been written in. Compounding it, the
chromatin of a mature neuron is more compact, which restricts access of the pegRNA and reverse
transcriptase to the target locus in the first place.

So there are two independent penalties: the cell is less willing to keep the edit, and the
machinery has more trouble reaching the site.

## The asymmetry nobody spelled out

Put a base editor and a prime editor side by side against that mechanism:

| | Base editor | Prime editor |
|---|---|---|
| Chemistry at the target | deaminates a base that is already present | reverse-transcribes new sequence from a template |
| Does the cell have to **incorporate a template**? | no | **yes** |
| What resolves the intermediate | nick-directed repair of a mismatched base pair | flap equilibration, 5' flap excision, ligation, then heteroduplex resolution |
| Exposure to the post-mitotic penalty | lower | **higher** |
| Payload | ~5.2 kb | larger still |

A base editor creates a mismatched base pair and lets nick-directed repair resolve it — a
maintenance operation, which is exactly what a neuron is good at. A prime editor asks the neuron
to perform an integration step that its repair repertoire is poorly suited to.

**For this project that means the 34 base-editable variants are the favourable set in neurons for
a reason entirely separate from payload size** — and `c.607G>A` sits in that set.

State it carefully. This is a mechanistic expectation derived from how the two tools work,
supported by the review's own account of neuronal repair. It is not a measured comparison, and no
one has published a head-to-head in this gene or this cell type. It belongs in a presentation as
a prediction with a stated basis, not as a result.

It is, however, a prediction that would change a decision — which is the useful kind.

## Two things that cut the other way

Honesty requires both:

- **It has been done.** The review reports efficient editing of post-mitotic neurons in adult
  mouse brain following local delivery of engineered ribonucleoprotein complexes. The penalty is
  a penalty, not a prohibition.
- **The review places GNAO1's disease class in the favourable category.** It identifies monogenic,
  high-penetrance disorders driven by single-nucleotide substitutions or short indels as the
  realistic near-term targets, on the grounds that partial restoration of function can still
  deliver meaningful benefit. GNAO1 encephalopathy is a precise fit, and the dominant-negative
  mechanism is what makes partial correction worth something: every corrected neuron stops
  producing the interfering protein.

## What the review proposes doing about it

Worth knowing, because these are the levers a specialist audience will ask about:

- **Transient modulation of DNA repair** — small-molecule enhancers or auxiliary repair factors to
  raise template incorporation without disturbing neuronal homeostasis.
- **Engineered editors and guides** — optimised reverse transcriptases and engineered pegRNAs
  (epegRNAs) carrying stabilising 3' motifs.
- **Cell-type-restricted promoters**, to confine editing to the population that needs it — which
  matters here, since GNAO1 is expressed across neurons, astrocytes and oligodendrocytes.
- **Delivery** — compact editor configurations, CNS-tropic capsids, and non-viral carriers
  including lipid nanoparticles and engineered extracellular vesicles, which allow transient and
  repeatable dosing. The review also names glutathione-responsive silica nanocapsules as an
  emerging route across the blood-brain barrier.

## The prime-editing-specific safety liabilities

A base editor's characteristic off-target risk is guide-independent deamination of RNA and DNA. A
prime editor's are different and worth naming separately: low-frequency off-target edits,
byproducts derived from the pegRNA itself, events arising from the reverse transcription step,
and immune responses to the editor components. The review calls for genome-wide and
transcriptome-wide profiling plus long-term functional assessment in CNS models before clinical
use — none of which this project has done, and none of which computation can substitute for.

## One criticism of the review

Its closing section projects prime editing onto autism, schizophrenia and neurodegenerative
disease. Those are not monogenic high-penetrance single-nucleotide disorders, and the review's own
reasoning earlier in the paper argues against them as near-term targets. A careful reader should
take the mechanism and the barrier analysis seriously and treat the final paragraph as
aspiration. If you cite this paper in your report, cite it for the repair-pathway argument.
