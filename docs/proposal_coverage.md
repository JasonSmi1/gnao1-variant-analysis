# Coverage against the BSC 2901 proposal

Every item the proposal lists, and where it stands.

## Bioinformatics tools and software

| Tool | Status |
|---|---|
| **YASARA Structure** | **Outstanding — yours.** Everything you need is staged in `private/YASARA_AND_BLAST_GUIDE.md`, including five specific questions your model can answer that this analysis could not. |
| **NCBI Gene and PubMed** | Done. 25 papers retrieved via PubMed, all DOIs resolved and retraction-checked. |
| **AlphaFold Protein Structure Database** | Done. AF-P09471-F1 v6, mean pLDDT 94.5, in `structures/`. |
| **Protein Data Bank (PDB)** | Done. 6K41 analysed in detail; all 91 entries mapping to this protein catalogued. |
| **BLAST** | **Partly — yours to close.** I used Ensembl Compara, which is a curated orthologue database rather than a sequence search. BLASTP walkthrough is in the private guide; it takes about fifteen minutes and gives you a two-method methods paragraph. |

## Student activities

| Activity | Status |
|---|---|
| Select a gene / protein / VUS | **Done** — *GNAO1* → Gαo → c.607G>A p.Gly203Arg |
| Review scientific literature | **Done** — 25 sources, every DOI verified |
| Investigate gene and protein function using databases | **Done** — Ensembl, UniProt, gnomAD, ClinGen, HPA, PDB, AlphaFold |
| Identify and classify variants | **Well past** — 566 ClinVar records → 76 classified by correction route |
| Collect sequences and accession information | **Done** — CDS rebuilt from exons and verified against Ensembl |
| Analyse conservation and evolutionary relationships | **Done** — 12 orthologues, 15 paralogues, with statistics. *Add BLASTP yourself.* |
| Locate or build protein structures | **Half** — located and analysed; **variant model outstanding** |
| Generate wild-type and variant models in YASARA | **Outstanding — yours** |
| Compare structures and evaluate variant location | **Partly** — wild-type measured in detail, including a result that refuted the standard explanation. Comparison needs your mutant model. |
| Perform introductory molecular-dynamics simulations | **Outstanding — yours** |
| Interpret findings and limitations | **Done** — `CHANGELOG.md`, `docs/OPEN_QUESTIONS.md` |
| Develop figures, graphs and scientific conclusions | **Done** — six figures, all layout-checked |
| Prepare final report and presentation | **Outlines ready**, writing is yours |

## Learning outcomes

| Outcome | Where it shows |
|---|---|
| Understand gene–protein–function relationships | `docs/EXPLAINER.md` §1, §6 |
| Develop proficiency with bioinformatics resources | eleven databases; `src/` |
| Analyse and interpret genomic and protein data | the whole analysis; `VERIFICATION.md` |
| Apply computational modelling techniques | partly — **YASARA is the gap** |
| Communicate scientific findings effectively | `README.md`, the report and presentation outlines |

## Required deliverables

| Deliverable | Status |
|---|---|
| Approved learning contract | **Yours** — administrative |
| Research log documenting ≥15 hours | **Yours.** `docs/run_log.md` is a log of code execution, not of your hours. Keep your own. |
| Literature review summary | `docs/literature.md` — needs your framing paragraph |
| Database analysis portfolio | `data/tables/` — 20 files, documented in `docs/data_dictionary.md` |
| Protein models and figures | Figures **done**; **models outstanding** |
| 2–3 page final report | Outline in `docs/report_outline.md`; writing is yours |
| Poster / slide / oral presentation | Outline in `docs/presentation_outline.md` |

## Assessment weighting, and where the risk is

| Component | Weight | Note |
|---|---|---|
| Participation and meetings | 15% | yours |
| Research log | 15% | yours — start it now if you haven't |
| Literature and database analysis | 20% | **strongest area** |
| Bioinformatics and modelling | 25% | **largest single block, and half of it is the YASARA work still outstanding** |
| Final report | 15% | outline ready |
| Presentation | 10% | outline ready |

**The honest read:** 20% is in excellent shape, 25% is half-done and the missing half is the
part only you can do, and 25% (report + presentation) hasn't been written. The modelling block
is where the marginal hour is worth most.

## What this project does that the proposal didn't ask for

Worth mentioning to your mentor, but don't let it crowd the report:

- a genome-wide off-target screen (3.1 billion bases, both strands)
- prime-editing designs for all 42 variants base editing can't reach
- an RNA-editing feasibility analysis across the whole gene
- a mechanism hypothesis tested and **refuted** by two independent structural tests
