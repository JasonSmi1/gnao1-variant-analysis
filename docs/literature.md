# Literature

Every DOI below was resolved against Crossref and checked for retraction notices.
**32 of 32 resolve; none is retracted.** The NCBI ID converter fails on 16 of the
repository's DOIs; a direct `[AID]` PubMed search resolves every one, and an audit must use
`[AID]` search as its fallback. See `VERIFICATION.md` section K.

Literature records retrieved via PubMed. Papers read as abstracts only are marked.

---

## Disease, mechanism and natural history

- **Sáez González et al. 2023** — review of 282 patients; establishes the hotspot residues
  (P-loop 40–47, switch II, switch III, α3) and reports 25 patients with G203R. *Read in full.*
  https://doi.org/10.1155/2023/6628283
- **Thiel et al. 2023** — genotype–phenotype correlation and treatment effects in young patients.
  https://doi.org/10.1136/jnnp-2022-330261
- **Domínguez-Carral et al. 2026** — longitudinal phenotypic trajectories.
  https://doi.org/10.1002/ana.78213
- **Lasa-Aranzasti et al. 2024** — clinical and molecular profiling.
  https://doi.org/10.1002/mds.29881
- **Quiroz et al. 2026** — molecular and clinical spectrum of epilepsy-dyskinesia syndromes.
  https://doi.org/10.1093/brain/awaf297
- **Pérez-Dueñas et al. 2022** — genetic landscape of childhood-onset hyperkinetic movement
  disorders. https://doi.org/10.1002/mds.29182
- **de Gusmao et al. 2026** — emerging therapies for childhood-onset movement disorders.
  https://doi.org/10.1002/mds.70495
- **Li et al. 2023** — phenotypes in children with GNAO1 encephalopathy in China.
  https://doi.org/10.3389/fped.2023.1086970

## Structure

- **Yuan et al. 2020** — cryo-EM structure of the α2B-adrenoceptor–Go complex, **PDB 6K41**,
  2.9 Å. The source of every structural measurement in this project **taken before 28 December
  2026**. Note that it is a receptor-opened, nucleotide-free complex whose helical domain
  (60–180) is unmodelled — see `POSITION_203_NUCLEOTIDE.md`.
  https://doi.org/10.1038/s41589-020-0492-2

- **Coleman et al. 1994** — X-ray structures of Gαi1 in its GTPγS and GDP·AlF4⁻ states, **PDB
  1GIA**. Source of the nucleotide-bound geometry used for the position-203 measurement. The
  paper establishes that Gln204 orients the hydrolytic water in the transition state rather
  than contacting the γ-phosphate in the ground state, which is why its ground-state distance
  is 6.05 Å. *Abstract read; structure parsed directly.*
  PMID 8073283. https://doi.org/10.1126/science.8073283

## Disease models

- **Silachev et al. 2022** — mouse models. https://doi.org/10.1186/s40478-022-01312-z
- **Savitsky et al. 2020** — humanised *Drosophila* Gαo. Relevant to the conservation result:
  the fly protein is functionally interchangeable enough to model the human disease.
  https://doi.org/10.3390/biomedicines8100395

## Therapeutic approaches — gene and RNA targeting

- **Lunev et al. 2025** — AAV-delivered allele-selective RNA interference against c.607G>A;
  3.8-fold shift in wild-type:mutant transcript ratio in patient neurons.
  https://doi.org/10.1038/s41434-025-00532-x
- **Shomer et al. 2025** — allele-selective antisense oligonucleotides for E246K, with a mouse
  model. https://doi.org/10.1016/j.omtn.2024.102432
- **Roy et al. 2024** — AAV9 wild-type supplementation reverses hyperactivity in R209H mice.
  https://doi.org/10.1124/jpet.124.002117
- **Cocozza et al. 2026** — AAV9 supplementation restores motor deficits in C215Y mice.
  https://doi.org/10.1186/s40478-026-02389-6

## Therapeutic approaches — small molecule

- **Larasati et al. 2022** — zinc restores GTPase activity and cellular interactions of mutant
  Gαo. The mechanistic basis for the zinc trial. https://doi.org/10.1126/sciadv.abn9350
- **Larasati et al. 2025** — first-in-human zinc acetate case report, 11-month follow-up in a
  3-year-old with G203R. https://doi.org/10.1016/j.medj.2024.07.023
- **Larasati et al. 2026** — small-molecule Gαo inhibitor from a 54,080-compound screen.
  https://doi.org/10.1042/BSR20250392

## RNA editing

- **Zheng et al. 2026** — ADAR-mediated RNA editing in CNS disorders; covers the site-directed
  editing tools (LEAPER, CLUSTER, MIRROR) and names the obstacles as blood-brain-barrier
  crossing, off-target editing and spatiotemporal control. *Abstract only.*
  https://doi.org/10.1186/s11658-026-00995-9
- **Tamizkar & Jantsch 2025** — RNA editing in disease: mechanisms and therapeutic potential.
  *Abstract only.* https://doi.org/10.1261/rna.080331.124
- **Weng et al. 2023** — harnessing ADAR-mediated site-specific RNA editing. *Abstract only.*
  https://doi.org/10.3390/ijms25010351

## Prime and base editing in the nervous system

- **Günaydin et al. 2025** — prime editing of APOE4→APOE3 throughout mouse brain using
  split-intein AAV; a blood-brain-barrier-crossing capsid given intravenously matched direct
  injection. **The closest published analogue to what this project proposes.** *Abstract only.*
  https://doi.org/10.1177/10430342251401888
- **Ji et al. 2026** — prime editing in neuropsychiatric disorders. **Read in full** (PubMed
  Central, `PMC13399103`). The barriers it names are limited efficiency in post-mitotic neurons,
  cellular heterogeneity across brain cell types, delivery, and off-target and immune safety. Its
  mechanistic account of the first of those is the single most useful thing I read for this
  project and is summarised in `docs/EDITING_LANDSCAPE.md` — dividing cells incorporate a
  template using repair processes coupled to DNA replication, which mature neurons do not run,
  leaving them dependent on maintenance repair pathways that accept new sequence poorly; the
  tighter chromatin of mature neurons compounds it. It also reports that efficient editing of
  post-mitotic neurons has been achieved in adult mouse brain, and identifies monogenic,
  high-penetrance, single-nucleotide disorders as the realistic near-term targets — which
  describes GNAO1 encephalopathy exactly. https://doi.org/10.1002/nep3.70041
- **Matuszek et al. 2025** — base editing of trinucleotide repeats in Huntington's and
  Friedreich's ataxia; AAV9 delivery with efficient CNS editing. *Abstract only.*
  https://doi.org/10.1038/s41588-025-02172-8

## Clinical trials

- **NCT07363603** — Tianasen (ASO-GNAO1), allele-specific antisense oligonucleotide. Phase 1/2,
  first-in-human, open-label, 5 children aged 1–14, intrathecal, 0.3 → 1.5 mg/kg. Recruiting
  since 9 September 2025; Veltischev Institute, Pirogov RNRMU, Moscow.
  **Enrolment criterion: confirmed c.607G>A.** https://clinicaltrials.gov/study/NCT07363603
- **NCT06412653 (ZINCGNAO1)** — oral zinc acetate, Phase 2, 13 enrolled (11 different variants),
  11 completed, Cologne. Safe and feasible; **no change in movement-disorder severity**.
  Published as **Thiel et al. 2026**, *EClinicalMedicine* 98:104092.
  https://doi.org/10.1016/j.eclinm.2026.104092
- **NCT06967727**, **NCT04950946** — natural-history registries.

## Added 28 December 2026

- **Søndergaard et al. 2026** — mother–daughter pair with a partial *GNAO1* deletion, plus a
  review of 16 individuals with suspected or confirmed haploinsufficiency. The phenotype appears
  **fully penetrant** across those reviewed, with epilepsy, mild intellectual disability or
  learning difficulties, and dystonia most common; urinary incontinence and facial dysmorphism
  proposed as previously unrecognised features. *Abstract read.* **This paper corrected the
  README and report-outline wording "mild problems late in life" — see CHANGELOG entry 17.**
  PMID 43040882. https://doi.org/10.1002/ajmg.a.70332

- **Patterson et al. 2026** — pooled screen of ~12,000 barcoded pegRNAs; five PE2 design
  parameters, with edit-to-nick distance identified in the Discussion as the most significant
  determinant in their dataset. *Full-text verified. Caveat: dataset-specific; contradicts
  Kim et al. (+1 to +14 largely unremarkable for 1-bp substitutions).*
  PMID 41208252. https://doi.org/10.1080/13816810.2025.2576786

- **Momplaisir et al. 2025** — Rap1GAP1a identified as a Gαo-GTP effector; G203E, R209H/C and
  E246G disrupt the interaction. **Full-text verified** (PMC12329598). *Variants tested: G203E,
  R209H, E246G, N242T, A221D, plus Q205L as control. E246K was not tested.*
  PMID 40615045. https://doi.org/10.1016/j.jbc.2025.110446

- **Brunori et al. 2026** — conditional G203R knock-in mouse; circuit-dependent phenotypes and
  opposite caffeine responses by circuit. PMID 41902602. https://doi.org/10.1002/mds.70276

- **Yu et al. 2023** — DeepPrime: prediction of prime-editing efficiency across systems and cell
  types. *Primary method paper.* PMID 37119812. https://doi.org/10.1016/j.cell.2023.03.034

- **Lee & Kim 2027** — protocol chapter for designing pegRNAs with DeepPrime. *Protocol, not the
  method paper.* PMID 43015539. https://doi.org/10.1007/978-1-0716-5667-9_3

## Databases

Ensembl (ENSG00000087258, Compara), UniProt P09471, gnomAD v4 and its ClinVar mirror
(11 Oct 2026), ClinGen, RCSB PDB, AlphaFold DB, UCSC Genome Browser (hg38, refGene),
Human Protein Atlas, ClinicalTrials.gov. Full attribution in `CITATION.md`.

## A note on reading depth

Of the 32 sources, several were read in full, several were read as abstracts with specific figures
or values checked, and the remainder were read as abstracts only and are marked above. Where a
number in this project comes from a paper rather than from computation, it comes from a source
marked as read beyond the abstract.
