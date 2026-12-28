# Outline for the 2–3 page final report

You have roughly 1,200–1,600 words. That is not many. The single biggest risk to this report is
**trying to fit everything in** — the repository holds far more than a 1-credit report should
carry.

Pick one spine and let everything else be appendix:

> *The same chemistry that keeps producing this mutation in unrelated children is the chemistry
> a base editor runs backwards — and the healthy copy of the gene has no base for that editor
> to touch.*

Ranked findings are in `docs/FINDINGS_RANKED.md`. Use Tier 1 and Tier 2 only.

---

## 1 · Introduction (~250 words)

- *GNAO1* encodes Gαo, a self-resetting molecular switch, among the most abundant proteins in
  the brain. Dominant variants cause developmental and epileptic encephalopathy 17.
- The asymmetry that makes treatment thinkable: ClinGen rates haploinsufficiency as having
  **little evidence**, while gnomAD shows strong missense depletion (Z = 6.10, 166 observed vs
  478.7 expected). Losing a copy causes childhood-onset epilepsy, mild intellectual disability and dystonia,
  apparently fully penetrant (Søndergaard et al. 2026, PMID 43040882); carrying a broken copy
  causes developmental and epileptic encephalopathy. The asymmetry is real but is one of degree.
  ClinGen's rating predates Søndergaard et al. 2026 and may be revisited.
- End with the question: *which single pathogenic variant, if any, could be corrected cleanly,
  and why that one?*

## 2 · Methods (~250 words)

- GRCh38; transcript ENST00000262493.12 / NM_020988; **CDS rebuilt from the exons and verified
  against Ensembl's own CDS and protein.** Say this — it's why your coordinates are trustworthy.
- ClinVar via gnomAD (11 Oct 2026): 566 records → 76 pathogenic/likely-pathogenic coding
  missense SNVs on 51 residues.
- Seven Cas enzymes scanned; **every** edit the editor could make in the window was translated.
- Conservation: Ensembl Compara orthologues and paralogues, aligned pairwise to human Gαo
  (BLOSUM62), anchored to human numbering. **Add your BLASTP run here.**
- Off-target: both strands of the GRCh38 primary assembly, ≤4 mismatches, NG PAM.
- Structure: PDB 6K41 (cryo-EM, 2.9 Å) and AlphaFold AF-P09471-F1.
- **Your YASARA methods: model preparation, minimisation protocol, MD length.**

## 3 · Results (~600 words — the bulk)

**3.1 Where the variants sit.** 13 of 22 hotspot residues within 8 Å of the P-loop; Gly203 is
4.2 Å from it, and is the third residue of `DVGG`, the motif every GTPase uses to sense whether
its fuel still carries a phosphate.
→ *Figure: variant map*

**3.2 Evolution has never allowed this to change.** Gly203 identical in 10 of 10 covering
orthologues (human to nematode) and all 15 human paralogues. Variant-carrying residues invariant
88.2% vs 68.3% (Fisher OR 3.48, p = 0.0026, two-sided); paralogue identity 0.852 vs 0.513
(p = 2.4 × 10⁻¹¹, Mann–Whitney, two-sided).
→ *Figure: conservation*

**3.3 One variant is cleanly correctable.** Of 76, 42 are transversions no base editor can reach.
Of the rest, c.607G>A is cleanest: SpCas9-NG, PAM `TG`, guide `5'-GACGTCAGAGGCCAGCGATC-3'`,
target at position 7, **zero bystanders**. No combination of window edits produces a third protein.

**3.4 Why the correctable variants are the common ones.** 10 of 76 sit at CpG sites with the
deamination signature; **all 10 are base-editable**, against 24 of the other 66.

**3.5 The healthy allele has no editable base.** Genome-wide, the nearest match is the patient's
own wild-type copy — window reads `GTCGG`, no adenine. Zero sites at 2 mismatches; 18 at 3, one
coding (*POU6F1*).
→ *Figure: off-target profile*

**3.6 Your YASARA result.** Where the arginine side chain goes, and what the MD showed.

## 4 · Discussion and limitations (~300 words)

- Interpret rather than repeat. The claim: recurrence and correctability share a cause, so effort
  spent here reaches a disproportionate share of patients.
- **Include at least one thing that went against you.** Candidates, strongest first:
  - the structural mechanism failed two tests (`CHANGELOG.md` entry 3)
  - off-target mismatches are **not** concentrated near the PAM where they'd be protective
    (1.50 of 3, against a chance value of 1.5)
  - the RNA-editing route reaches fewer patients than base editing, not more
- State plainly: nothing tested in a cell; off-targets are predictions; mismatches only, no
  bulges; guide-independent editing invisible to any sequence method; delivery unaddressed.
- **Close here:** an allele-specific antisense trial has been enrolling since September 2025 with
  **c.607G>A as its entry criterion** (NCT07363603). You selected that variant from the database
  independently. Say so plainly and without overclaiming — convergence is evidence the reasoning
  was sound, not evidence the design works.
- One line: computational findings are predictions, not experimental proof.

## Figures — pick three

1. **Conservation** — the most visually convincing
2. **Off-target profile** — carries the central surprise
3. **Your YASARA wild-type vs variant** — your own work, and the examiner will look for it

The variant map and routes figure go to the presentation or an appendix.

## Things to resist

- Don't put the prime-editing table in the report. It's 42 rows and it's a repository artifact.
- Don't explain all three editing technologies. Explain the one you used.
- Don't hedge every sentence. Say the limitation once, clearly, in section 4.
