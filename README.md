# GNAO1: can you fix a disease by changing one letter?

> **An undergraduate bioinformatics study**
> Student: Jason S.

> AI Agent: Claude Opus 5, DeepSeek

> This entire project was written by Claude and cross-checked by myself, mostly for fun because I have too much time. None will be attempted to be published formally.

> Research pathway: [CODE — Characterizing Our DNA Exceptions](https://www.hudsonalphacode.org/), HudsonAlpha Institute for Biotechnology

> **Everything here is a computer prediction. Nothing has been tested in a living cell.
> None of it is medical advice.**

---

## Start here

Somewhere in your sixteenth chromosome is a gene called *GNAO1*. Its working part is 1,065
letters long, and those letters spell out a protein that is one of the most abundant in your
brain.

In some children, **one** of those letters is wrong. Not a missing chunk, not a scrambled
chromosome — one letter out of 1,065. Those children have severe epilepsy, movement disorders
violent enough to be life-threatening, and profound developmental delay.

This project asked a simple question: **could you change that letter back?**

The honest short answer is "maybe, and not the way I first thought." Getting there turned up
some things worth knowing — and four places where I was confidently wrong and the data said so.
Both are in here, because a write-up containing only what worked isn't telling you the truth
about research.

**If you read one section, make it [Finding 2](#finding-2--the-healthy-copy-has-nothing-to-edit).**
It's the result I didn't expect and still find the most satisfying.

---

## The biology, in plain terms

You already know the core of this from Bio 1: **DNA → RNA → protein.** DNA is the stored recipe,
RNA is the working copy, protein is the thing that does the job.

### What the protein does

*GNAO1* makes a protein called **Gαo**. Think of it as a **self-resetting switch**.

A signal arrives at a brain cell. Gαo grabs a small fuel molecule called GTP, and that's the
switch *on*. Then — this is the clever part — Gαo chews that GTP down itself, and that's the
switch *off*. It needs nothing else to reset it. It is its own timer.

Your neurons do this constantly. It's part of how one brain cell tells another to quiet down.

### What goes wrong

In the variant this project focuses on, the 203rd building block of the protein changes from
**glycine** — the smallest amino acid there is, basically a bare joint — to **arginine**, which
is long, bulky and electrically charged.

Here's the part that matters most, and it's counterintuitive:

> **Having one broken copy is far worse than having one missing copy.**

Lose a copy of the gene outright and you get epilepsy, mild intellectual disability or learning
difficulties, and dystonia — from childhood, not late in life, and across the 16 reviewed
individuals the phenotype appears fully penetrant
([Søndergaard et al. 2026](https://doi.org/10.1002/ajmg.a.70332), PMID 43040882). Children with the
*broken* copy have devastating disease from infancy. So the damaged protein isn't merely failing
to work — it's **actively getting in the way** of the healthy copy.

If you've done any programming: a missing function is a crash — but a recoverable one. A
function that grabs a shared resource and never releases it brings the whole program down. Both
are faults; one is survivable. That is the difference here, and it is a difference of degree.

**That asymmetry is the entire reason a treatment might be possible.** Silence or repair the
broken copy and the good copy can get on with the job.

---

## The first thing I got wrong

The project started from an intuition that sounds reasonable: *read the gene's sequence carefully
enough and the bad letter will stand out.*

It can't, and the reason is worth sitting with.

**The reference genome is the healthy version.** It's the recipe that works. There is no typo in
it to find. Asking which letter is the mutation is like asking which line of working code is the
bug.

So you invert the question. You take mutations that have actually been found in sick children —
collected in a public database called **ClinVar** — and work backwards from those.

That gave **76** disease-causing single-letter changes, spread across **51** positions in the
protein.

---

## Two ways to change one letter

Classic CRISPR cuts DNA and lets the cell patch the break. That's messy and hard to control.
Two newer tools don't cut, and the difference between them runs through this whole project.

### A base editor performs a chemical reaction

A **base editor** parks at one spot and chemically converts one letter into another, in place.
Closer to erasing and retyping a single character than to cutting out a line.

It has two hard limits, and both shaped everything here.

**Limit 1 — letters come in two shapes.** A and G are the big ones (purines); C and T are the
small ones (pyrimidines). A base editor swaps big→big or small→small, never across. Swaps within
a shape are **transitions**; swaps across are **transversions**.

Of our 76 variants, **42 are transversions.** A base editor cannot touch them. Not "with
difficulty" — at all. This isn't an engineering limitation anyone will fix; it's which reaction
the enzyme runs.

**Limit 2 — it can't aim precisely.** The chemical part dangles from the targeting part and
reaches a window of about five letters. It edits **every** eligible letter in that window, not
only the one you want. Anyone who has run a careless find-and-replace knows this failure: you
meant to change one thing and changed three.

### A prime editor writes

A **prime editor** throws out the chemistry and bolts on a different machine: an enzyme that
copies RNA into DNA. The guide molecule carries a little template of what the sequence *should*
say, and the editor writes it in.

That removes both limits. Any letter to any letter. No window. Small insertions and deletions
too.

So why isn't everyone using it? Two costs:

1. **It's much bigger**, which matters enormously for getting it into a brain (see
   [What's still unknown](#whats-still-unknown)).
2. **It depends on the cell agreeing to keep the edit.** A base editor changes a letter that's
   already there. A prime editor leaves a flap of brand-new sequence that the cell has to
   process, accept and finish. The cell gets a vote.

### Why that second cost matters so much here

This is the part I'd most want a biology student to take away, because it connects cell biology
you've already met to a clinical problem.

**Neurons don't divide.** They are post-mitotic — they finished dividing before you were born.

A 2026 review of prime editing for nervous-system disorders spells out why that's a problem, and
it's more specific than "neurons are difficult." Dividing cells copy their DNA, and the repair
machinery that runs alongside copying is good at taking a template and incorporating it. Mature
neurons have no such process running. They rely instead on maintenance repair — the pathways that
patch everyday damage — which are much less suited to accepting new sequence that's been written
in. On top of that, the DNA in a mature neuron is packed more tightly, so the machinery has a
harder time reaching the target at all
([Ji et al. 2026](https://doi.org/10.1002/nep3.70041)).

Now notice the asymmetry, because nobody spelled this out to me:

| | Base editor | Prime editor |
|---|---|---|
| What it does to the DNA | converts a letter already present | writes in new sequence |
| Does the cell have to incorporate a template? | no | **yes** |
| How much of the problem is "neurons don't divide"? | less | **more** |

**So the 34 variants a base editor can reach may be the easier set in a neuron for a reason that
has nothing to do with size** — and `c.607G>A`, the variant this project converged on, is in
that set.

I want to be careful here: that's a mechanistic expectation drawn from how the two tools work,
not something this project measured, and not a comparison anyone has published for this gene.
It's a prediction. But it's a testable one, and it's the kind of argument that should shape which
variant you pick first.

The same review is also more encouraging than I expected on one point: efficient editing of
post-mitotic neurons *has* been achieved in adult mouse brain. And it names monogenic,
high-penetrance, single-letter disorders as the realistic near-term targets — which is an exact
description of GNAO1 encephalopathy.

---

## What we found

### Finding 1 — one variant is unusually clean

![Where the variants sit along the protein](figures/gnao1_variant_map.png)

*The 76 disease variants placed along the protein. They cluster — they are not scattered randomly.*

The variant **c.607G>A** (glycine 203 → arginine) has exactly **one** editable letter inside the
editing window: the target itself. Nothing else is there to hit by accident.

So every possible outcome is either "nothing happened" or "exactly the healthy sequence."
**There is no third result the chemistry can produce.**

That sounds modest. It's the whole prize. Compare **c.736G>A**, another common variant: it has a
second editable letter right next door, and editing both produces *a different disease-causing
variant*. You'd swap one illness for another and might not notice.

### Finding 2 — the healthy copy has nothing to edit

This one was a genuine surprise.

We searched **all 3.1 billion letters** of the human genome, both strands, for anywhere the guide
might stick — a find-and-replace search allowing up to four mismatches.

**216 places turned up.** And the single closest match anywhere in the genome is the patient's own
**healthy** copy of *GNAO1*, which differs by exactly one letter.

So the editor will absolutely find the healthy copy. But the healthy copy's window reads `GTCGG`
— and there is **no A in it** for the editor to act on.

> The mutation creates the only editable letter. The healthy copy is safe not because the editor
> can't find it, but because there's nothing there to change.

It's a find-and-replace for a word the document doesn't contain. The cursor lands; nothing
happens.

That's a stronger kind of safety than being choosy about where you bind. Binding can be fooled.
A missing substrate cannot.

![Where the off-target mismatches fall](figures/gnao1_g203r_offtarget_profile.png)

*Left: no sites at all at two mismatches — the nearest competitor is three away. Right: of the 18
closest sites, only one lies in a gene's protein-coding sequence.*

### Finding 3 — the fixable mutations are the common ones, for one shared reason

This is my favourite result in the project.

Certain spots in DNA — a C followed by a G, called a **CpG site** — carry a chemical tag that
cells use to control which genes are on. Tagged C's are unstable. Over time they decay into T.
This is the single most common source of point mutations in human disease.

That decay can **only** produce one kind of change. And a base editor can **only** reverse that
same kind of change.

They are the same chemical reaction, running in opposite directions.

So I checked all 76 variants. **Ten sit at these unstable spots, and all ten are base-editable** —
against only 24 of the other 66. Those ten are close to the list a clinician would recognise by
name.

> The mutations that keep appearing in unrelated children aren't inherited from a shared
> ancestor. The genome keeps *manufacturing* them independently, at the same chemically fragile
> spots. And the process that keeps making them is the one a base editor is built to run
> backwards.

**Recurrence and correctability have the same cause.** Not a coincidence — a structural fact about
this disease. It also makes a prediction well beyond this gene: disease genes whose common
variants arise at CpG sites should be disproportionately base-editable, and genes whose common
variants are transversions disproportionately not. That's testable in about a week.

### Finding 4 — evolution has never allowed this position to change

![Conservation across species and across the protein family](figures/gnao1_conservation.png)

*Top: how often each position is identical across other species and across the human relatives of
this protein. Bottom: the sequence around position 203 in 26 different proteins.*

I pulled the same protein from 12 species — monkey, mouse, opossum, turtle, zebrafish, salmon,
shark, **fruit fly, nematode worm** — and from all 15 of its human relatives.

**Position 203 is glycine in every one that covers it.** Ten of the twelve species sequences
reach that far (two are partial fragments), and all ten have glycine there, as do all 15 human
relatives.

The fly and worm versions are both exactly 354 amino acids long, same as ours. Across well over
half a billion years of separate evolution, nothing has successfully changed that letter.
Positions where patients have mutations are unchanged across species 88% of the time, against 68%
for the rest of the protein (p = 0.0026).

When something survives that long untouched, it's load-bearing.

### Finding 5 — every variant has *some* route, but not the same one

![Which editing tool could reach each variant](figures/gnao1_routes.png)

*Top: all 76 variants sorted by which tool could reach them. Bottom: how much working room an
RNA-editing approach would have at each of the 12 candidate sites.*

| Tool | Variants it could reach |
|---|---|
| Base editor, cleanly | **24** of 76 |
| Base editor, with a damaging bystander | 10 — prime editing reaches all ten without a bystander; 8 of the 10 meet all five published design criteria, and all ten require an NG PAM |
| Prime editor only | the other 42 |
| ADAR / RNA editing | 12 — all are G>A transitions, so all are also base-editable. Seven are in the clean 24; five (S47N, D151N, R209H, E237K, E246K) are in the messy 10, where ADAR carries 9–17 exonic adenosines in reach rather than one bystander |
| **Reachable by nothing** | **0** |

Prime editing therefore covers **52 of 76**, not 42. For the ten in the second row there is a
real choice rather than a single route — and it is not a free one. See
[`docs/ROUTE_TRADEOFFS.md`](docs/ROUTE_TRADEOFFS.md).

Eight of the ten meet all four headline design criteria (nine meet the geometry criterion), and
all ten satisfy the fifth, post-edit homology criterion — but all ten require the relaxed NG PAM.
Whether they outperform dirty base editing depends on (a) the clinical severity of the bystander
allele relative to the original variant and (b) whether the efficiency cost of an NG PAM and a
larger payload outweighs eliminating the bystander. Neither has been determined, and the current
cohort size may not permit determining (a) at all.

I designed and simulated a working guide for **every one** of the 42 that base editing can't
touch. All 42 restore the reference sequence on paper. On paper means in silico; none of it has
been near a cell.

**The detail I like best:** the exact same protein change, Gly203→Arg, can be caused two different
ways — `c.607G>A` or `c.607G>C`. Identical diagnosis on a clinic report. Identical child. And they
need **completely different tools**. That is the clearest argument I can give for why this project
worked at the DNA level rather than the protein level.

---

## Where this actually stands in the real world

It would be easy to end on the findings. That would leave out the most important thing I learned.

Both technologies are in human trials. Sort those trials by **where the drug goes** and the
pattern is stark: liver and blood, almost without exception. Liver because nanoparticles injected
into a vein end up there by default, because liver cells divide, and because the readout is a
blood test. Blood because you can take the cells out, edit them on a bench where you can check
the result, and put them back.

You cannot do either of those with neurons.

There has been **one** attempt at base editing into a child's central nervous system. A dominant
single-letter mutation in a neurodevelopmental gene, corrected by a base editor split across two
viral vectors and injected into the spinal fluid — which is, almost exactly, the route this
project describes as hypothetical.

The child was dosed in February 2025 and died forty days later. The registry records the cause as
a blood-clotting complication of the treatment and the relationship to the study drug as
definite. The trial was terminated (`NCT06860672`).

I'm including that for a reason. It would be easy to write a confident undergraduate report about
correcting a single base in the brain and never mention that the one team who tried it lost their
patient. The chemistry in this repository is, I think, sound. The delivery problem is not a
footnote.

And the therapy actually enrolling children with *this exact variant* today isn't an editor at
all. It's an antisense oligonucleotide — no virus, no permanent change, and you can stop it
(`NCT07363603`). A year ago I'd have called that a limitation of the approach. I don't any more.

For the full clinical picture, trial by trial, see
[`docs/EDITING_LANDSCAPE.md`](docs/EDITING_LANDSCAPE.md).

---

## Four things I got wrong

### 1. "No genetic therapy has reached patients" — false

I said this confidently. Then I checked the clinical trials registry.

An allele-specific antisense drug called **Tianasen** has been in a first-in-human trial since
**September 2025**. Its enrolment criterion is **c.607G>A specifically** — the exact variant this
project converged on, chosen independently from the database.

I had the tool to check this from the beginning and flagged it as "not done" three separate times
before running it. The cheapest check in the project was the one I kept postponing.

### 2. The zinc evidence was weaker than I presented

I cited a striking single-patient response to oral zinc as the most clinically advanced option. A
completed 13-patient trial has since reported: safe, feasible, and **no change in
movement-disorder severity** — the very thing the single case was striking about.

A dramatic result in one patient usually doesn't reproduce in thirteen. That's the normal outcome,
and I should have weighted it that way from the start.

### 3. My explanation for *why* glycine matters at 203 was wrong

![Two results that contradicted my earlier claims](figures/gnao1_negative_results.png)

*Left: no RNA-editing target scores well on both requirements. Right: Gly203 has more space around
it than almost any other glycine in the protein.*

I said — repeatedly, and on the published page — that arginine "jams the hinge." I tested it two
ways and **both tests failed**:

- **Does the backbone require glycine?** No. Its backbone angles are perfectly ordinary; any amino
  acid could adopt them.
- **Is there physically no room?** No. Gly203 has **14** atoms crowding it against a median of
  **21** across the protein's glycines. It is the *second roomiest*, not the tightest.

![The neighbourhood of position 203](figures/gnao1_site_203.png)

*What the structure actually shows: the position is roomy, but three charged groups sit right
beside it — two positive, one negative — belonging to the machinery that grips the fuel molecule.*

What the structure shows instead is a spot that is roomy but **electrically crowded**: the three
nearest things are a lysine at 3.7 Å, an aspartate at 3.8 Å and an arginine at 4.7 Å. Adding a
third positive charge there is a plausible mechanism.

**Plausible. Not demonstrated.** I just watched one confident mechanism fail two tests and I'm not
replacing it with another assertion. There's also a catch that makes this a perfect student
project: the structure I measured **doesn't contain the fuel molecule**. Modelling it with the
nucleotide present is exactly what `private/YASARA_AND_BLAST_GUIDE.md` sets up.

### 4. The table shipped the wrong guide sequence

Found in a second audit, after I thought the project was finished — and it's the one I'd most
want a student to learn from.

The results table had a column called `spacer`, and for all 34 editable variants it contained the
sequence **as it appears in the reference genome** — which at the target position carries the
*healthy* letter. The guide you'd actually order has to match the *patient's* letter, because for
a base editor the patient's letter is the thing the enzyme acts on.

Anyone who copied that column into an oligo order would have got a sequence matched to the wrong
allele.

The analysis underneath was correct the whole time. Re-derived from scratch, the bystander counts,
the window positions and the genome-wide search were all computed from the patient's sequence —
which is precisely why Finding 2 works. The prose on this page had the right sequence all along.
The defect was one column in one file, and a data dictionary that never described it.

Here's the uncomfortable part: **this is the same bug I had already found and fixed elsewhere in
the project.** I caught it in the prime-editing designs, corrected it, wrote it up in
`CHANGELOG.md` — and never checked whether the identical error was sitting in the base-editing
table. Finding a bug is not the same as finding its class.

Every correction, with how each was caught, is in [`CHANGELOG.md`](CHANGELOG.md).

---

## What's still unknown

The honest list is in [`docs/OPEN_QUESTIONS.md`](docs/OPEN_QUESTIONS.md). The headlines:

- **Delivery.** The editing machinery is about 5,200 letters of instructions; the standard
  delivery vehicle holds about 4,700. Less hopeless than I first said — a 2025 paper did exactly
  this in mouse brain by splitting the cargo across two vehicles — but see the section above for
  what happened when it was tried in a child.
- **Nothing has been tested in a cell.** Not one experiment. Every number here is a prediction.
- **The 216 off-target sites are predicted, not measured.** And a mismatch search is blind to two
  real liabilities: bulges in the DNA or RNA, and editing the enzyme does without being guided
  there at all. Both need sequencing in edited cells.
- **How much correction would be enough?** Nobody knows the threshold, and in cells that don't
  divide you don't get to select for the corrected ones.
- **The timing question.** This disease starts in infancy. Whether fixing the gene later helps is
  unknown, and may be the hardest question of all.

---

## How to read this repository

**Start with this page, then:**

| Where | What |
|---|---|
| [`docs/EXPLAINER.md`](docs/EXPLAINER.md) | the long-form version of this page, with the methods explained |
| [`docs/FINDINGS_RANKED.md`](docs/FINDINGS_RANKED.md) | every finding ordered by how important it is, and what comes next |
| [`docs/EDITING_LANDSCAPE.md`](docs/EDITING_LANDSCAPE.md) | where base and prime editing actually stand clinically, trial by trial |
| [`docs/FAQ.md`](docs/FAQ.md) | questions you'll be asked, answered for a general and a specialist audience |
| [`docs/SPEAKER_NOTES_EDITING.md`](docs/SPEAKER_NOTES_EDITING.md) | a speakable 3–4 minute segment on the two technologies |
| [`docs/OPEN_QUESTIONS.md`](docs/OPEN_QUESTIONS.md) | what's unanswered, what modelling could answer, hypotheticals left on the table |

**To check the work:**

| Where | What |
|---|---|
| [`VERIFICATION.md`](VERIFICATION.md) | all 84 numerical claims, each re-derived from source |
| [`src/verify_all.py`](src/verify_all.py) | the script that does it — run it yourself |
| [`CHANGELOG.md`](CHANGELOG.md) | every correction made, and how each was caught |
| [`docs/literature.md`](docs/literature.md) | every source, with checked links |
| [`docs/data_dictionary.md`](docs/data_dictionary.md) | what every column in every data file means |

**The materials:**

| Where | What |
|---|---|
| `figures/` | all six figures |
| `data/` | the variant tables, guide designs, sequences and alignments |
| `src/` | seven commented modules |
| `notebooks/` | the analysis exactly as it was run |
| `structures/` | the two coordinate files used for the structural work |

### Running it yourself

```bash
pip install -r requirements.txt

python3 -I src/gnao1_coords.py data/sequence   # confirms the coordinates are right
python3 -I src/base_editor_scan.py             # the guide design for c.607G>A
python3 -I src/make_figures.py                 # rebuilds the figures from the data
python3 -I src/verify_all.py                   # re-derives 82 of the 84 checks
```

The last two checks need the human genome file (835 MB), which is too large to ship here; pass
`--two-bit /path/to/hg38.2bit` once you have it. Download links are in
[`docs/data_dictionary.md`](docs/data_dictionary.md).

---

## Sources

Full citations with checked links are in [`docs/literature.md`](docs/literature.md). Every DOI
cited anywhere in this repository was resolved against Crossref and checked for retraction
notices; all 25 resolve and none is retracted.

Data from Ensembl, UniProt, gnomAD, ClinVar, ClinGen, the RCSB Protein Data Bank, AlphaFold DB,
the UCSC Genome Browser, Ensembl Compara, the Human Protein Atlas, ClinicalTrials.gov, PubMed and
Crossref. Attribution and licence details in [`CITATION.md`](CITATION.md).
