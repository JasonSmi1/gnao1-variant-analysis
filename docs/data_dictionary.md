# Data dictionary

Every file, and what its columns mean.

## Reference files not included (too large)

| File | Size | Where |
|---|---|---|
| `hg38.2bit` | 835 MB | https://hgdownload.soe.ucsc.edu/goldenPath/hg38/bigZips/hg38.2bit |
| `refGene.txt.gz` | 8.7 MB | https://hgdownload.soe.ucsc.edu/goldenPath/hg38/database/refGene.txt.gz |

## `data/tables/`

### `gnao1_plp_missense.csv` — the 76 variants (the project's starting point)
`pos` chr16 coordinate (GRCh38) · `ref`/`alt` reference and variant base · `clinsig` ClinVar
classification · `stars` ClinVar review confidence (0–4) · `c_pos` position in the coding
sequence · `codon` codon number · `aa_ref`/`aa_alt` amino acid before and after ·
`hgvs_c`/`hgvs_p` standard variant names · `exon` which coding exon · `substitution` e.g. `G>A` ·
`is_transition` true if a base editor could in principle reverse it

### `gnao1_g203r_offtargets.csv` — the genome-wide scan (216 rows)
`chrom`, `start_1based`, `strand` location of the 20-letter match · `protospacer` the sequence
found · `pam` the two letters after it · `mismatches` how many differ from the guide ·
`A_in_window_4_8` whether an editable base sits in the editing window · `mm_positions` which
positions differ (1 = far from PAM) · `mm_pam_proximal` how many of those are in positions
11–20, where mismatches most disrupt binding · `genes`/`exonic`/`coding` RefSeq annotation ·
`editable` a candidate off-target edit

### `gnao1_conservation.csv` — per-residue conservation (354 rows)
`residue`, `human_aa` · `ortho_n`/`ortho_identical`/`ortho_frac` how many of the 12 orthologues
cover and match this position · `para_n`/`para_identical`/`para_frac` same for the 15 human
paralogues · `hotspot` does a pathogenic variant hit this residue · `invariant_ortho` identical
in every orthologue that covers it

### `gnao1_therapeutic_routes.csv` — which tool reaches which variant (76 rows)
`route` one of *ADAR (RNA) or base editor*, *base editor only*, *prime editing only*

### `gnao1_pegrna_designs.csv` — prime-editing designs (42 rows)
`spacer_patient_allele` the 20-letter guide, **matched to the patient's sequence, not the
reference** · `pbs` primer binding site · `rtt` reverse-transcription template, encoding the
correction · `pegRNA_3prime_extension` RTT + PBS, the piece you order · `nick_to_edit_nt`
distance from the nick to the edit · `edit_in_spacer`/`edit_in_pam` whether the design is
inherently allele-selective · `pe3_nick_options` available second-nick sites ·
`verified_restores_reference` the simulation passed

### `gnao1_adar_addressable.csv` / `gnao1_adar_premrna_bystanders.csv` / `gnao1_adar_accessibility.csv`
The 12 RNA-editable variants. `nearest_damaging_nt` distance to the nearest neighbouring base
whose accidental editing would damage the protein · `branchpoint_A_in_reach` a splicing signal
lies within reach · `mean_p_unpaired_+/-5nt` how accessible the site is in mature mRNA ·
`pre_mean_p_unpaired` the same in unspliced pre-mRNA · `best_access` the more favourable of the two

### `gnao1_glycine_crowding.csv` — the control that refuted the steric claim (12 rows)
`nearest` distance to the closest atom from a modelled side-chain position · `n_within_5/6/8`
atom counts at increasing radius · `carries_pathogenic_variant`

### `gnao1_base_editing_feasibility.csv`

Per-variant guide search across 7 nucleases. **Two sequence columns, and the difference between
them matters:**

`spacer_patient_allele` — **the 20-mer to order.** Matched to the patient's sequence. For a base
editor the patient's allele is what supplies the substrate, so this is the guide that targets the
disease allele · `protospacer_reference_genome` — the same 20 bases as they appear in the
reference genome, carrying the **healthy** base at the target position. Useful for checking the
locus; **not** an oligo to order. The two differ at exactly one position in all 34 editable rows ·
`pos_in_window` which of positions 1–20 holds the target base · `bystanders_4_8` other editable
bases in window 4–8, **counted on the patient allele** · `canonical_window` whether the target
falls in positions 4–8 rather than the extended 3–9 · `editor_class` ABE or CBE ·
`deaminase_strand` which strand the deaminase acts on · `n_valid_guides` how many of the scanned
enzyme/position combinations worked · `best_nuclease`, `best_pam`, `best_pam_pattern` the
preferred enzyme and its PAM

### Others

`gnao1_bystander_summary.csv` whole-window translation outcomes ·
`gnao1_cpg_analysis.csv` CpG-deamination status · `gnao1_allele_discrimination.csv` variants
creating a mutant-only PAM · `gnao1_clinvar_*.csv` the raw and annotated ClinVar records ·
`gnao1_hotspot_residues.csv` the 51 affected residues · `gnao1_structural_distances.csv`
measurements on 6K41 · `gnao1_pdb_entries.csv` the 91 structures mapping to this protein ·
`gnao1_anchored_alignment.json` the alignment behind the conservation figure ·
`verification_results.csv` and `citation_check.csv` the audit outputs

## `data/sequence/`
`gnao1_genomic.fa` chr16:56,191,489–56,357,444 · `gnao1_sequences.json` coding sequence and
protein for both isoforms · `gnao1_maps.json` the genome↔CDS coordinate maps and exon table ·
`gnao1_ensembl_gene.json`, `gnao1_canonical_structure.json` the Ensembl records

## `structures/`
`6K41.cif` cryo-EM, 2.9 Å — chain A is Gαo, B and G are Gβγ, R is the receptor, H is a
crystallisation helper. **Contains no nucleotide.** Gaps at residues 54–183, 235–241, 279–284.
`AF-P09471-F1.cif` AlphaFold v6, mean pLDDT 94.5, all 354 residues, no gaps — a prediction.
