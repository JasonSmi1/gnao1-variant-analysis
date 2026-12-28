# Verification

**84 checks, 0 failures.** Last run 16 December 2026.

Reproduce it from the repository root:

```bash
python3 -I src/verify_all.py                                  # 82 checks
python3 -I src/verify_all.py --two-bit /path/to/hg38.2bit     # all 84
```

## What "verified" means here

Every row below was **re-derived from a source file**, not read back from the prose. The genome
comes from `hg38.2bit`, the variants from the ClinVar download, the protein from the Ensembl
sequence JSON, the structure from `structures/6K41.cif`, the trials from their ClinicalTrials.gov
records, the DOIs from Crossref. Where a number in this repository disagreed with the
recomputation, **the number was changed, not the check** — see `CHANGELOG.md`.

Two checks need the 835 MB `hg38.2bit` file, which is not in the repository. Without it they
report `skip`. A skip is not a pass.

### What this does not cover

- **Nothing here has been tested in a cell.** Every editing result is computational.
- Off-target search is by mismatch count only. It cannot see DNA or RNA bulges, and it cannot
  see guide-independent deaminase activity — the liability that needs RNA-seq in edited cells.
- Structural crowding was measured in a receptor-bound structure, where the nucleotide pocket is
  empty. Ligand annotation is present for only 3 of the 91 entries, so for the rest an empty
  pocket is an inference from the structure type.
- Statistics are reported **two-sided** throughout. Earlier drafts quoted one-sided p-values
  without saying so (`CHANGELOG.md` entry 11).

## Checks

| # | Check | Computed | Result |
|---|---|---|---|
| 1 | CDS is 1065 nt | `1065` | PASS |
| 2 | protein is 354 aa | `354` | PASS |
| 3 | CDS translates to the stored protein | `True` | PASS |
| 4 | residue 203 is glycine | `G` | PASS |
| 5 | codon 203 reads GGA | `GGA` | PASS |
| 6 | switch II DVGG sits at residues 201-204 | `DVGG` | PASS |
| 7 | P-loop GAGESGKST sits at residues 40-48 | `GAGESGKST` | PASS |
| 8 | c.607 maps to chr16:56,336,744 | `56336744` | PASS |
| 9 | reference base at chr16:56,336,744 is G | `G` | PASS |
| 10 | 76 pathogenic/likely-pathogenic coding missense variants | `76` | PASS |
| 11 | every row is a missense consequence | `True` | PASS |
| 12 | 34 are transitions | `34` | PASS |
| 13 | 42 are transversions | `42` | PASS |
| 14 | they hit 51 distinct residues | `51` | PASS |
| 15 | 12 are G>A on the coding strand | `12` | PASS |
| 16 | 34 variants are base-editable | `34` | PASS |
| 17 | the base-editable set is exactly the transition set | `True` | PASS |
| 18 | c.607G>A guide to order (patient-matched) | `GACGTCAGAGGCCAGCGATC` | PASS |
| 19 | c.607G>A reference protospacer | `GACGTCGGAGGCCAGCGATC` | PASS |
| 20 | c.607G>A best nuclease is SpCas9-NG | `SpCas9-NG` | PASS |
| 21 | c.607G>A PAM is TG | `TG` | PASS |
| 22 | c.607G>A target sits at window position 7 | `7` | PASS |
| 23 | c.607G>A has zero bystanders | `0` | PASS |
| 24 | reference protospacer re-extracted from the genomic sequence | `GACGTCGGAGGCCAGCGATC` | PASS |
| 25 | wild-type editing window is GTCGG | `GTCGG` | PASS |
| 26 | wild-type window holds no editable adenine | `False` | PASS |
| 27 | patient window holds exactly one adenine | `1` | PASS |
| 28 | each patient spacer differs from reference at exactly 1 position | `[1]` | PASS |
| 29 | the editable base is present at the stated window position (34/34) | `34` | PASS |
| 30 | bystander counts recompute on the patient allele (34/34) | `34` | PASS |
| 31 | 10 variants are CpG-deamination products | `10` | PASS |
| 32 | all 10 are base-editable | `10` | PASS |
| 33 | 24 of the other 66 are base-editable | `(24, 66)` | PASS |
| 34 | routes partition all 76 variants | `76` | PASS |
| 35 | no variant is unreachable | `0` | PASS |
| 36 | 42 are prime-editing-only | `42` | PASS |
| 37 | 22 are base-editor-only | `22` | PASS |
| 38 | 12 are reachable by ADAR or a base editor | `12` | PASS |
| 39 | 42 pegRNA designs | `42` | PASS |
| 40 | all 42 simulated flaps restore the reference sequence | `42` | PASS |
| 41 | 38 designs use an NGG PAM | `38` | PASS |
| 42 | all 42 have a PE3 second-nick option | `42` | PASS |
| 43 | 13 designs place the variant inside the protospacer | `13` | PASS |
| 44 | 9 designs place the variant inside the PAM | `9` | PASS |
| 45 | 22 designs are inherently allele-selective | `22` | PASS |
| 46 | c.607G>C spacer (patient allele) | `TACAGGCTGTTTGACGTCCG` | PASS |
| 47 | c.607G>C PBS is 13 nt | `13` | PASS |
| 48 | c.607G>C RTT is 15 nt | `15` | PASS |
| 49 | 12 glycines analysed in the coordinate file | `12` | PASS |
| 50 | Gly203 has 14 atoms within 6 A | `14` | PASS |
| 51 | median glycine has 21 atoms within 6 A | `21` | PASS |
| 52 | Gly203 is the 2nd roomiest of the 12 | `2` | PASS |
| 53 | 91 PDB entries map to this protein | `91` | PASS |
| 54 | 90 of them are cryo-EM | `90` | PASS |
| 55 | ligand lists are populated for only 3 of 91 (so pocket occupancy is an inference for the rest) | `3` | PASS |
| 56 | 354 residues scored | `354` | PASS |
| 57 | Gly203 identical in all 10 orthologues covering the position | `(10, 10)` | PASS |
| 58 | Gly203 identical in all 15 paralogues | `(15, 15)` | PASS |
| 59 | 51 hotspot residues | `51` | PASS |
| 60 | hotspot residues invariant 88.2% of the time | `88.2` | PASS |
| 61 | other residues invariant 68.3% of the time | `68.3` | PASS |
| 62 | Fisher odds ratio 3.48 | `3.48` | PASS |
| 63 | Fisher p = 0.0026, TWO-SIDED | `0.0026` | PASS |
| 64 | paralogue identity 0.852 vs 0.513 | `(np.float64(0.852), np.float64(0.513))` | PASS |
| 65 | paralogue identity p = 2.4e-11, TWO-SIDED | `2.4e-11` | PASS |
| 66 | 12 variants are ADAR-addressable | `12` | PASS |
| 67 | all of them are G>A on the coding strand | `{'G>A'}` | PASS |
| 68 | the ADAR set is a strict subset of the base-editable set | `True` | PASS |
| 69 | c.607G>A is the least accessible of the 12 in mature mRNA | `G203R` | PASS |
| 70 | c.607G>A is the least accessible of the 12 in pre-mRNA | `G203R` | PASS |
| 71 | G40R has the most clear design room (10 nt) | `('G40R', 10)` | PASS |
| 72 | 216 sites within 4 mismatches | `216` | PASS |
| 73 | mismatch distribution 1/0/18/197 at 1/2/3/4 | `(np.int64(1), 0, np.int64(18), np.int64(197))` | PASS |
| 74 | the closest match is the GNAO1 reference locus | `('chr16', 56336738)` | PASS |
| 75 | that site's editing window holds no adenine | `False` | PASS |
| 76 | one coding site at 3 mismatches, and it is POU6F1 | `(1, ['POU6F1'])` | PASS |
| 77 | 19 coding sites at 4 mismatches | `19` | PASS |
| 78 | no paralogue is hit within 4 mismatches | `[]` | PASS |
| 79 | mean PAM-proximal mismatches at 3 mm gives no positional protection | `True` | PASS |
| 80 | mean PAM-proximal mismatches at 4 mm gives no positional protection | `True` | PASS |
| 81 | all 216 protospacers re-extract identically from hg38.2bit | `0` | PASS |
| 82 | all 216 mismatch counts recompute against the PATIENT-matched guide | `216` | PASS |
| 83 | NG PAM density is 19.48% of positions | `19.48` | PASS |
| 84 | NGG PAM density is 4.94% of positions | `4.94` | PASS |

## Citations

All **25** DOIs cited in this repository as of 16 December 2026 were resolved against Crossref
and checked for retraction notices on that date.

- resolve successfully: **25 of 25**
- retracted: **0**
- carrying a correction or expression of concern: **0**

**Addendum, 28 December 2026.** Six further DOIs were added to the repository and checked by
PubMed lookup rather than by the Crossref script, so they are not in the table below. The
repository now cites **31** unique DOIs in total.

| DOI | PMID | Year | Journal | Verified |
|---|---|---|---|---|
| `10.1080/13816810.2025.2576786` | 41208252 | 2026 | Ophthalmic Genetics | indexed; no PMC copy, ranking claim supplied from Discussion |
| `10.1016/j.jbc.2025.110446` | 40615045 | 2025 | J Biol Chem | full text read (PMC12329598) |
| `10.1002/mds.70276` | 41902602 | 2026 | Movement Disorders | indexed |
| `10.1016/j.cell.2023.03.034` | 37119812 | 2023 | Cell | indexed |
| `10.1007/978-1-0716-5667-9_3` | 43015539 | 2027 | Methods Mol Biol | indexed |
| `10.1002/ajmg.a.70332` | 43040882 | 2026 | Am J Med Genet A | indexed; abstract read |

No retraction notice was found for any of the six. Note that the NCBI ID converter fails on 16 of
the repository's DOIs while a direct `[AID]` PubMed search resolves every one — any future audit
must use `[AID]` search as its fallback, or it will wrongly report indexed papers as unindexed.

| DOI | Year | Journal | Resolves |
|---|---|---|---|
| `10.1002/ana.78213` | 2026 | Annals of Neurology | yes |
| `10.1002/mds.29182` | 2022 | Movement Disorders | yes |
| `10.1002/mds.29881` | 2024 | Movement Disorders | yes |
| `10.1002/mds.70495` | 2026 | Movement Disorders | yes |
| `10.1002/nep3.70041` | 2026 | Neuroprotection | yes |
| `10.1016/j.eclinm.2026.104092` | 2026 | eClinicalMedicine | yes |
| `10.1016/j.medj.2024.07.023` | 2025 | Med | yes |
| `10.1016/j.omtn.2024.102432` | 2025 | Molecular Therapy Nucleic Acids | yes |
| `10.1038/s41434-025-00532-x` | 2025 | Gene Therapy | yes |
| `10.1038/s41588-025-02172-8` | 2025 | Nature Genetics | yes |
| `10.1038/s41589-020-0492-2` | 2020 | Nature Chemical Biology | yes |
| `10.1042/BSR20250392` | 2026 | Bioscience Reports | yes |
| `10.1093/brain/awaf297` | 2025 | Brain | yes |
| `10.1124/jpet.124.002117` | 2024 | The Journal of Pharmacology and Experiment | yes |
| `10.1126/sciadv.abn9350` | 2022 | Science Advances | yes |
| `10.1136/jnnp-2022-330261` | 2023 | Journal of Neurology, Neurosurgery & P | yes |
| `10.1155/2023/6628283` | 2023 | Human Mutation | yes |
| `10.1177/10430342251401888` | 2025 | Human Gene Therapy | yes |
| `10.1186/s11658-026-00995-9` | 2026 | Cellular & Molecular Biology Letters | yes |
| `10.1186/s40478-022-01312-z` | 2022 | Acta Neuropathologica Communications | yes |
| `10.1186/s40478-026-02389-6` | 2026 | Acta Neuropathologica Communications | yes |
| `10.1261/rna.080331.124` | 2025 | RNA | yes |
| `10.3389/fped.2023.1086970` | 2023 | Frontiers in Pediatrics | yes |
| `10.3390/biomedicines8100395` | 2020 | Biomedicines | yes |
| `10.3390/ijms25010351` | 2023 | International Journal of Molecular Science | yes |

## Trial records

Each NCT record cited in `docs/EDITING_LANDSCAPE.md` and `docs/FAQ.md` was re-read from
ClinicalTrials.gov on 16 December 2026. Confirmed field by field:

| Trial | What was confirmed |
|---|---|
| `NCT06860672` | title, `TERMINATED` status, the `why_stopped` text quoted verbatim, dose date 2025-02-19, enrolment of 1 (actual), ages 2–10, the `CHD3` c.3073C>T p.(Arg1025Trp) heterozygous inclusion criterion, and the anti-AAV neutralising antibody titre >1:50 exclusion |
| `NCT07363603` | antisense oligonucleotide (Tianasen), intrathecal dose escalation 0.3→1.5 mg/kg, recruiting since 2025-09-09, ages 1–14, 5 participants planned, and the inclusion criterion naming **a confirmed c.607G>A variant** |
| `NCT06559176` | prime editing, ex vivo CD34+, chronic granulomatous disease (*NCF1*), started 2024-10-17 — the first prime-editing trial |
| `NCT07748403` | prime editing for Wilson disease, LNP-formulated, single IV infusion, correcting p.H1069Q in liver cells; recruiting; **requires biallelic *ATP7B* variants**, i.e. recessive |
| `NCT07839936` | VERVE-102, Phase 2, 175 **planned** enrolment, 78 registered sites of which 5 open, started 2026-09-24 |
| `NCT07887347` | in vivo LNP-delivered prime editor for alpha-1 antitrypsin deficiency, not yet recruiting |

A registry query for prime-editing interventions returns **exactly 3 trials**, all sponsored by
Prime Medicine.
