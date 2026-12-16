# Presentation outline (10% of the grade)

Assume 10–12 minutes, or one poster. The structure below works for either.

## The through-line

> One letter. One child. Can we change it back?

Every slide should serve that question. If a slide doesn't, it's an appendix slide.

---

## Slide 1 — The problem, as a number

One letter out of 1,065. Severe epilepsy, movement disorder, developmental delay.
No approved disease-modifying treatment.

*Don't open with methods. Open with the stake.*

## Slide 2 — Why you can't just read the gene

The reference genome is the healthy version. There is no typo in it to find. You have to work
backwards from patients.

*This reframing is the intellectual move of the project. Spend a slide on it.*

## Slide 3 — What we worked with

566 ClinVar records → 76 disease-causing single-letter changes → 51 positions.
**Figure:** `gnao1_variant_map.png`

## Slide 4 — The tool and its two limits

A base editor rewrites one letter without cutting. It only swaps within a letter shape class,
and it can't aim precisely — it edits everything in a five-letter window.

*Use the find-and-replace analogy. It lands with any audience.*

## Slide 5 — The result

c.607G>A. One editable letter in the window. Every outcome is either "nothing" or "healthy."
Compare with E246K, where over-editing produces a *different* disease variant.

## Slide 6 — The surprise

**Figure:** `gnao1_g203r_offtarget_profile.png`

3.1 billion letters searched. The nearest match is the patient's own healthy copy — and it has
no editable letter. The mutation creates the only one.

*This is your best slide. Slow down here.*

## Slide 7 — Why the common ones are the fixable ones

CpG decay makes only transitions. Base editors reverse only transitions. Same chemistry, two
directions. 10 of 10 CpG variants are editable, against 24 of 66.

## Slide 8 — Evolution agrees

**Figure:** `gnao1_conservation.png` (panel b alone, if space is tight)

Glycine at 203 in every species tested, human to nematode, and in all 15 human relatives.

*Panel b is the single most convincing image in the project. Let it fill the slide.*

## Slide 9 — What I got wrong

**Figure:** `gnao1_negative_results.png` or `gnao1_site_203.png`

The mechanism I'd been describing failed two tests. Gly203 is one of the *roomiest* glycines,
not the tightest.

*Most undergraduate talks don't have this slide. Yours should. It is the most
scientifically mature thing you'll show, and examiners notice.*

## Slide 10 — Your YASARA work

Wild-type versus variant model, and what the MD showed.

## Slide 11 — Where it stands

A trial is recruiting right now for this exact variant. You picked it from the database
independently.

## Slide 12 — What's next

The nucleotide question. Off-target screening for the prime-editing designs. Nothing tested in
a cell yet.

---

## Questions you will be asked, and short answers

**"Could this be used on a person?"** No. Nothing here has been tested in a cell, and delivery
to the brain is unsolved for this class of therapy.

**"How do you know the guide is specific?"** I don't — I know it's predicted to be. Confirming
it needs GUIDE-seq or CIRCLE-seq in cells.

**"Why does one bad copy matter more than a missing copy?"** Because the broken protein is still
made and still occupies the machinery. Absence is survivable; obstruction isn't.

**"What was the hardest part?"** Finding out that an explanation I'd been giving confidently was
wrong — and that the control which disproved it was simple enough that I should have run it first.

*That last answer is worth preparing properly. It's the question that separates a good talk
from a memorised one.*
