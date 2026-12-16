# Questions you will be asked

Grouped by who is asking. Answers are written the way you'd actually say them — short first,
detail only if pressed.

A principle worth holding throughout: **the strongest answer in this room is usually "I don't
know, and here's how I'd find out."** You are presenting a 1-credit computational study. Nobody
expects certainty. They are testing whether you know the difference between what you showed and
what you assumed.

---

## The ones that decide how the talk goes

### "So could this cure a child?"

**No. Nothing here has been tested in a single living cell.**

If pressed: the computational work identifies which base to change and shows the healthy copy
of the gene is chemically invisible to the editor. Getting the machinery into a child's neurons
is a separate problem, and it is the unsolved one.

### "Has anyone actually tried this in a person?"

**Yes, and you should know how it went.**

A child with a dominant missense mutation in a different neurodevelopmental gene received a
base editor by dual-AAV into the spinal fluid in February 2025. The child died forty days later
of a complication the registry records as definitely related to the drug (`NCT06860672`).

That is the closest anyone has come to this design, and it is why delivery — not editing — is
the real problem.

*Have this answer ready. If you don't raise it and someone else does, you look unprepared on
the single most important safety fact in your field.*

### "Why not just use CRISPR?"

Ordinary CRISPR cuts the DNA and lets the cell repair the break, which is unpredictable. A base
editor doesn't cut — it chemically converts one letter into another in place. For a
single-letter disease you want the precise tool, not the blunt one.

### "What's the difference between base editing and prime editing?"

A base editor swaps one letter for another, but only within a chemical class — about half the
possible changes are simply impossible for it. A prime editor carries a small template and can
write in essentially any change, but the machinery is bigger and harder to deliver.

In this gene: base editing reaches 34 of the 76 disease variants, prime editing covers the other
42. Neither reaches everything alone.

### "How close is any of this to patients?"

Base editing has reached Phase 2 — 175 participants planned — but for cholesterol, in the liver. Prime
editing has three trials, the first from October 2024, also liver and blood.

Almost all of it goes to liver, because that's where injected nanoparticles end up, or to blood,
because you can edit those cells outside the body. The brain has neither advantage.

---

## About the science

### "How do you know you picked the right variant?"

I didn't pick it — the data did. Of 76 disease-causing variants, 42 are chemically unreachable,
and of the rest this one was the only one where no combination of accidental edits produces a
different protein.

The sharper version: a clinical trial that began in September 2025 enrols patients on exactly
this variant. I selected it from a database independently, which suggests the reasoning was
sound. It doesn't mean my design works.

### "Why can't you just read the gene and find the mutation?"

Because the reference genome *is* the healthy version. There's no typo in it to find. You have
to start from mutations found in actual patients and work backwards. That reframing is the
intellectual move of the whole project.

### "What's a bystander edit?"

The editor can't aim precisely — it modifies everything eligible in a five-letter window, not
just your target. For one common variant in this gene, over-editing produces a *different*
disease-causing mutation. You'd swap one illness for another and your assay might not notice.

The variant I chose has nothing else editable in that window.

### "How do you know it won't edit somewhere else in the genome?"

I don't know — I know it's *predicted* not to. I searched all 3.1 billion letters and found 216
places the guide might stick, with nothing at all closer than three mismatches except the gene
itself.

But those are predictions. Confirming them needs lab methods called GUIDE-seq or CIRCLE-seq. And
the search only compares letters — it can't see DNA bulging to accommodate a mismatch, and it
can't see the editor acting without a guide at all.

### "Why is the healthy copy of the gene safe?"

This is my favourite result. The editor will absolutely find the healthy copy — it differs by
one letter. But the healthy copy has **no editable base** in the window. The mutation creates
the only one.

It's find-and-replace for a word the document doesn't contain. The cursor lands and nothing
happens.

### "Why are the common mutations also the fixable ones?"

Certain spots in DNA are chemically unstable and decay in one specific direction. That decay
produces only one kind of change — and a base editor reverses only that same kind. Same
chemistry, opposite directions.

Ten of the 76 variants come from that decay, and all ten are editable, against 24 of the other
66. The genome keeps manufacturing the same mutations, and the tool is built to undo exactly
that process.

---

## About the limits — invite these

### "What did you get wrong?"

Three things, and I'd rather tell you than have you find them.

I said no genetic therapy had reached patients; one had been enrolling for three months. I
presented a dramatic single-patient zinc result as strong evidence; a 13-patient trial later
found no effect on the main measure. And I had a confident structural explanation for why this
position matters that failed two tests when I actually measured it.

*Practise this answer. It is the one that separates a good talk from a memorised one.*

### "What was the structural thing you got wrong?"

I said the mutation jams a hinge. So I checked whether the backbone requires glycine there — it
doesn't — and whether there's physically no room for a side chain. There's more room than at
almost any other glycine in the protein.

What the structure actually shows is a roomy pocket that's electrically crowded: three charged
groups within 5 Å. That's a plausible mechanism, but I'm calling it a hypothesis because I just
watched one confident mechanism fail.

### "Why didn't the structure settle it?"

Because the structure has no fuel molecule in it. **All 91** structures of this protein are
caught bound to a receptor, and a receptor-bound G protein has let go of its fuel — releasing it
is what the receptor does. So the thing this part of the protein exists to sense isn't in any of
them.

One caveat I should state plainly: only 3 of those 91 records list their small molecules at all,
so for the other 88 the empty pocket is an inference from what kind of structure they are, not
something I measured. I did confirm it directly in the one structure I actually parsed.

That's precisely what my modelling work is for.

### "Isn't this all just predictions?"

Yes. Every number is computational. The verification file re-derives 78 of them from source
data, which proves the arithmetic — it proves nothing about the biology. All three things I got
wrong were wrong in ways no consistency check could catch.

### "Why does one broken copy matter more than a missing copy?"

Because the damaged protein is still made, still folds, and still occupies the machinery — it
blocks the working copy rather than simply being absent. Absence is survivable; obstruction
isn't. That asymmetry is the whole reason a treatment might work.

---

## About your methods

### "Why did you use Ensembl instead of BLAST?"

Ensembl Compara is a curated orthologue database rather than a sequence search, which is better
suited to asking whether a position is conserved. *If you've run the BLASTP:* I ran both, and
they agreed. *If you haven't:* go run it before the talk — it takes fifteen minutes and removes
this question entirely.

### "How do you know your coordinates are right?"

I rebuilt the gene's coding sequence from the raw genome, translated it, and compared it to the
reference protein. They matched exactly. That check re-runs in about a second and it's in the
repository.

I check because an early version of this work asserted a coordinate from memory and it was wrong
by 16 letters.

### "Did you do the modelling yourself?"

*Answer honestly about what you did and didn't do.* The sequence analysis, structural
measurements and editing designs are computational; the YASARA modelling and MD are my own
contribution on top of that.

---

## The hard ones

### "Why should anyone fund this when it might kill the patient?"

Because the alternative is a disease that causes severe epilepsy, movement disorders that can be
life-threatening, and profound developmental delay, with no disease-modifying treatment at all.
That's the calculation families and regulators are actually making.

It's also why the reversible approaches matter. The antisense drug in trial for this exact
variant uses no virus, makes no permanent change, and can be stopped. That's a real advantage
over editing right now.

### "Isn't this germline editing?"

No. Everything discussed here targets cells in a living child's body. Nothing is inherited by
their children. That distinction is the central ethical line in the field and it's worth stating
clearly before anyone asks.

### "Couldn't this be used to enhance people?"

The variant here causes a devastating childhood disease and the target is one specific broken
letter. The question is real for the field, but it isn't this project.

### "What would you do next with more time?"

Model the structure with the fuel molecule present — that's the question my own analysis opened
and couldn't close. Then an off-target screen for the prime-editing designs, which I only did
for the base editor.

And eventually something, anything, in a cell. The first real experiment outweighs all of this.

---

## If you genuinely don't know

Say so, then say what would answer it. Examples that are fine to use verbatim:

- *"I don't know. That would need [a specific experiment], and it's not something I could do computationally."*
- *"That's outside what I tested — I'd be guessing."*
- *"I assumed that rather than checking it. I should check it."*

The worst outcome in a talk like this isn't a gap. It's confidently filling one.

---

# For a specialist audience

The questions above assume a mixed room. In front of cell biologists and life scientists, expect
these instead. Short answers; the detail is in `docs/EDITING_LANDSCAPE.md`.

### "Which base editor architecture, and what's the deaminase?"

An adenine base editor — a TadA-derived deaminase fused to a Cas nickase. *If you want to be
precise about which ABE variant, check it before you present rather than naming one from
memory.* The architectural point that matters is that the deaminase is catalytically independent
of the Cas protein: it acts on whatever the R-loop exposes, which is why the edit window is a
property of the tether rather than of targeting.

### "How did you handle bystander editing?"

Not by counting adjacent bases — by translating them. For every candidate guide I applied every
combination of edits the enzyme could make inside the window and translated the resulting
protein. A guide only passed if every reachable outcome was wild-type or no change.

That matters here: for `c.736G>A` the adjacent adenine, if co-edited, produces `p.Glu246Gly` —
itself pathogenic in ClinVar. The variant I selected has no other adenine in positions 4–8.

### "Why SpCas9-NG rather than SpRY?"

Because there is no NGG in range, and NG was the least permissive PAM that reached the target.
SpRY reaches it too, with more options, but a more promiscuous PAM enlarges the off-target search
space. The trade-off is visible in the scan: measured across the primary assembly, the NG PAM is
satisfied at **19.48%** of positions against **4.94%** for NGG — a four-fold larger search
space. Both fall short of the naive 25% and 6.25% expected from base composition, because GG
dinucleotides are depleted in the human genome by the same CpG decay discussed elsewhere in
this project.

### "What's your off-target evidence?"

Computational only, and I'd want that stated plainly. 3.1 billion bases, both strands, ≤4
mismatches with an NG PAM: 216 sites, **nothing at 2 mismatches**, one coding site at 3.

Two things that search cannot see: DNA and RNA bulges, which can create off-targets a mismatch
count misses entirely, and guide-independent deaminase activity on RNA and genomic DNA. The
second is a known liability of this enzyme class and is only detectable by RNA-seq in edited
cells.

### "Is the mismatch distribution favourable?"

No, and I'd flag it. PAM-proximal mismatches are the protective ones. The 3-mismatch sites carry
1.50 of 3 in the PAM-proximal half against a chance expectation of 1.5. There is no positional
protection — the list is short because the guide is unusual, not because the near-misses sit in
forgiving places.

### "How is this allele-selective when the two alleles differ by one base?"

It isn't, at the level of binding — and that's the interesting part. Discrimination is by
substrate absence. The wild-type window reads `GTCGG`; there is no adenine for the deaminase to
act on. The mutation generates the only substrate.

That's chemical rather than thermodynamic discrimination, which is a stronger guarantee than
mismatch-based selectivity.

### "Prime editing depends on mismatch repair. How does that work in post-mitotic neurons?"

That is the central problem, and I don't think it's solved. PE3 adds a second nick to bias repair
toward the edit; later systems suppress MMR directly. Repair pathway activity differs in
post-mitotic cells, and limited efficiency in post-mitotic neurons is named as a primary barrier
in the field's own review of prime editing for neurodevelopmental disease.

### "What editing efficiency would you actually need?"

Unknown, and worth saying so. The mechanism is dominant-negative, so each corrected neuron stops
producing the interfering protein and uncorrected neurons are no worse off — benefit should
accumulate monotonically with no penalty for partial correction. But nobody has established the
threshold for clinical benefit, and in a post-mitotic population you don't get selection for
corrected cells.

### "Why not correct ex vivo, where you can verify the edit?"

Because you can't explant neurons, edit them and return them. That option is exactly why blood
disorders dominate the clinical landscape and why the CNS does not.

### "What about the immunology of redosing AAV?"

That's the problem that ended the one CNS trial. Thrombotic microangiopathy after high-dose AAV
is complement-mediated and dose-related, and CNS delivery needs high doses for distribution.
Pre-existing neutralising antibodies also exclude many patients — the terminated trial required
a titre below 1:50.

### "If delivery is the barrier, why edit at all rather than use an oligonucleotide?"

Honestly, for this disease right now, that may be the better answer. The antisense drug in trial
for this exact variant uses no virus, makes no permanent change, and can be stopped. Editing's
advantage is permanence; its disadvantage is that permanence applies to the mistakes too.

### "Your CpG claim — is that just an observation or does it predict anything?"

It predicts. If recurrence and editability share a deamination mechanism, then disease genes
whose common variants are CpG-derived should be disproportionately base-editable, and genes whose
common variants are transversions should be disproportionately not. That is testable across a
panel of dominant neurodevelopmental genes and is roughly a week of work.

### "Your structural conclusion was negative. What would change it?"

A nucleotide-bound structure. All 91 structures of this protein are receptor complexes, and
receptor binding is what empties the nucleotide pocket — so my crowding measurement was taken in
an unoccupied site. (Ligand lists are populated for only 3 of the 91, so for the rest that is an
inference from the structure type rather than a measurement.) Superposing a nucleotide-bound paralogue and re-measuring is the direct test,
and it's the modelling work I'm doing next.

---

## Sourcing

Trial facts here were read from ClinicalTrials.gov records on 16 December 2026. GNAO1 results are
computed in this repository and checked in `VERIFICATION.md`. The mechanistic answers are field
background, stated without individual citations — `docs/EDITING_LANDSCAPE.md` lists the two
exceptions that the argument actually leans on, and `docs/literature.md` holds the papers behind
the GNAO1 work. If an answer here goes into your written report, cite a primary source for it.
