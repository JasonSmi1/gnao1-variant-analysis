# YASARA and BLASTP

This is the hands-on part of the proposal that I could not do from a keyboard, written up so
you can walk straight into it. It also tells you exactly which of my numbers to check, because
several of them deserve checking.

---

## Part 1 — Why this matters more than it did yesterday

My structural explanation for the disease **failed two tests**. That turns your YASARA work from
a box-ticking exercise into the part of the project that actually answers something.

What I claimed: arginine at position 203 "jams a hinge."

What the structure says:

| Test | Result |
|---|---|
| Does the backbone require glycine? | **No.** φ −71.3°, ψ −23.4° — any residue could sit there |
| Is there no room for a side chain? | **No.** 14 atoms within 6 Å, against a median of 21 |

Gly203 is the **second roomiest** of the twelve glycines resolved in this structure.

What the structure *does* show is three charged groups clustered nearby:

| Residue | Distance from where a side chain would start | What it is |
|---|---|---|
| **Lys46** NZ | 3.69 Å | the P-loop lysine that grips the phosphates |
| **Asp201** OD2 | 3.76 Å | the D of the `DVGG` motif |
| **Arg206** NH2 | 4.72 Å | another positive charge |

**But here is the catch, and it's your opening:** PDB 6K41 is **nucleotide-free**. The only
non-protein component in the entire file is `CZX`, a ligand bound to the receptor in a different
chain. The GTP that this motif exists to sense **is not there.**

So my crowding measurement was taken in an empty active site. It may badly understate the real
situation.

**Update, 28 December 2026 — read this before you start.** It is worse than nucleotide-free:
6K41's entire helical domain (60–180) is unmodelled, so one wall of the pocket is absent, and
the complex is in the receptor-opened state. **Do not superpose a nucleotide-bound relative onto
6K41 and measure from that** — it was tried, and 6K41's Gln205 lands 13.4–14.6 Å from the
γ-phosphate against 6.05 Å measured inside Gαi1 itself. A better fit does not help.

Two things to carry into YASARA instead. First, the Gαo→Gαi1 mapping is **not** a uniform −1:
it is 0 for 1–118, −1 for 120–312, 0 for 313–354, so Gly203 → Gly202 but Ser47 → Ser47. Second,
the open question is no longer "does the nucleotide fill the space" — it does; the backbone
there is 3.59 Å from a γ-phosphate oxygen. **The question left for you is where an arginine
rotamer at 203 actually points, and whether it clashes.** That is the cheapest open item in the
project, and you are the one positioned to answer it.

---

## Part 2 — Files, and which structure to use

In `structures/`:

| File | What it is | Use it for |
|---|---|---|
| `6K41.cif` | cryo-EM, 2.9 Å, Gαo bound to a receptor and Gβγ | the real experimental geometry |
| `AF-P09471-F1.cif` | AlphaFold prediction, mean pLDDT 94.5 | all 354 residues, no gaps |

**Chain A is Gαo.** Chains B and G are Gβ and Gγ; chain R is the receptor; chain H is a
crystallisation helper. Author numbering matches UniProt, so residue 203 in the file *is*
Gly203 — no offset arithmetic needed. I verified this.

**Watch out:** 6K41 has unmodelled gaps at residues 54–183, 235–241 and 279–284. The helical
domain swings away when the protein docks onto a receptor, so it isn't resolved. If a residue
you want is missing, that's why — switch to the AlphaFold model, but label it as a prediction.

---

## Part 3 — The YASARA session, step by step

The proposal names YASARA Structure. YASARA **View** (the free tier) will let you load, inspect
and measure, but energy minimisation and molecular dynamics need Structure or Dynamics. Check
which tier the course gives you before planning the MD run.

Menu wording shifts between versions, so I've described what to do rather than guessing exact
click paths. The YASARA manual's index is reliable; search it for the operation name.

### Step 1 — Load and orient

1. Load `6K41.cif`.
2. Hide every chain except **A**. The receptor and Gβγ will otherwise bury the site.
3. Find residue 203. Display it and its neighbours as sticks.

### Step 2 — Reproduce my measurements (do this before anything else)

This is your check on me. If your numbers disagree with mine, mine are the suspect ones.

Measure the distance from the **Cα of Gly203** to:

- **Lys46 NZ**
- **Asp201 OD2**
- **Arg206 NH2**

My values are measured from a *virtual Cβ* — a modelled side-chain starting point, not an atom
that exists in the file, since glycine has no Cβ. So **your Cα distances will be larger than my
numbers by roughly 1–1.5 Å.** That is expected, not a discrepancy. What should match is the
*ranking*: Lys46 closest, then Asp201, then Arg206.

Also measure **Gly203 Cα to the P-loop** (residues 40–48) and confirm it is in the 4–5 Å range.

### Step 3 — Build the mutant

1. Swap Gly203 → Arg.
2. Let YASARA pick an initial rotamer, then **look at it**. Rotate. Where does the guanidinium
   group end up? Note which residues it points at.
3. Run an energy minimisation (this needs Structure/Dynamics).
4. Measure again: how close does the arginine's guanidinium nitrogen get to **Lys46 NZ**?

**The number to report:** if the two positive groups end up within ~4 Å, that is electrostatic
repulsion in the active site and supports the charge hypothesis. If the arginine simply swings
away into open space, the charge story weakens too, and you've shown something real.

### Step 4 — The nucleotide problem (the interesting part)

6K41 has no GTP. To ask whether the site is really roomy you need a nucleotide-bound structure.

**This is not a quirk of 6K41 — it is the whole dataset.** Of the 91 PDB entries that map to
Gαo, **90 are cryo-EM receptor complexes** and the 91st is also a receptor structure. In a
receptor-bound complex the G protein is nucleotide-free *by design*; that empty-pocket state is
exactly what those experiments are built to trap. So there is very likely **no nucleotide-bound
Gαo structure to use**, and you have to borrow one from a relative.

> I could not confirm this against the live PDB search — the structure-lookup requests are
> refused in my session, and my saved entry table records ligands for only 3 of the 91 entries.
> **Check it yourself at [rcsb.org](https://www.rcsb.org/)**: search Gαo / GNAO1 filtered by
> ligand GDP, GTP or GSP. If a nucleotide-bound Gαo structure does exist, use it and skip the
> paralogue step entirely. This is a two-minute job for you and impossible for me from here.

**Which relative to borrow.** Gαi1 (UniProt **P63096**) is the classic nucleotide-bound system.
Be precise about how similar it is — I got this wrong on the first pass and had to correct it:

| Residues | GNAO1 | GNAI1 | |
|---|---|---|---|
| 197–199 | `FRL` | `FKM` | **differs at 198 and 199** |
| **200–211** | `FDVGGQRSERKK` | `FDVGGQRSERKK` | **identical** |

So Gαi1 is identical to Gαo across the whole `DVGG` motif and the twelve residues from 200 to
211 — which is the stretch you care about — but **not** at 198–199. Superpose over the motif
region, not over a window starting at 197.

Then look at where the phosphates land relative to position 203. **That one picture is worth a
whole page of your report**, and it directly tests my claim about room.

### Step 5 — If you get to molecular dynamics

Keep it short and honest — the proposal says *introductory*. A few nanoseconds on wild-type and
a few on mutant is enough for a 1-credit study.

What to record: RMSD over time for both, and whether the **P-loop (40–48)** and **switch II
(201–219)** move differently between them. Report that it's short, and that short simulations
cannot settle a mechanism. An honest negative here is worth more than an overstated positive.

---

## Part 4 — BLASTP

The proposal lists BLAST among the required tools and I used Ensembl Compara instead, which is
a curated orthologue database rather than a sequence search. Compara is better for what I did —
but it isn't BLAST, and you should close that gap yourself. It takes about fifteen minutes.

### What to run

1. Go to NCBI BLAST and choose **blastp**.
2. Query: the human Gαo protein sequence. It's in `data/sequence/gnao1_sequences.json` under
   `GNAO1-201_canonical` → `prot`, or fetch UniProt **P09471** directly.
3. Database: **RefSeq Select proteins** or **nr**.
4. Run it twice:
   - **Organism filter = Drosophila melanogaster** — to show the fly protein is a genuine match
   - **No filter, top 100 hits** — to show the Gα family relationship

### What to look for, and what to report

- The **percent identity and E-value** for the fly hit. My alignment found the fly protein is
  exactly 354 residues, same as human, with `DVGGQ` identical. BLAST should agree.
- The **alignment around residue 203**. Confirm the glycine is conserved in the BLAST alignment,
  independently of my method.
- In the unfiltered run, the top hits should be the **other human Gα proteins** — GNAI1, GNAI2,
  GNAI3, GNAZ. That is the paralogue family from my analysis, found a different way.

Two independent methods agreeing is a real methods paragraph. Say in your report that you used
both, and that they agreed.

---

## Part 5 — Questions your model can answer that mine can't

Ranked by how much they'd add.

**1. Does the nucleotide fill the space I measured as empty?**
The direct test of my failed steric hypothesis. Superpose a nucleotide-bound relative, measure
the phosphate-to-203 distance. *Best single thing you could do.*

**2. Where does the arginine side chain actually point?**
I could only place a virtual Cβ. A real rotamer, minimised, tells you whether it reaches Lys46
or swings clear. *Directly tests the charge hypothesis.*

**3. Does the mutation change how switch II moves?**
Switch II (201–219) is the part that changes shape when the switch flips. Comparing its motion
between wild-type and mutant in a short MD run is exactly the kind of question MD is for.

**4. What about Gly204?**
`DVGG` has *two* glycines. 204 also carries pathogenic variants and sits in a more crowded spot
than 203 (20 atoms within 6 Å, against 14). Modelling both would tell you whether they break the
protein the same way — nobody in this project has asked that.

**5. Does the salt bridge between Arg209 and Glu246 behave differently?**
In 6K41 these are 8.3 Å apart — too far to be bonded, because the structure is nucleotide-free.
Both residues are mutation hotspots. Does that bridge close when the nucleotide is present?

---

## Part 6 — Honest notes for your methods section

- Say you used **both** Ensembl Compara and BLASTP, and that they agreed.
- Say the cryo-EM structure is nucleotide-free and name that as a limitation.
- Say the virtual-Cβ measurement is a modelled position, not an observed atom.
- If your MD run is short, say how short. Reviewers forgive short; they don't forgive silent.
- If your YASARA numbers disagree with mine, **report yours** and say so. You measured
  directly; I measured from a construction.

---

## Part 7 — The one-sentence version for your mentor

> The computational work identified a single correctable base and showed the healthy gene copy
> is chemically invisible to the editor — but it also showed the textbook steric explanation for
> why this residue matters is not supported by the available structure, and the structure that
> could settle it is one I still need to model.
