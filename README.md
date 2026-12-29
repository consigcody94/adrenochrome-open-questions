<div align="center">

# Adrenochrome: the open questions

### What the literature actually settled, where it stops, and which gaps a computer can close

<p>
<img alt="status" src="https://img.shields.io/badge/status-research%20notes-8a9bab?style=flat-square">
<img alt="python" src="https://img.shields.io/badge/python-3.12%2B-b2182b?style=flat-square">
<img alt="deps" src="https://img.shields.io/badge/deps-numpy%20·%20scipy%20·%20matplotlib-d9a441?style=flat-square">
<img alt="licence" src="https://img.shields.io/badge/licence-MIT-2b2118?style=flat-square">
</p>

<samp>
<b style="color:#8a9bab">adrenaline</b> &nbsp;→&nbsp;
<b style="color:#c2708a">semiquinone</b> &nbsp;→&nbsp;
<b style="color:#b2182b">adrenochrome</b> &nbsp;→&nbsp;
<b style="color:#d9a441">adrenolutin</b> &nbsp;→&nbsp;
<b style="color:#2b2118">dark products</b>
</samp>

</div>

![the cascade](results/fig0_cascade.png)

---

Adrenaline left in the air turns pink, then red, then brown. Vulpian noticed it in
1856. Green and Richter named the red compound in 1937. Hoffer, Osmond and Smythies
built a theory of psychosis on it in 1950s Saskatchewan, and the theory did not
survive. The compound stayed, as a stabilised haemostatic drug, as the basis of a
superoxide dismutase assay cited thousands of times, and as a genuinely unresolved
piece of redox biology.

This repository maps what is still open, and separates the questions a simulation
can answer from the ones that need a bench.

> **This is not about the conspiracy theory.** Adrenochrome is an ordinary oxidation
> product of adrenaline. There is no evidence anyone has ever obtained it from
> people, and the chemistry here is part of why: it is unstable, it sits at
> picomolar levels in plasma if it is there at all, and a human adrenal gland holds
> a few milligrams of the precursor. No preparation method, dose, route or source
> appears anywhere in this repository. Nothing here is medical advice.

**→ Read the full map: [`Open-Questions.md`](Open-Questions.md)**

---

## The ten questions at a glance

How open each question is, and whether a computer can touch it. "Computable"
never means solved: it means a calculation would move the question, with the
limits stated in each entry.

| # | Question | How open | Simulation |
|:--|:---|:---|:---|
| **1** | What is adrenolutin's real extinction coefficient, and is the 347 nm assay calibrated? | Wide open | ◆◆◆ Computable |
| **2** | Does adrenochrome form in a living body in any meaningful amount? | Open, badly posed before | ◆◆◇ Partly |
| **3** | Why clear → pink → red → dark, and what is the dark end? | Partly settled | ◆◆◆ Computable |
| **4** | How fast does it decompose, and were the 1950s labs testing the same thing? | **Open, 73-fold gap** | ◆◆◆ Computable |
| **5** | What controls the autoxidation: oxygen, pH, metals, the semiquinone? | Partly settled | ◆◆◇ Partly |
| **6** | Does the aminochrome glutathione story carry over? | **Answered here: no** | ◆◆◇ Partly |
| **7** | Redox behaviour with glutathione and ascorbate | Open | ◆◆◆ Best value |
| **8** | Why does carbazochrome work, or not? | Open | ◇◇◇ Lab only |
| **9** | Does adrenochrome bind anything in the brain? | Barely studied | ◆◇◇ Weakly |
| **10** | If it got into a body, what would happen? | **Mapped here** | ◆◇◇ Weakly |

---

## The finding that answers the question people actually ask

Everything about what adrenochrome would do in a body comes down to two charts.

![the gap and the enzymes](results/fig8_exposure_gap.png)

**Left: the gap.** Every concentration in the published record on one logarithmic
scale. The modelled plasma level sits at 9 to 181 pM. The most sensitive effect
anyone has reported is at 3.6 µM. Between them is a band nearly **20,000 times
wide in which nothing has ever been observed**, and the serious damage sits
further out still, five to seven orders of magnitude above anything a body
reaches. That is wider than the gap between a normal dose of most medicines and
a fatal one.

**Right: a correction this repository made to itself.** The protective enzyme
everyone cites, glutathione transferase M2-2, is **235 times less active on
adrenochrome than on aminochrome**, and DT-diaphorase, the other famous one, has
no measurable activity on adrenochrome at all. Both are defences against a
different molecule. The real one is **quinone reductase 2**, which is specific
for adrenochrome, has been crystallised with it bound, and runs near the
diffusion limit, meaning close to every collision produces a reaction.

---

## Three findings that came out of running the numbers

Everything below is arithmetic on *other people's published measurements*, carried
forward through a lumped kinetic model. No new experiment. The point of the exercise
is that the published numbers do not all agree with each other.

### 1. Withdrawn: "two published extinction coefficients cannot both be right"

**This was the headline finding and it was wrong.** It is left here, marked, rather
than deleted, because a repository about numbers travelling without their
conditions should not hide its own instance of that.

Closing the mass balance on the 2023 alkaline kinetic run gives an effective
molar absorptivity at 347 nm of about **3 520 M⁻¹cm⁻¹**. That figure was set
against a published **140 000 M⁻¹cm⁻¹** at 311 nm and the 40-fold gap called a
contradiction. Then the paper reporting the 140 000 was read, in the Russian
original, and it says three things the secondary sources had dropped:

<div align="center">

| what was assumed | what the paper says |
|---|---|
| a measured extinction coefficient | a component spectrum fitted to a mixture |
| plain alkaline autoxidation | autoxidation **in the presence of sulfite** |
| adrenolutin | "**presumably** adrenolutin"; may be an individual compound "or" not |

</div>

And the decisive point: the paper shows **three products absorbing at 347 nm at
the same time**. A mass balance dividing total 347 nm absorbance by total
adrenaline therefore returns a mixture average, not any one compound's ε. That
alone explains the low figure without anybody's published number being wrong.
The 2022 abstract states that its results "explain the contradictions in the
results of various authors". The contradiction had already been diagnosed, in the
paper that had not been read.

What is actually open is narrower and still real: **nobody's measurement of
adrenolutin's ε on isolated material is traceable in anything read here.** Heacock
and Mahon (1958) report none and defer to Lund (1949), which is paywalled. The
assay calibration question stands; the contradiction does not.

Band ratios do not cover a factor of forty. Reconciling them would need only ~2.5%
of the adrenaline to finish as adrenolutin, which the group's own chromatography
contradicts. Decades of 347 nm assay work sit on top of this.

### 2. The 1958–63 "no adrenochrome in blood" results settle nothing

They are cited as though the question was closed. The arithmetic says the assay
could not have answered it either way.

<div align="center">

| | concentration | |
|---|---|---|
| predicted plasma steady state | **9 – 181 pM** | from the published rate law at pH 7.4 |
| best 1959 assay, methods-section limit | **1.09 nM** | **6–121× too insensitive** (28× mid-range) |
| modern LC-MS/MS, *stable derivative* | **0.63 nM** | only **16×** short, 1.2 orders, not four |

</div>

The asymmetry is the interesting part: the stable derivative is quantified in human
plasma as a matter of routine, and the parent compound never has been. Nobody
appears to have tried with a modern instrument.

![pH scaling](results/fig3_ph_scaling.png)

### 3. A hundred-fold contradiction in the literature turns out to be two reactions

Two numbers for adrenochrome's lifetime have sat in the literature since 1963,
apparently irreconcilable:

<div align="center">

| source | conditions | lifetime |
|---|---|---|
| Green & Richter 1937 | pH 7.3, 37 C, red colour gone | **35 min** |
| Heacock & Mattok 1963 | water, 35 C, rearrangement | **56.6 h** |

</div>

Heacock and Mattok measured the rearrangement in two media, which is enough to
fit a hydroxide-catalysed rate law and extrapolate it to Green and Richter's
exact conditions. It predicts a rearrangement half-life of **42.8 hours**. They
watched the colour vanish in **35 minutes**: a factor of **73** that nobody
appears to have accounted for.

![two pathways](results/fig7_two_pathways.png)

Three explanations survive, and this project does not settle between them:

1. **A parallel oxidative route** to melanin, which Green and Richter describe
   in the same paragraph.
2. **General base catalysis** of the rearrangement by buffer. Heacock and Mattok
   used NaOH only and could not have seen it; the earlier polarographic work
   they cite was run in phosphate.
3. **A loose endpoint.** "The red colour disappears in 35 min" is a visual note
   in a qualitative paragraph, not a kinetic measurement.

Only if (2) is absent does the arithmetic bound the non-rearrangement share at
**98.6%**, so that figure is an upper bound, not a result.

**What would settle it is cheap:** follow the 480 nm band at pH 7.3 and 37 C
under nitrogen and under air, in phosphate and in a non-catalytic buffer. Four
stopped-flow runs, one afternoon, and a number missing since 1937 exists.

**Earlier versions of this section were wrong twice**, and both are on the record
in [Open-Questions.md](Open-Questions.md). The first said the red never appears.
The second claimed the colour model predicted Heacock and Mattok's 309 minutes to
within 7%, which compared a requirement derived at pH 7-8 against a measurement
at pH 9.93.

### The colour, computed from the chemistry

Nobody mixed anything to produce these. The four species' absorption spectra are
built from published peak positions and extinction coefficients, combined through
the kinetic model, then converted to colour through the CIE 1931 standard
observer: the same arithmetic a camera maker uses to decide what a sensor should
record.

![species spectra](results/fig4_species_spectra.png)

Run that forward in time and the strip below is what a vial would look like at
each moment. The red that the whole story is named after turns out to be a narrow
window, not a resting state.

![colour strips](results/fig5_colour_strips.png)

The parameter plane shows where a visible red is possible at all, and the
answer is consistent with the above: not at neutral pH in air.

![red regime](results/fig6_red_regime.png)

---

## The model everything else rests on

A four-pool kinetic model, fitted to published absorbance data and checked
against an independently reported initial rate. The model reproduces that rate to
**1%** (8.61e-7 against 8.7e-7 M/s), which is the only reason the extrapolations
above are worth anything.

![kinetics](results/fig1_kinetics.png)

---

## And one result about method

A rising absorbance curve at a single wavelength cannot count the steps in the
mechanism it came from. Fitting sequential chains of varying length to a simulated
347 nm trace with 2% noise:

<div align="center">

| hidden steps | RMSE | × the noise |
|:---:|:---:|:---:|
| 1 | 0.01516 | 1.84 |
| 2 | 0.01116 | 1.36 |
| 3 | 0.00940 | 1.14 |
| 5 | 0.00817 | 0.99 |
| 8 | 0.00802 | 0.98 |

</div>

One step is distinguishable. **Three, five and eight are not**: the RMSEs span only
1.17×, all at or below the noise floor. Two careful laboratories watching the same
colour develop could report different mechanisms, and neither be careless. That is a
formal explanation for a reproducibility failure that is usually explained with
much more dramatic machinery.

![identifiability](results/fig2_identifiability.png)

---

## In plain English

Four things came out of this that are worth stating without jargon.

**1. I thought I had found a contradiction, and I had made one.** The claim was
that three of one research group's published numbers could not all be true at
once, off by a factor of 33 to 39. Then I read the original paper, in Russian,
instead of trusting summaries of it. Two of those "three numbers" were measured
with a preservative in the solution that changes the chemistry, were worked out
by fitting a model rather than measured directly, and were labelled "presumably"
by the authors themselves. On top of that, the paper shows three different
substances all soaking up light at the wavelength I was treating as belonging to
one. My arithmetic was fine. What I claimed it proved was not. The honest
residue is smaller and still worth saying: **nobody seems to have a traceable
modern measurement of how strongly this compound absorbs light**, which matters
because assays are calibrated with that figure.

**2. Nobody actually knows how long adrenochrome lasts, and two famous papers
disagree by a factor of a hundred without anyone noticing.** In 1937 Green and
Richter watched its red colour disappear in **35 minutes**. In 1963 Heacock and
Mattok measured it decaying with a half-life of **56 hours**. Both papers are
careful, both have been cited for decades, and the numbers have sat side by side
ever since.

Heacock and Mattok measured their reaction in two different liquids, which is
just enough to work out how its speed depends on acidity and predict what it
would have been under Green and Richter's exact conditions. The answer is
**43 hours**, against their 35 minutes. So the disagreement is real and it is
large.

Why? Possibly because adrenochrome can do two separate things: quietly rearrange
into a yellow compound, or get oxidised into dark melanin-like gunk. If so, the
1963 paper measured one reaction and the 1937 paper measured the total, and
neither is wrong. But there are two duller explanations I cannot rule out: the
1963 team used only one kind of alkali, so a different buffer might speed their
reaction up more than their data can show; and "the colour disappears in 35 min"
was someone's note of when the red looked gone, not a measurement.

What makes this worth saying is that **the experiment to settle it takes an
afternoon**. Watch the colour fade at body temperature under nitrogen and under
air, in two different buffers. Under nitrogen the oxidation cannot happen, so
whatever is left is the rearrangement. Four runs, and a number that has been
missing since 1937 would exist.

**3. Two 1950s laboratories could both have been careful and still disagreed.**
A long-running argument about this chemistry is whether the reaction runs in
three steps, five, or eight. Fitting all those possibilities to a single
absorbance curve shows that **three, five and eight are indistinguishable** 
the differences between them are smaller than ordinary experimental noise. One
step is distinguishable; beyond that you are reading tea leaves. So two
competent labs watching the same solution could publish different mechanisms
without either of them being sloppy. That is a much duller explanation for a
famous disagreement than the ones usually offered, and it is probably the right
one.

**4. The scariest-sounding part of this story has a number attached, and the
number is about a million.** Adrenochrome and its close cousin aminochrome really
are toxic to cells, and the damage is specific and well documented: wrecked
mitochondria, blocked protein recycling, tangled cytoskeleton. So the obvious
worry is real. But every single one of those effects was measured at
concentrations between 3.6 and 280 micromolar, and the chemistry in this report
predicts a blood level of 9 to 181 **pico**molar. That is a gap of roughly five to
seven orders of magnitude, wider than the gap between a normal dose of most
medicines and a fatal one.

Three other things fell out of reading that literature properly. First, the
chemical step that makes adrenochrome is the step that *stops* the damage: the
dangerous molecule is the open-ring form just upstream, which attacks proteins,
and adrenaline's version closes its ring **140 times faster** than dopamine's,
which is exactly why adrenaline is less toxic to cells than dopamine. Second, this
class of compound physically cannot spread between cells, because it is destroyed
or bound where it is made, so researchers model it as a single-cell problem.
Third, the body makes two specific enzymes that neutralise it, one inside the
vulnerable cells and one delivered to them by neighbouring cells. That is why
people reach old age with those cells intact while making this compound inside
them every day.

What is genuinely unresolved is narrower and more interesting: the real hazard
isn't the stable red compound but what happens when something **reduces** it back
to a radical, and nobody has measured that properly for adrenochrome itself. Three
labs argued about its effect on heart tissue in the 1980s and 1990s and the
argument was dropped rather than settled.

**5. "They looked for it in blood and found nothing" was never evidence.** In
the late 1950s and early 1960s, researchers tested blood for adrenochrome, found
none, and the theory built on it collapsed. But working out what the chemistry
predicts the blood level would be, and comparing it against the detection limit
the era's best assay actually states in its methods section, that assay was
between **6 and 121 times too insensitive**, about 28 times at the middle
estimate. It could not have detected the predicted amount if it had been there.
(An earlier version of this README said 2 850 times, using a figure from a 1963
trade-press remark instead of a methods section. The real limit is 100 times
better and the margin is correspondingly tighter.) Even the
best modern method is still about 16 times short. This does not mean
adrenochrome *is* in blood: the honest position is that the question was never
properly tested, and still has not been.

**None of this is new chemistry.** Every one of these came from re-reading
numbers other people published and checking whether they agree. That is worth
doing and apparently had not been done, but it is arithmetic and modelling, not
discovery. Points 1 and 4 are the ones a working scientist might actually care
about.

---

## The molecules, in three dimensions

Ball-and-stick models built from real coordinates (RDKit ETKDGv3 embedding
followed by MMFF94 optimisation) and path-traced with
Bob, a headless modeller and path tracer. Nothing here is drawn by hand or by an
image model: every atom position comes from the force field and every bond from
the molecular graph, so the structures are chemically correct rather than
merely decorative.

<div align="center">

| <img src="models/adrenaline.png" width="235"> | <img src="models/adrenochrome.png" width="235"> | <img src="models/adrenolutin.png" width="235"> | <img src="models/carbazochrome.png" width="235"> |
|:---:|:---:|:---:|:---:|
| **Adrenaline**<br><sub>C₉H₁₃NO₃ · colourless</sub> | **Adrenochrome**<br><sub>C₉H₉NO₃ · the red</sub> | **Adrenolutin**<br><sub>C₉H₉NO₃ · the gold</sub> | **Carbazochrome**<br><sub>C₁₀H₁₂N₄O₃ · the medicine</sub> |

</div>

Note the middle pair: **adrenochrome and adrenolutin are isomers**, C₉H₉NO₃
both. The rearrangement that turns red into gold moves atoms around without
adding or losing any. Carbazochrome, on the right, is a genuinely different
compound, the semicarbazone, and the one that is an ordinary medicine. The
three are constantly confused in writing about this subject; they are not
interchangeable, and the 1954 Boston attempt to reproduce the Saskatchewan
results used the semicarbazone.

Each model is in [`models/`](models/) as a `.pipe` source, a `.glb` for
three.js or Blender, and a `.stl` that GitHub will preview in the browser 
click any `.stl` to rotate it.

---

## The honest part

A document like this has one standard failure mode: promising that computation can
answer questions it cannot. So every question in [`Open-Questions.md`](Open-Questions.md)
carries an explicit verdict.

<div align="center">

| verdict | meaning |
|---|---|
| **Computable** | a simulation produces a number that changes what a careful reader believes |
| **Partly computable** | narrows the possibilities, cannot close the question |
| **Consistency check only** | tests whether the literature hangs together, valuable, but it tests papers, not nature |
| **Lab only** | no amount of computation helps |

</div>

> **A docking score is not evidence of a drug effect.** Docking ranks poses, badly,
> with scoring functions fitted to training sets that look nothing like small
> redox-active quinones. Where this repository says "computable" about a binding
> question, it means free-energy methods with error bars against a known positive
> control, and even then the output is a hypothesis to be tested, not a finding.

Six things on the list need a laboratory and will not yield to any amount of compute:
detecting the compound in human plasma, characterising the dark polymer, measuring
decomposition products across pH, establishing whether it binds anything in the
brain, determining whether carbazochrome works, and definitively settling the
extinction coefficient.

---

## The three most worth doing now

1. **Measure adrenolutin's extinction coefficient on isolated material.** Not a conflict to resolve but a gap to fill: no traceable modern value exists in anything read here. The cheapest first step is a library request for Lund 1949.
2. **Point a modern mass spectrometer at the parent compound in plasma.** A lab job, and the single most informative experiment available.
3. **Settle whether adrenochrome is a real substrate for the glutathione transferases that handle aminochrome.** The one place where structure-based computation genuinely earns its keep.

---

## What is in here

```
.
├── Open-Questions.md          the full map, nine questions, ranked, each with
│                              evidence, sources, and a simulation verdict
├── code/
│   ├── common.py              constants loader, plot style, CIE 1931 → sRGB
│   ├── kinetics.py            cascade model, ε inference, identifiability
│   ├── ph_scaling.py          pH 10.65 → 7.4, plasma steady state, detection limits
│   └── colour.py              spectra → transmittance → CIELAB → rendered colour
│   ├── colour.py             spectra → transmittance → CIELAB → rendered colour
│   ├── cascade_figure.py     the hero diagram
│   └── molecules3d.py        SMILES → MMFF geometry → Bob scenes
├── data/
│   └── literature_constants.json   every number used, each with its paper and DOI
├── models/                    3D molecules: .pipe source, .glb, .stl, renders
└── results/                   figures (PNG + SVG) and machine-readable JSON
```

Every physical constant the models use lives in
[`data/literature_constants.json`](data/literature_constants.json) with its source
attached, so any number in any figure can be traced to a paper. Values that are
disputed in the literature, adrenaline's pKa, adrenolutin's ε, are stored with the
dispute recorded rather than silently resolved.

## Running it

```bash
pip install -r requirements.txt
cd code
python kinetics.py      # writes fig1, fig2, kinetics_results.json
python ph_scaling.py    # writes fig3, ph_scaling_results.json
python colour.py          # writes fig4, fig5, fig6, colour_results.json
python cascade_figure.py  # writes fig0, the hero diagram
```

The 3D models need RDKit and Bob, a headless modeller and path tracer:

```bash
pip install rdkit
cd code && python molecules3d.py
cd ../models && for m in adrenaline adrenochrome adrenolutin carbazochrome; do
  bob eval -q --render $m.png --out $m.glb --scene $m.pipe
done
```

Pure numpy / scipy / matplotlib. No chemistry packages, no GPU, under a minute end
to end. `kinetics.py` must run before `colour.py`, which reads the derived ε from
its output.

## What these numbers do not show

Anything about what adrenochrome does in a person. The model has no metal catalysis,
no enzymes, no ascorbate, no glutathione and no protein binding. Band widths in the
colour model are assumed, not measured, and the rendered **hue** should not be
trusted beyond "warm orange to red", though the redness *magnitudes*, which drive
every conclusion, are much less sensitive to that assumption.

It is a consistency engine for the literature, not a simulation of biology. Where it
disagrees with a published paper, the most likely explanation remains that the model
is too simple. The second most likely is that one of the published numbers is wrong,
and the point of the exercise is that in at least one case the second explanation
looks hard to avoid.

### A correction this repo made to itself

An earlier version of this README said the quantum chemistry was not feasible here,
because "PySCF has no Windows wheels". That was wrong. PySCF 2.15.1 installs on
Windows without trouble under Python 3.12; the failure behind the claim was h5py
lacking a wheel for Python 3.15, which is a different problem with a one-command fix.

The real obstacle was memory, and it took three failed runs to find it. The first two
were blamed on the DFT grid and "fixed" by shrinking the basis, which did nothing. The
allocation that actually failed was the **PCM cavity pair matrix**, which goes as the
square of the surface tesserae: PySCF's default puts ~185 on every atom, so a 26-atom
molecule requests a 5,560 x 5,560 x 3 array in one block. Even after fixing that, the
machine had 1.6 GB free of 16 GB and the runs kept dying. The calculations are small.
The machine was full.

They now run on Kaggle's free tier (~30 GB), writing results after every molecule so a
timeout still leaves what finished. The old estimate of **$100-250 of cloud compute was
wrong by the whole amount**: molecules this size cost nothing to run.

One correction to any claim of novelty: **TD-DFT spectra of these compounds already
exist** (J Appl Spectrosc **85**:1107, 2019). The gap is not that nobody has run a
calculation. It is that nobody has used one to adjudicate the extinction-coefficient
conflict. A PubMed search for `adrenochrome AND density functional theory` returns
three hits, none about adrenochrome's own electronic structure. Thin, but not empty.

---

## Sources

Full citations with DOI links are in [`Open-Questions.md`](Open-Questions.md). The
work this leans on most heavily:

- **Mal'tseva / Ivanova et al.** (2023): the quantitative backbone. [10.3390/antiox12081530](https://doi.org/10.3390/antiox12081530)
- **Macarthur et al.** (2000), adrenochromes measured in rat plasma in septic shock. [10.1073/pnas.97.17.9753](https://doi.org/10.1073/pnas.97.17.9753)
- **Giulivi & Cadenas** (1998), "extremely slow or nonexistent at physiological pH". [10.1016/s0891-5849(98)00027-6](https://doi.org/10.1016/s0891-5849%2898%2900027-6)
- **Matthews, Henderson & Campbell** (1985): >80% of adrenaline catabolism by stimulated neutrophils. [10.1016/s0022-2828(85)80133-4](https://doi.org/10.1016/s0022-2828%2885%2980133-4)
- **Baez et al.** (1997), adrenochrome is a poor GST M2-2 substrate; aminochrome is not. [10.1042/bj3240025](https://doi.org/10.1042/bj3240025)
- **Fu, Buryanovskyy and Zhang** (2008), quinone reductase 2 is specific for adrenochrome and quinone reductase 1 has no activity on it; crystal structure with adrenochrome bound. [10.1074/jbc.M801371200](https://doi.org/10.1074/jbc.M801371200)
- **Norppa** (2001), the GSTM1 null genotype is absent in about half of Caucasians. [10.1078/1438-4639-00069](https://doi.org/10.1078/1438-4639-00069)
- **Rappaport** (1987), iatrogenic Creutzfeldt-Jakob disease from cadaver pituitary growth hormone. [10.1212/wnl.37.9.1520](https://doi.org/10.1212/wnl.37.9.1520)
- **Luo et al.** (2022), carbazochrome sodium sulfonate in 150 hip-replacement patients, randomized placebo-controlled, no thromboembolic difference. [10.1016/j.otsr.2021.103092](https://doi.org/10.1016/j.otsr.2021.103092)
- **Han et al.** (2024), the same drug in 100 bilateral hip replacements, no thromboembolic complications. [10.1177/10225536241293544](https://doi.org/10.1177/10225536241293544)
- **Onodera et al.** (2012), knee replacement with ultrasound screening, deep vein thrombosis risk comparable to control. [10.1016/j.arth.2011.02.004](https://doi.org/10.1016/j.arth.2011.02.004)
- **Misra & Fridovich** (1972): ε₄₈₀ and the SOD assay. [10.1016/S0021-9258(19)45228-9](https://doi.org/10.1016/S0021-9258%2819%2945228-9)

Colour rendering uses the Wyman, Sloan & Shirley (2013) analytic fit to the CIE 1931
2° observer, [JCGT 2(2):1](https://jcgt.org/published/0002/02/01/).

---

<div align="center">
<sub>

Research notes. Not medical advice. No preparation method, dose, route of
administration or source appears in this repository or its code.

MIT licensed · figures are CC BY 4.0 · the underlying papers belong to their publishers

</sub>
</div>
