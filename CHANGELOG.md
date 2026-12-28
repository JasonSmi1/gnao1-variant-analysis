# Corrections log

Every claim made during this project that later turned out to be wrong, what replaced it, and
how it was caught. This file exists because a project that only reports its successes is not
reporting honestly — and because *how* an error gets caught is the most transferable thing a
student can take from a piece of research.

---

## 1. "No genetic therapy for GNAO1 has reached patients"

**Wrong.** Stated confidently, twice.

An allele-specific antisense oligonucleotide, **Tianasen (ASO-GNAO1)**, has been in a
first-in-human Phase 1/2 trial since **9 September 2025** (ClinicalTrials.gov
[NCT07363603](https://clinicaltrials.gov/study/NCT07363603)). Its enrolment criterion is a
confirmed **c.607G>A** variant — the exact variant this project had independently converged on.

**How it was caught:** by finally running a ClinicalTrials.gov search that had been available
from the first hour and was flagged as "not done" three separate times.

**Lesson:** the cheapest available check was the one postponed longest. Order checks by cost,
not by interest.

---

## 2. The zinc evidence was presented as stronger than it is

**Overstated.** A striking single-patient response to oral zinc was cited as the most
clinically advanced option.

A completed 13-patient trial ([ZINCGNAO1](https://clinicaltrials.gov/study/NCT06412653),
published as [Thiel et al. 2026](https://doi.org/10.1016/j.eclinm.2026.104092)) found zinc safe
and feasible but with **no change in movement-disorder severity** — the outcome the single case
had been dramatic about. Note also that the 13 participants carried 11 *different* variants, so
it was never a clean test of any one of them.

**How it was caught:** reading the trial record rather than stopping at the case report.

**Lesson:** a dramatic n-of-1 usually does not reproduce. That is the base rate, and it should
be the prior.

---

## 3. The structural explanation for why Gly203 matters

**Wrong, and repeated several times**, including on the published page: that arginine at
position 203 "jams a hinge."

Two tests, both negative:

| Test | Prediction if the claim were true | Measured |
|---|---|---|
| Backbone needs glycine | positive φ (glycine-only region) | **φ = −71.3°** — ordinary, any residue fits |
| No room for a side chain | unusually crowded | **14 atoms within 6 Å vs median 21** — 2nd roomiest of 12 glycines |

What replaced it: the site is roomy but **electrically crowded** — Lys46 at 3.69 Å, Asp201 at
3.76 Å, Arg206 at 4.72 Å. Adding a third positive charge there is a plausible mechanism, and is
labelled a **hypothesis**, not a finding.

**Important caveat that keeps this open:** PDB 6K41 contains **no nucleotide**. The GTP that
this motif exists to sense is absent from the structure, so the crowding measurement may
understate the real situation.

**Strengthened 28 December 2026 — the caveat was too weak.** 6K41 is a receptor-opened,
nucleotide-free complex whose entire helical domain (60–180, 121 residues) is unmodelled. The
pocket is not merely missing its ligand; one wall of it is missing too. Measured instead inside
a nucleotide-bound Gα, the backbone at this position is in van der Waals contact with the
γ-phosphate (3.59 Å). See entry 18 and `docs/POSITION_203_NUCLEOTIDE.md`.

**How it was caught:** by testing a mechanism that had been asserted rather than measured, and
by comparing Gly203 against every other glycine in the same protein instead of against
intuition.

**Lesson:** a mechanism that sounds right and is never measured is a story, not a result. The
control — other glycines in the same structure — did the work.

---

## 4. The RNA-editing proposal was presented as more promising than it is

**Overstated.** An ADAR-based RNA-editing approach was proposed as a way around the delivery
problem, with enthusiasm, before its coverage was checked.

On checking:

- Only **12 of 76** variants are ADAR-addressable, and that set is a **strict subset** of what a
  base editor reaches. It helps nobody a base editor could not also reach.
- For **c.607G>A specifically** — the variant this project is about — it is the **worst of the
  twelve** on local accessibility (0.128 mature mRNA, 0.103 pre-mRNA).
- The best RNA-editing candidate is **c.118G>A (G40R)**, not G203R.

The idea survives for the gene. It is poor for this particular variant.

**Lesson:** check coverage before advocating a method.

---

## 5. "Delivery is essentially unsolved"

**Too pessimistic.** Delivery was described as the largest and most intractable gap.

[Günaydin et al. 2025](https://doi.org/10.1177/10430342251401888) prime-edited a single base
throughout living mouse brain, using exactly the split-vector workaround that had been described
here as hypothetical — and a blood-brain-barrier-crossing capsid given intravenously matched
direct brain injection.

**Lesson:** "hard" and "unsolved" are different claims, and the literature decides which applies.

---

## 6. A pegRNA design error, caught before it reached a file

The first pass at prime-editing designs built each spacer from the **reference** genome. For any
variant sitting inside the protospacer that is wrong — the guide would carry a mismatch against
the very allele it is meant to bind, at a PAM-proximal position where mismatches hurt most.

For c.607G>C the reference-built spacer ended `...GACGTCGG`; the correct patient-matched spacer
ends `...GACGTCCG`.

**How it was caught:** by simulating each design — applying the flap it encodes and checking the
result equals the reference sequence — instead of trusting the construction logic.

All 42 final designs pass that simulation.

---

## 7. A genomic coordinate recalled from memory

An early step asserted chr16:56,336,760 for codon 203. The genome had an A there. The correct
coordinate, **56,336,744**, was computed from the exon map and confirmed (codon reads `GGA`).

**Lesson:** every coordinate in this repository is derived. None is recalled.

---

## 8. Two smaller fixes

- **"G203R is the most frequently reported variant"** → it is *one of* the most frequent: 25 of
  282 patients in the review consulted.
- **"GNAI1 is identical to GNAO1 across FRLFDVGGQRSERKK"** (written in the private guide) → it
  differs at residues 198 and 199. Identity runs from residue **200** onward: `FDVGGQRSERKK`.
  Caught during the final verification pass.
- **A figure panel claimed** off-target mismatches fall mostly outside the PAM-proximal half.
  The counts said otherwise (1.50 of 3, against a chance value of 1.5). The title was rewritten
  to state the chance-level result.

---

## 9. "Base and prime editing have barely been tried in the brain" — true, but incomplete in a way that mattered

The working assumption while drafting the presentation material was that no gene-editing trial
had targeted the central nervous system. A registry search found one, and it is the most
relevant trial in the world to this project.

`NCT06860672`: a child with Snijders Blok–Campeau syndrome — a dominant missense mutation,
`CHD3 p.(Arg1025Trp)` — received a dual-vector AAV base editor by intrathecal injection on
19 February 2025. **The child died on 31 March 2025 of thrombotic microangiopathy, recorded as
definitely related to the study drug.** The trial was terminated.

That design is almost exactly the hypothetical route described earlier in this project for
GNAO1: a base editor, split across two AAV vectors to beat the packaging limit, delivered into
spinal fluid, correcting one dominant missense variant in a neurodevelopmental gene.

**How it was caught:** by searching the registry for the *condition* as well as the
intervention, rather than assuming the absence of CNS trials.

**Lesson:** "I'm not aware of any" and "there are none" are different statements. The earlier
framing in this project — that delivery was a hypothetical obstacle — understated it. The
obstacle is documented, and it has a name and a date.

---

# Second audit — 16 December 2026

Everything below was found by re-deriving the results from source files rather than re-reading
the notes: the genome from `hg38.2bit`, the variants from the ClinVar download, the structure
from the coordinate file, the trials from their registry records, the DOIs from Crossref. Six
things needed correcting. The headline scientific results survived.

## 10. The `spacer` column held the reference genome, not the guide to order

**This was the worst one, because it sat in the deliverable.**

`gnao1_base_editing_feasibility.csv` had a column called `spacer`. For all 34 base-editable
variants it contained the protospacer **as it appears in the reference genome** — which at the
target position carries the *healthy* base. The guide you would actually order has to match the
patient's allele, because for a base editor the patient's allele is the thing that supplies the
substrate.

For `c.607G>A` the column read `GACGTCGGAGGCCAGCGATC`. The guide to order is
`GACGTCAGAGGCCAGCGATC`. Anyone who copied the column into an oligo order would have received a
20-mer perfectly complementary to the wild-type allele.

**What was NOT wrong**, and this matters: the analysis behind the column was correct throughout.
Re-derived independently, the bystander counts were computed on the patient allele (34 of 34
match), the window positions are right (34 of 34), the editable base is present at the stated
position in every row, and the off-target scan was run with the **patient-matched** guide — which
is why its closest genomic match is the patient's own healthy allele. The prose in
`FINDINGS_RANKED.md` and `report_outline.md` quoted the correct guide all along. The defect was
confined to one reported column and to the data dictionary, which did not describe that column at
all.

**Fix:** the column is now `protospacer_reference_genome`, and a new `spacer_patient_allele`
column holds the guide to order. `src/base_editor_scan.py` gained a `patient_spacer()` function
and a comment on the dataclass field warning against exactly this mistake, and its `__main__`
now labels the two sequences unambiguously. The data dictionary documents both.

**How it was caught:** by re-extracting the reference protospacer from the genome and comparing it
to the column, instead of checking the column against itself.

**Lesson:** this is the same bug as entry 6. I found it in the prime-editing designs, fixed it
there, documented it — and never checked whether the same error was sitting in the base-editing
table. Finding a bug is not the same as finding its class.

## 11. Both p-values were one-sided and not labelled as such

`p = 0.0018` for hotspot invariance is Fisher's exact test **one-sided**. Two-sided it is
`0.0026`. Likewise `p = 1.2 × 10⁻¹¹` for paralogue identity is a one-sided Mann–Whitney;
two-sided it is `2.4 × 10⁻¹¹`.

A one-sided test is defensible here — the hypothesis genuinely is directional — but it has to be
declared, and it was not, in four places. Both results remain strongly significant either way, so
no conclusion changes. **Fix:** two-sided values throughout, labelled.

## 12. "90 of 91 structures are receptor complexes" was wrong, and the inference overstated

It is **91 of 91**. Reading every title, all of them are receptor or GPCR complexes, including
the single X-ray structure (`6FUF`, rhodopsin–mini-Go); the 90 refers to how many are cryo-EM.
`private/YASARA_AND_BLAST_GUIDE.md` had this right; `docs/FAQ.md` did not.

More importantly, the FAQ asserted that the nucleotide pocket is "empty by design" in all of
them. Ligand lists are populated for only **3 of the 91** records, and none of those three lists
a nucleotide. So for the other 88 an empty pocket is an inference from what kind of structure
they are — sound, but not a measurement. Only `6K41` was actually parsed. **Fix:** both passages
now state the inference as an inference.

## 13. VERVE-102 described as "running right now across 78 sites"

The registry says 175 is the **planned** enrolment, not patients dosed; the trial began on
24 September 2026; and of the 78 registered sites, only **5** were listed as recruiting. "A
175-patient Phase 2 running across 78 sites" reads as a far larger ongoing programme than the
record supports. **Fix:** corrected in three documents, with the dates and the open-site count
stated.

## 14. The Wilson disease parallel was overstated

The speaker notes called PM577a "conceptually, exactly what we're proposing." It is the closest
precedent, and it is genuinely a prime editor correcting one named missense variant. But Wilson
disease is autosomal **recessive** — the trial requires biallelic *ATP7B* variants — so there is
no healthy allele to protect and more correction is simply better. GNAO1 here is a heterozygous
dominant-negative, where allele-selectivity is the whole problem. A specialist would have caught
this in the first question. **Fix:** the difference is now stated in both documents.

## 15. The three new documents made mechanistic claims with no sources

`EDITING_LANDSCAPE.md`, `FAQ.md` and `SPEAKER_NOTES_EDITING.md` were written quickly and carried
no citations, in a repository whose README promises them. **Fix:** each now ends with a sourcing
section that separates what was read from a record, what is computed here, and what is
uncited field background to be cited properly if it goes into the written report.

## Verified unchanged

Re-derived from source and confirmed: all sequence and coordinate facts; the 76/34/42 variant
split; the guide, its window position, its PAM and its zero bystanders; the wild-type window
`GTCGG` with no adenine; all 216 off-target sites re-extracted byte-identically from `hg38.2bit`
with the 1/0/18/197 mismatch distribution and `POU6F1` as the lone coding site at 3 mismatches;
the CpG result (10/10 against 24/66); the 34/42/12/0 route split; all 42 pegRNA flaps restoring
reference; the 13-in-spacer and 9-in-PAM allele-selectivity counts; Gly203's crowding rank of 2
of 12; the ADAR subset relationship and accessibility ranking; the conservation percentages and
odds ratio; the NG and NGG PAM densities; and all 25 DOIs, none retracted.

## 16. One paper was dated inconsistently, and one was cited from its abstract when the full text was available

`Günaydin et al.` appeared as **2026** in `CHANGELOG.md` and `docs/literature.md` but as **2025**
in `docs/EDITING_LANDSCAPE.md`. Crossref registers 2025; the 2026 is the print year. Standardised
to 2025 throughout.

More substantively, `Ji et al. 2026` was marked *Abstract only* in `docs/literature.md` and the
claims resting on it were drawn from the abstract. The full text is open in PubMed Central
(`PMC13399103`). Reading it supplied the mechanistic account of why post-mitotic neurons resist
editing — replication-coupled repair versus maintenance repair, plus chromatin accessibility —
which is a sharper argument than the abstract's one-line mention, and it supports a conclusion
the project had not drawn: that the post-mitotic penalty falls harder on prime editing than on
base editing, because only prime editing asks the cell to incorporate a template.

That is now a section of `docs/EDITING_LANDSCAPE.md` and a short teaching passage in `README.md`,
flagged in both places as a mechanistic prediction rather than a measured result.

**Lesson:** the citation was accurate from the abstract. It was also costing the project its best
available argument, which was two paragraphs into the full text. "Accurate" and "sufficient" are
different standards.

---

## 17. Route assignment, the haploinsufficiency phenotype, and four claims caught before publication

*28 December 2026.*

**Corrected**
- `docs/OPEN_QUESTIONS.md`, under *"Does correcting the gene after infancy help?"*: the claim
  "no G203R knock-in mouse exists" was false. A conditional knock-in exists (Brunori et al. 2026,
  PMID 41902602).
- `README.md` routes table: base editing cleanly solves **24** of 76, not 34. Ten are reachable
  but carry a damaging bystander. Prime editing covers 52 of 76, not 42.
- `README.md` / `docs/report_outline.md` haploinsufficiency wording: "mild problems late in life"
  is contradicted by PMID 43040882 (fully penetrant, childhood onset). The asymmetry argument
  stands; "mild" and "late" do not.

**Corrected in this analysis, before it reached the repository**
- A first set of pegRNA designs for the ten messy transitions met **0 of 4** published design
  criteria; the designer had optimised for PAM purity over edit-to-nick geometry. Re-optimised:
  **8 of 10** on all five. The claim "10 of 10 compliant" appeared in an interim draft and is wrong.
- E246G was described as having weak evidence on the basis of a 0-star ClinVar rating. It has
  functional evidence (Momplaisir et al. 2025); the rating reflects unapplied assertion criteria.
- An interim draft asserted E246K and E246G both disrupt Rap1GAP1a binding. **E246K was not tested
  in that paper.** The two are characterised on different axes.
- An audit reported 8 of 59 citations as non-PubMed. All 59 are indexed; the NCBI ID converter
  fails on 16, and `[AID]` search finds them all.

**Lesson: a line number is not a citation.** This entry first cited `docs/OPEN_QUESTIONS.md`
"line 19". The very correction it describes deleted the sentence on that line and put twelve
lines in its place, so the reference outlived its target by minutes — and worse, line 19 now
holds the *replacement* text, so the citation still appears to resolve. It fails silently by
landing on whatever moved into its place. An external review of this repository made the same
mistake at larger scale: its findings were sound, but every line reference in it was wrong by
100 to 200 lines, because it had been written against a copy that was not the file in the
repository. A line number looks like precision and is the first thing an edit destroys. Cite the
heading and quote the text — both survive editing, and both fail loudly when they stop
matching.

**Added**
- `docs/ROUTE_TRADEOFFS.md` — the three-route comparison, cohort severity data for three of the
  ten, and the conditional conclusion.
- CHD3 retraction note in `docs/EDITING_LANDSCAPE.md`: bystander-frequency figures at the target
  and a candidate off-target site were confirmed erroneous; *Nature* retracted the study on
  15 December 2026.
- Patterson et al. 2026 ranking claim marked full-text verified, with the Kim et al. caveat.

**Also corrected**

- CORRECTED README.md:59 and docs/report_outline.md:23. "Losing a copy is mild" /
  "mild problems late in life" contradicted by Søndergaard et al., Am J Med Genet A,
  16 Nov 2026 (PMID 43040882, doi:10.1002/ajmg.a.70332): across 16 reviewed individuals
  the haploinsufficiency phenotype appears fully penetrant, with childhood-onset
  epilepsy, mild intellectual disability and dystonia. The dominant-negative asymmetry
  survives as a difference of degree; the programming analogy was narrowed to match.
  ClinGen's little-evidence haploinsufficiency rating is retained as reported, with a
  note that it predates this paper.
- CORRECTED docs/EXPLAINER.md:113. Carried the same uncorrected "34 of 76" figure as the
  README routes table; found by a pre-commit grep for stale phrases, not by review.
- ADDED to docs/ROUTE_TRADEOFFS.md: five of the ten messy transitions (S47N, D151N, R209H,
  E237K, E246K) are also ADAR-addressable, but each has 9-17 exonic adenosines in reach,
  9-12 of them at protein-changing positions, nearest 1-2 nt away. RNA editing is a third
  route for half the ten, not a clean one. Candidate-site counts are not edit-rate
  predictions and are stated as such. R209H's target is base-paired in the mature mRNA
  (p_unpaired 0.068) and accessible only in pre-mRNA.
- data/tables/gnao1_pegrna_messy_transitions.csv: added column old_pbs_len, recomputed
  deterministically from the first-pass designer, so the "first-pass PBS >= 12 nt was 4 of
  10" claim is auditable from the shipped file rather than asserted in prose. Confirmed 4.
- Audit note: the NCBI ID converter fails on 16 of the repository's 59 DOIs, all 16 of which
  a direct [AID] PubMed search resolves. Any future citation audit must use [AID] search as
  the fallback; the converter alone produced the spurious "8 non-PubMed citations" finding.

---

## 18. The structural evidence for Gly203 was measured in the wrong structure

*28 December 2026.*

**Wrong.** Every structural measurement in this project came from `6K41`, described
throughout as "nucleotide-free". That understated it. `6K41` is a receptor–Go complex in the
receptor-opened state: chain A carries no het group **and its entire helical domain —
121 residues, 60–180 — is unmodelled**, along with 55–59, 236–240 and 280–283. The nucleotide
pocket is not merely missing its ligand; one wall of it is missing too.

So the headline crowding result — Gly203 has 14 atoms within 6 Å against a median of 21, the
"second roomiest glycine in the protein" — was measured in an empty, half-absent site.

**What replaced it.** Measured inside `1GIA` (Gαi1 + GTPγS, Coleman et al. 1994, PMID 8073283)
with no superposition: in the nucleotide-bound state, the backbone at this position is in van
der Waals contact with the γ-phosphate; a modelled Cβ does not clash, but an Arg likely reaches
it. Gly202, the Gαo Gly203 equivalent, sits 3.59 Å from O3G, a γ-phosphate oxygen.

**A second error, in the proposed fix.** `OPEN_QUESTIONS.md` had said to superpose a
nucleotide-bound relative onto 6K41, on the grounds that "Gαi1 is identical to Gαo across
`FDVGGQRSERKK` (residues 200–211), so superposition over the motif is sound." Both halves were
wrong. The motif is at 199–210 in Gαi1, and the Gαo→Gαi1 offset is not a uniform −1 — it is 0
for 1–118, −1 for 120–312, 0 for 313–354, so S47 maps 1:1 while G203 maps to G202. More
importantly the superposition is unusable against 6K41 at any quality: fitted at 2.58 Å RMSD
over 173 Cα pairs, or 1.95 Å over 141 excluding the switch regions, 6K41's Gln205 lands
13.4–14.6 Å from the γ-phosphate against 6.05 Å measured inside Gαi1 itself. A tighter fit
would only make a meaningless number more precise, so none was attempted.

**How it was caught.** By running the superposition the repository had itself proposed, and
checking a control distance that should have been short and was not.

**What it does not do.** It does not restore the steric explanation. "An Arg likely reaches the
γ-phosphate" is not "an Arg clashes with it." Rotamer sampling settles that, costs minutes, and
is now the cheapest open item in the repository.

**Added:** `docs/POSITION_203_NUCLEOTIDE.md`, `src/position_203_nucleotide.py`,
`structures/1GIA.cif`.

---

## 19. The steric explanation is real, relocated, and not unique to 203

*28 December 2026. Follows directly from entry 18.*

Entry 18 left one question: a Cβ at 203 clears the nucleotide by 4.36 Å, and an arginine
reaches 6–7 Å beyond Cβ, so does it clash? All 124,416 arginine rotamers on a 30° χ grid were
built on the Gαo-Gly203 equivalent in 1GIA and scored against the protein and the nucleotide.

**None fits.** The least-clashing overlaps by 0.85 Å, where no real arginine in that structure
intrudes on the same limits by more than 0.09 Å.

**But the collision is not with the nucleotide.** It is Cβ against **Thr181 O**, a backbone
carbonyl, at 2.25 Å — switch I packing against switch II. The virtual Cβ is 4.34 Å from the
nearest nucleotide atom. And because Cβ's position does not depend on χ, the exclusion covers
**any** residue other than glycine, not arginine specifically.

**And 203 is not exceptional.** Ranked by virtual-Cβ overlap, Gly203 is **fourth of fifteen**
glycines in the chain, and nine of the fifteen cannot take a Cβ. Gly135, Gly96 and Gly45 are
more constrained.

**What this corrects.** Three readings have now been wrong in sequence: that the site around
Gly203 is unusually roomy (measured in the wrong structure — entry 18); that the γ-phosphate is
what fills it (the backbone does contact the phosphate, but a Cβ does not); and, implicitly,
that crowding is what makes 203 a hotspot (it excludes side chains at eight other glycines
too). CpG recurrence, conservation and effector coupling remain the better explanations for why
this residue and not another.

**Also answered:** `OPEN_QUESTIONS.md` question 4. Gly203 and Gly204 overlap by exactly 0.85 Å
each, against different partners. By this measure they fail identically.

**Not answered, and now known to be unanswerable this way:** the charge hypothesis. With no
sterically allowed rotamer there is no guanidinium position from which to measure a distance to
Lys46. It needs a relaxed backbone.

**How it was caught.** By calibrating the clash rule against real arginines in the same
structure before trusting a count of zero, and by ranking the target against every other
glycine instead of reporting it alone.

**Added:** `docs/ROTAMER_SCAN_203.md`, `src/rotamer_scan_203.py`.
Corrected in passing: `README.md` said 25 DOIs resolve; the bibliography is at 32.
