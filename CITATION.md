# Citing this work, and crediting the data

## This repository

> Smith, J. (2026). *GNAO1 variant analysis: base-, prime- and RNA-editing routes for pathogenic
> missense variants.* BSC 2901 Directed Studies in Biology, Spring 2026. Faculty mentor:
> Prof. Amee Mehta. Research pathway: CODE (Characterizing Our DNA Exceptions), HudsonAlpha
> Institute for Biotechnology.

## Data sources and their attribution

| Source | Used for | Terms |
|---|---|---|
| **Ensembl** (release current at Dec 2026) | gene record, transcripts, CDS and protein sequence, orthologues and paralogues via Compara | open, no restriction |
| **UniProt** (P09471) | canonical protein sequence and feature annotation | CC BY 4.0 |
| **ClinVar**, as mirrored by **gnomAD** (11 Oct 2026) | the 566 variant records and their clinical significance | public domain (NIH/NCBI) |
| **gnomAD** v4 | constraint statistics | ODC-ODbL |
| **ClinGen** | gene–disease validity and dosage curation | CC0 |
| **RCSB Protein Data Bank** (6K41) | experimental structure | CC0 |
| **AlphaFold DB** (AF-P09471-F1 v6) | predicted structure | CC BY 4.0 |
| **UCSC Genome Browser** (hg38.2bit, refGene) | reference genome and gene annotation | free for all use; see UCSC conditions |
| **Human Protein Atlas** | tissue and single-cell expression | CC BY-SA 3.0 |
| **ClinicalTrials.gov** | trial records NCT07363603, NCT06412653 | public domain (NIH/NLM) |
| **PubMed** | literature records and abstracts | public domain (NIH/NLM) |
| **Crossref** | DOI resolution and retraction checking | open |
| **ViennaRNA 2.8** | RNA secondary-structure prediction | see package licence |
| **Biopython 1.88**, NumPy, pandas, SciPy, matplotlib, gemmi | analysis and figures | respective open licences |

Literature records retrieved via PubMed; DOIs resolved and retraction-checked via Crossref.
Every citation in `docs/literature.md` was verified — see `VERIFICATION.md` section K.

## Code

The code in `src/` is MIT licensed (see `LICENSE`). The data files carry the licences of their
upstream sources listed above.
