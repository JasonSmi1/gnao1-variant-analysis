# The long version

The README gives the story. This gives the methods, still in plain language, for a reader who
wants to know *how* rather than just *what*.

---

## 1. Getting the ground truth right before anything else

Everything downstream depends on knowing exactly which letter of the genome corresponds to which
part of the protein. Get that wrong and every result is confidently wrong.

So the first step was not analysis — it was proving the map.

*GNAO1* sits on chromosome 16 and its coding sequence is split across **8 coding exons**
scattered over about 165,000 letters of genome. The working instructions are only 1,065 letters;
the rest is spacer that gets cut out.

I rebuilt that 1,065-letter sequence from the raw genome, translated it, and compared the
result to the protein Ensembl holds on record. **They matched exactly.** Then I checked that
residue 203 was glycine, and that converting a genome position to a sequence position and back
returned the same answer.

Only after those checks passed did anything else run. `src/gnao1_coords.py` re-runs them in
about a second.

**Why this matters:** an early version of this project asserted a coordinate from memory. It
was wrong by 16 letters. The genome had a different base there. Every coordinate in this
repository is now computed, never recalled.

## 2. Getting the variants

Disease variants come from **ClinVar**, a public database where labs deposit "we found this
change in a patient, and here is how confident we are that it causes disease."

Starting from 566 records for this gene, I kept only those that were:
- classified **Pathogenic or Likely pathogenic** (not "uncertain")
- **missense** — changing one amino acid, not deleting or truncating
- **single-letter** changes

That left **76**, affecting **51** different positions.

## 3. Asking which ones a base editor could fix

For each of the 76 I asked three questions in order:

**Is the needed change even chemically possible?** Base editors swap within a letter shape class.
42 of 76 need a swap across classes. Those are out — not hard, impossible.

**Is there somewhere for the editor to park?** The editing machinery needs a specific short
sequence nearby called a **PAM** to grip. I scanned the real genome for every possible parking
spot across **seven different versions** of the enzyme, each of which recognises a different PAM.

**What happens if it edits everything it can reach?** This is the step that is easy to skip. For
every candidate, I applied *every combination* of edits the enzyme could make inside its window
and translated the resulting protein. A guide only counts as clean if every outcome is either
the healthy protein or no change at all.

That last check is what separates `c.607G>A` from `c.736G>A`. Both are reachable. Only one is
safe.

## 4. Searching the whole genome

A guide that looks clean on its own gene can still stick somewhere else in the other 3.1 billion
letters.

The scan is conceptually simple: slide a 20-letter window along every position of both strands
of the whole genome, count mismatches against the guide, and keep anything within four plus a
valid PAM. In practice that is about 124 billion letter comparisons, so it is done with
array operations rather than loops — the whole thing takes under a minute.

**216 sites.** For verification, all 216 were later re-extracted from the genome file a second
time and their mismatch counts recomputed from scratch. All 216 matched.

**What this cannot see:** it compares letters only. Real DNA can bulge out to accommodate an
imperfect match, creating off-targets a mismatch count misses. And base editors also modify RNA
and DNA *without any guide at all*, through the enzyme domain alone, which no sequence search
can predict.

## 5. Asking evolution

If a position in a protein matters, evolution will not have let it change.

I pulled the same protein from 12 species and from all 15 of its human relatives, then aligned
each one to the human version so that every count refers to the same human position.

Position 203 is glycine in all of them.

To check that this wasn't just "the whole protein is conserved," I compared positions where
patients have mutations against the rest of the protein: **88.2% versus 68.3%** invariant. The
difference is unlikely to be chance (p = 0.0026, Fisher's exact test, two-sided).

## 6. Looking at the structure — and being wrong

Sequence tells you *that* a position matters. Structure tells you *why*.

Using a cryo-EM structure of the protein caught in the act of signalling, I measured where
everything sits. Thirteen of 22 hotspot positions fall within 8 Å of the P-loop, the part that
grips the fuel molecule. Gly203 is 4.2 Å from it.

Then I tested the explanation I had been giving, and **it failed twice** — detailed in
`CHANGELOG.md` entry 3 and shown in `figures/gnao1_site_203.png`.

The second test is worth describing because it's a good example of a control. Rather than
asking "does Gly203 look crowded?" — where you'll see whatever you expect — I measured
*every glycine in the protein* the same way and ranked them. Gly203 came out second **least**
crowded of twelve. You cannot argue with your own control.

## 7. The therapy comparison

Three different tools, three different reaches:

- **Base editing** — 34 of 76 are chemically in range, but only **24** come out with no other
  change to the protein. The other 10 carry a bystander edit.
- **Prime editing** — all 42 that base editing can't touch, **and** the 10 messy ones, so 52
  of 76. More complex machinery, far more flexible, and no bystanders by design. I designed a
  guide for every one and verified each by simulating the edit.
- **RNA editing** — 12. Doesn't touch DNA at all; recruits an enzyme you already have to fix
  the working copy instead of the master copy. Reversible, which is a safety feature. But its
  12 are a subset of base editing's 34, so it reaches nobody new — 7 of the 12 sit in the
  clean 24 and 5 in the messy 10, and at those 5 its own candidate-bystander burden is larger,
  not smaller. See `ROUTE_TRADEOFFS.md`.

## 8. What "verified" means here, and what it doesn't

`VERIFICATION.md` re-derives 78 numerical claims from source files. All pass.

That proves the numbers are internally consistent and correctly computed. It proves nothing
about whether the biology is right. **Three claims in this project were wrong in ways no
consistency check could catch**, and all three were found by testing them against independent
evidence instead.

That distinction — between checking your arithmetic and checking your claim — is the single
most useful thing in this repository.
