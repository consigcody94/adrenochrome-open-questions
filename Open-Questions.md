# Adrenochrome: what is actually still open, and what a computer could settle

A map of the unsettled science around adrenochrome and its relatives, built from
the primary literature, with an honest verdict on each question about whether
simulation can touch it.

**Scope.** This is a chemistry and pharmacology document. It is not about the
conspiracy theory, and it takes no position on the 1950s psychiatric claims
beyond what the published record supports. No preparation method, dose, route or
source appears anywhere below; where a paper prints one, the finding is cited and
the procedure left out. Nothing here is medical advice.

**On the conspiracy theory, once, so it is not left ambiguous.** Adrenochrome is
a real and entirely ordinary oxidation product of adrenaline, first noticed as a
colour change in 1856 and named in 1937. There is no evidence that anyone has ever
obtained it from people, and the chemistry below is part of why: the compound is
unstable, it is present in the body at picomolar levels if at all, and a human
adrenal gland holds a few milligrams of the precursor. The interesting questions
are the ones in this document, and they are all about reaction kinetics,
detection limits and redox biology.

---

## The three most worth doing now

**1. Measure adrenolutin's extinction coefficient on isolated material.** Not a
conflict in the literature, as an earlier draft of this document wrongly claimed,
but a hole in it. Heacock and Mahon's 1958 characterisation reports no value and
defers to Lund 1949, which is paywalled and unread here. The 2022 values of
140 000 at 311 nm and 62 000 near 350 nm are component spectra recovered by
fitting a mixture, the first of them in a sulfite-containing system and assigned
only "presumably" to adrenolutin by its own authors. So the number that every
assay built on the 347 nm band depends on, including decades of superoxide
dismutase measurements, has no traceable modern measurement on pure compound.
Worse, the 2022 paper shows three products absorbing at 347 nm at once, so the
band is not a single-species readout at all. *Cost: an afternoon for anyone with
the compound and a spectrophotometer. The cheapest first step costs nothing and
is a library request for Lund 1949.*

**2. Point a modern mass spectrometer at the parent compound in plasma.** The
"adrenochrome was never found in blood" result is from 1958 to 1963, with an
assay whose primary, methods-section detection limit was **1.09 nM** (Millar
1959, p.44). The chemistry predicts 9 to 180 pM. That assay was **6x to 121x too
insensitive, about 28x at mid-range**. It could not have found the compound
whether or not it was there. Meanwhile the *stable derivative*, carbazochrome sodium sulfonate, is
routinely quantified in human plasma down to 0.189 ng/mL. That modern limit is
only ~16× above the predicted parent level: 1.2 orders of magnitude short, not
four. Nobody appears to have tried. *This one is a lab job, not a simulation job,
and it is the single most informative experiment on this list.*

**3. Settle whether adrenochrome is a real substrate for the glutathione
transferases that handle aminochrome.** Baez et al. showed GST M2-2 conjugates
aminochrome, dopachrome and noradrenochrome efficiently but handles adrenochrome
poorly, with GST M1-1 doing better. If that asymmetry is real it is a mechanistic
story about why the adrenaline branch and the dopamine branch behave differently
in tissue, and it bears on the Parkinson's work that is currently live. *This is
the one place where structure-based computation is genuinely informative rather
than decorative, and even there, see the warning about docking scores below.*

---

## How to read the simulation verdicts

Each question below carries one of four verdicts.

| Verdict | Meaning |
|---|---|
| **Computable** | A simulation can produce a number that would change what a careful reader believes. |
| **Partly computable** | Simulation narrows the possibilities or tests consistency, but cannot close the question. |
| **Consistency check only** | Computation can show that published numbers do or do not hang together. Valuable, but it tests the literature, not nature. |
| **Lab only** | No amount of computation helps. |

**A warning that applies throughout.** A docking score is not evidence of a drug
effect. Docking ranks poses, badly, and its scoring functions are fitted to
training sets that look nothing like small redox-active quinones. If a docking
number appears anywhere in this document it is being used to generate a
hypothesis, never to support a claim about what a compound does in a person. The
same goes for any single-conformer binding energy. Where I say "computable" about
a binding question, I mean free-energy methods with error bars, run against a
known positive control, and even then the output is a prediction to be tested.

---

## The questions, ranked

Ranked by a combination of how genuinely open each one is and how much turns on
the answer.

---

### Q1. What is adrenolutin's actual molar absorptivity, and is the 347 nm assay calibrated correctly?

**This section was rewritten on 29 December 2026 after reading the primary
source, and the earlier version's headline claim was wrong. The correction is
set out below rather than quietly removed, because the error is the same kind
this document is about.**

**What is established.** Green and Richter isolated and named adrenochrome in
1937 ([Biochem J 31:596](https://doi.org/10.1042/bj0310596)). Heacock and Mahon
gave the standard characterisation of pure adrenolutin in 1958
([Can J Chem 36:1550](https://doi.org/10.1139/v58-226), open access, read in
full). They report **no extinction coefficient of their own**: they defer to
Lund, *Acta Pharmacol Toxicol* 5, 75, 121 and 231 (1949), which is paywalled and was
not read here. So the classical absorption data for this compound rests on a
1949 paper that this document has not seen.

They also state that "in alkaline solution the molecule existed in the phenoxide
ion form", which settles a question the colour model had to assume: alkaline
measurements are of an anion, not the neutral molecule. And they describe
adrenolutin as a bright yellow solid, whose analytical use is fluorimetric
(excitation 405 nm, emission 490 nm in acetone, 515 nm in alkali) rather than
absorptiometric. The trihydroxyindole catecholamine assays are built on its
fluorescence.

**What the 2022 paper actually reports.** Ivanova, Nefedova, Mal'tseva,
Kalenskii and Zvekov studied adrenaline autoxidation at pH 10.65 by UV-visible
spectroscopy ([Zh Prikl Spektrosk 89:701, 2022](https://doi.org/10.47612/0514-7506-2022-89-5-701-708),
the CC-BY Russian original of Springer's
[J Appl Spectrosc 89:905](https://doi.org/10.1007/s10812-022-01446-x); read in
full in Russian). Their title and abstract are explicit that the system studied
is autoxidation **in the presence of sulfite**. By fitting the time-resolved
spectra they extract component spectra for:

| species | λmax | ε (M⁻¹cm⁻¹) | conditions |
|---|---|---|---|
| final autoxidation product | 290–300 nm | 8 400 | |
| intermediate | ~350 nm | 62 000 | without added sulfite |
| adrenochrome-sulfite adduct | 343 nm | 68 000 | with added sulfite |
| "presumably adrenolutin" | 311 nm | **140 000** | with added sulfite |
| the same species | 373 nm | 129 000 | with added sulfite |

They estimate the equilibrium constant for adduct formation at 5 000 M⁻¹, which
they note agrees with literature values for carbonyl compounds.

**The correction.** An earlier version of this section set a mass-balance
estimate of ε₃₄₇ ≈ 3 522 to 4 283 against "a reported 140 000" and called the
40-fold gap a contradiction in the literature, with the implication that one of
the published numbers had to be wrong. That comparison does not hold, for three
reasons, every one of them visible in the paper itself:

1. **The 140 000 is not a measurement of a pure compound.** It is a component
   spectrum recovered by fitting a kinetic model to a mixture, which is a
   different kind of quantity from a value measured on isolated material.
2. **It is not sulfite-free.** It belongs to a species in equilibrium with an
   adrenochrome-sulfite adduct. Comparing it with a number derived from
   sulfite-free data is comparing two systems.
3. **The assignment is explicitly tentative.** The authors write
   "предположительно, адренолютина", presumably adrenolutin, and say the two
   bands "may belong either to an individual compound or" to something else. They
   are not claiming to have measured adrenolutin's extinction coefficient.

And the deeper problem is with the mass balance itself. The paper shows that
**three products all contribute to the absorbance at 347 nm**. A mass balance
that divides total 347 nm absorbance by total adrenaline consumed therefore
returns an *effective* extinction coefficient for a mixture, not adrenolutin's.
That is sufficient on its own to explain why the derived figure came out low,
with nobody's published number being wrong. The 2022 abstract says in as many
words that the results "explain the contradictions in the results of various
authors concerning the oxidation and autoxidation of adrenaline in an alkaline
medium". The contradiction this document thought it had found had already been
diagnosed, in the paper it had not read.

The route by which the error happened is worth recording. The figure of 140 000
was taken from secondary sources, which carried the number but not the sulfite,
not the deconvolution and not the word "presumably". Three attempts to reach the
Springer translation returned 503 and 404, and rather than treat that as
disqualifying, the number was used anyway with a note that it was unverified.
A report whose subject is numbers propagating without their conditions
propagated one.

**What survives, and is stronger than before.** The same paper independently
confirms this document's third computational result. Its conclusion is that,
because several products absorb at 347 nm, "observing the optical density at
only that wavelength can give only qualitative, not quantitative information
about the system", and that therefore the single-wavelength method "does not
permit quantitative comparison of the antioxidant activity of different
substances". That was reached here by a different route, from parameter
identifiability on synthetic curves, and it is the one finding in this document
that a primary source reached first and agrees with.

**And the naming confusion runs right through the assay itself.** Sirota's
standard superoxide-dismutase method, used widely enough to have its own
methodological literature, describes itself as "the spectrophotometric method of
the registration of **adrenochrome**, the final product of adrenaline autoxidation,
**at 347 nm**"
([Biomed Khim / PBMC 59:399, 2013](https://pubmed.ncbi.nlm.nih.gov/24009317/)).
But adrenochrome's own bands are near **303 and 480 nm**; 347 nm is the
**adrenolutin** band, and adrenolutin is the rearrangement product one step
further on. At the pH 9.7 to 10.5 carbonate buffers these assays use, hydroxide
catalysis of that rearrangement is fast (Q4), so adrenolutin is exactly what one
would expect to accumulate.

So an assay named for adrenochrome may be measuring its successor, and the
"final product of adrenaline autoxidation" is at best a loose description of a
band with three contributors. This is flagged rather than asserted: the primary
methodological paper (Sirota 1999) has not been read for this document, and it is
possible the usage is a deliberate shorthand rather than a misassignment. Either
way, anyone reading the SOD literature should not assume the word adrenochrome
there refers to the red compound this document is about. **This is a third thing
the TD-DFT calculation would settle**, since computed spectra for adrenochrome
and adrenolutin separately would say outright which one owns 347 nm.

**What is still genuinely open.** Adrenolutin's extinction coefficient as an
isolated compound, which is what an assay would need for calibration, is still
not established in anything read here. Heacock and Mahon point to Lund 1949;
Lund 1949 has not been read; the 2022 values are deconvolved, conditional and
tentatively assigned. The question in this section's title remains unanswered,
which is why it stays in the document, but it is now a question about a gap in
the record rather than a conflict within it.

**Simulation verdict: still worth computing, with the target changed.** A TD-DFT
oscillator strength bounds what a single band of a small indole can do. For a
Gaussian band of FWHM 4 500 cm⁻¹ the relation is ε_max ≈ 48 301 × f, so
ε = 62 000 needs f ≈ 1.3 and ε = 140 000 needs f ≈ 2.9. Both are large for one
transition in a molecule this size, where indole itself sits near ε ≈ 5 500, but
1.3 is merely high whereas 2.9 would be remarkable. The calculation now tests
plausibility of the component spectra rather than adjudicating a contradiction,
which is a smaller claim and an honest one.

**What it would not prove.** TD-DFT band positions for this class carry errors
of tens of nanometres, and a computed oscillator strength for a single vertical
transition says nothing about how intensity is distributed among overlapping
bands in a real mixture, which is the whole difficulty here. It cannot assign
the 311 nm band to a structure. Only isolated material and a measured spectrum
can do that, which is what Lund presumably did in 1949.

---

### Q2. Does adrenochrome form in the living body in any meaningful amount, and could anyone detect it?

**What is established.** Giulivi and Cadenas showed ferrylmyoglobin oxidises
adrenaline through the o-semiquinone to adrenochrome and adrenolutin, and stated
plainly that autoxidation at physiological pH is *extremely slow or nonexistent*
([Free Radic Biol Med 25:175, 1998](https://doi.org/10.1016/s0891-5849%2898%2900027-6)).
Matthews, Henderson and Campbell found the adrenochrome pathway accounts for over
80% of adrenaline catabolism by stimulated neutrophils, detected at 480 nm within
five minutes ([J Mol Cell Cardiol 17:339, 1985](https://doi.org/10.1016/s0022-2828%2885%2980133-4)).
Macarthur and colleagues measured adrenochromes in rat plasma in septic shock,
inversely related to catecholamine levels, and reversed the hypotension with a
superoxide dismutase mimetic ([PNAS 97:9753, 2000](https://doi.org/10.1073/pnas.97.17.9753)).
Dhalla's group could measure adrenolutin in the plasma of rats, dogs, rabbits and
pigs but *could not* demonstrate adrenochrome, which was destroyed in acid and in
blood ([Mol Cell Biochem 87:85, 1989](https://doi.org/10.1007/BF00421086)).

**A structural problem with the searches of that era.** Valk and Price's 1956
critique of plasma catecholamine assays opens: "The recovery of epinephrine (E)
and norepinephrine (N) from plasma on activated alumina is reproducible and this
adsorption technique can be made reasonably specific for catechols"
([J Clin Invest 35:837, 1956](https://doi.org/10.1172/JCI103337)). That sentence
describes the standard sample preparation of the period, and it is a problem for
anyone hunting adrenochrome with it. **Adrenochrome is not a catechol.** It is an
indole-5,6-dione: the two phenolic hydroxyls that alumina binds have been oxidised
away. A preparation step selected to retain catechols is a step that discards
adrenochrome. To the extent that searches for adrenochrome in blood inherited
catecholamine methodology (and that was the methodology available), they were
liable to throw the analyte out before measuring anything.

This is an inference about method, not a documented finding, and it would need
checking paper by paper against what each group actually did. But it is a
mechanism by which careful people could search honestly and find nothing, and it
compounds the sensitivity problem below rather than competing with it.

The same paper shows how unreliable the period's numbers were in both directions.
By the specific (trihydroxyindole) method, plasma epinephrine in normal volunteers
came out at **0.00 ± 0.005 µg/L**, at or below the floor. By the sensitive but
non-specific ethylenediamine method, the same quantity read **0.097 ± 0.034 µg/L**,
significantly higher (p < 0.01), and Weil-Malherbe and Bone had published 1.3 µg/L
by that route. The authors' own verdict on the specific method was that "the
sensitivity of the method appears insufficient to permit measurements of E and N
in small quantities of normal peripheral plasma". So the era had one method that
could not see normal levels and another that saw things that were not there. That
is the methodological fog in which the adrenochrome hypothesis was tested and
declared dead.

**Where the record stops.** The human negative results are from 1958 to 1963.

**The detection limit is now sourced properly, and it is 100x better than this
document previously claimed.** Earlier versions used "20 millionths of a gram per
litre", a remark by E. H. LaBrosse reported in a 1963 *Chemical & Engineering
News* exchange ([C&EN 41(6):4](https://doi.org/10.1021/cen-v041n006.p004)): trade
press, not a methods section. The primary figure exists. R. A. Millar's 1959
McGill MSc thesis, p.44, gives it for the trihydroxyindole fluorimetric assay,
the method he attributes directly to Lund 1949c:

> "The useful limit of sensitivity is about **0.002 µg** adrenaline or
> noradrenaline; under optimal conditions of recovery, therefore, if 20 ml of
> plasma is obtained [...] amounts down to **0.20 µg per litre** of adrenaline or
> noradrenaline may be estimated."

That is **1.09 nM**, against the 109 nM the C&EN remark implies. Every sensitivity
ratio this document previously derived was therefore **overstated by about two
orders of magnitude**, and the figures below are corrected accordingly. Millar's
recoveries were 93% for adrenaline and 104% for noradrenaline, and he reports
normal plasma levels "usually within the range zero to 0.5 µg per litre", in
agreement with Price and Price 1957 and Cohen and Goldenberg 1957. His own floor
of 0.20 µg/L is 40% of the top of that range: **the best assay of the era sat
inside the window it was trying to measure**, which is its own comment on the
period's plasma catecholamine literature.

**His earlier thesis says it even more plainly, about himself.** Millar's 1956
Edinburgh thesis used the ethylenediamine condensation method and states its
sensitivity as **1 µg per litre of blood**. He then reports, for twenty-two
normal adults:

> "The mean of the estimated adrenaline levels was **0.09 µg per litre** of
> plasma (S.D. 0.12) with extremes of **-0.14** and 0.32 µg per litre."

A mean an order of magnitude below the method's own stated floor, with a
**negative** extreme, which is what happens when the blank exceeds the sample.
On the same samples the apparent noradrenaline mean was 2.66 µg/L, and Millar
adds, about his own data:

> "There is suggestive evidence [...] that the fluorescence estimated as
> noradrenaline in plasma is produced by one or more other substances."

So the two leading plasma catecholamine methods of the period, in the hands of
the same careful worker, both returned values at or below their own detection
limits, and he flagged the larger signal as probably not the analyte at all.
**That is the state of the art against which "adrenochrome was never found in
blood" was recorded.** The negative result is not evidence about adrenochrome;
it is evidence about 1950s plasma assays.

**Why it stopped there.** Because the assay could not have worked. Carrying the
published alkaline rate constant down to pH 7.4 on the phenolate-fraction rate law
gives an autoxidation half-life of 1.9 h (pKa 8.6), 8.6 h (9.3) or 36.6 h (10.0) 
0.09% to 1.7% of adrenaline turnover against roughly two minutes of enzymatic
clearance. Combined with Green and Richter's observation that adrenochrome's red
is gone in 35 minutes near physiological pH (see Q4, where that number is traced
to its primary source), that implies a plasma steady state of **9 to 181 pM**
(39 pM at the mid-range pKa). Against Millar's properly sourced 1.09 nM floor the
era's best assay was **6x to 121x too insensitive, about 28x at the mid-range
estimate**, not the ~2 850x this document used to claim.

**The conclusion survives the correction, with a narrower margin.** One to two
orders of magnitude is still a comfortable miss, and those negative results remain
equally consistent with absence and with presence at a level nobody could then
reach. But the margin is far tighter than previously stated, and at the top of the
steady-state range it is only a factor of six. That is close enough that a careful
modern measurement could plausibly settle it, which makes this more interesting
than the old overstated version, not less.

**What would settle it.** Modern LC-MS/MS. The yardstick is real: Hu et al.
validated a method for carbazochrome sodium sulfonate in human plasma with an LLOQ
of 0.189 ng/mL ([J Chromatogr B 951-952:1, 2014](https://doi.org/10.1016/j.jchromb.2014.01.014)).
That is 6.3 × 10⁻¹⁰ M, only about **16× above** the predicted parent level. The
gap is 1.2 orders of magnitude, not four. Derivatisation chemistry routinely buys
more than that. The striking asymmetry in the literature is that the *stable
derivative* is quantified in human plasma as a matter of routine, while the parent
compound never has been.

**Simulation verdict: Partly computable, then lab only.** The steady-state estimate
above is computation, and it is the part that reframes the question. Everything
past it, matrix effects, recovery, whether the compound survives sample handling 
is a bench problem. **What the computation does not prove:** the extrapolation
assumes the phenolate rate law holds over 3.25 pH units and ignores metal catalysis,
ascorbate, glutathione and enzymatic routes. It gives an order of magnitude, not a
concentration.

---

### Q3. Why does the colour run clear → pink → red → dark, and what is the dark end?

**What is established.** Vulpian noticed in 1856 that adrenal extract turns red.
The modern sequence is documented: at pH 7–8 a solution goes pink at about 1 hour,
orange at 3, red at 5, and dark brown by 20 hours
([Antioxidants 12:1530, 2023](https://doi.org/10.3390/antiox12081530)). At pH 10.65
the same paper reports a "lemon" hue and an *insignificant* 480 nm band that vanishes
on acidification. Adrenochrome's visible band is at ~480 nm with ε ≈ 4 020 M⁻¹cm⁻¹
([Misra & Fridovich, 1972](https://doi.org/10.1016/S0021-9258%2819%2945228-9)); adrenolutin's
is in the UV. The dark end is generally taken to be a melanin-like polymer, by
analogy with the well-characterised dopamine → aminochrome → neuromelanin route.

**The one external check the colour model passes.** The forward model here takes
published extinction coefficients and published rate constants, runs the cascade,
and pushes the resulting transmittance through the CIE 1931 observer. Nothing in
that chain is fitted to any observed colour. Run at pH 10.65 it predicts that the
red never appears at the 10-minute assay timescale: peak CIELAB a* reaches only
1.6, and the solution is dominated throughout by adrenolutin's yellow. The paper
that supplied the rate constants describes exactly that solution as having a
**"lemon hue"**. The agreement is qualitative, and one matched adjective is not a
validation of the whole model, but it is an independent observable the model was
not built to reproduce, and it got it right.

**A quantitative claim made here has been withdrawn.** An earlier version of
this section reported that the model's requirement of about 287 minutes agreed
to 7% with Heacock and Mattok's measured 309 minutes. That comparison was
invalid and should not have been made. The requirement was derived at pH 7 to 8;
the 309 minute figure is for dilute alkali at pH 9.93. Fitting Heacock and
Mattok's own two media to `k = k0 + kOH[OH-]` and extrapolating to pH 7.3 gives
a rearrangement half-life near **43 hours**, not 309 minutes. The agreement was
a coincidence between numbers measured under different conditions, and reporting
it as a successful prediction was an error of exactly the kind this document
warns about elsewhere.

**What replaces it is better, and is the real result.** See Q4: the two
published lifetimes are not in conflict, because they measure two different
processes.

**Where the record stops.** The dark material has never been properly characterised
for the adrenaline branch specifically. Solano, Hearing and García-Borrón note
that "the formation of adrenochrome is still under discussion"
([Neurotox Res 1:153, 2000](https://doi.org/10.1007/BF03033287)).

**Why it stopped there.** Melanins are intractable: insoluble, heterogeneous,
and resistant to the usual structural methods. The field moved to the dopamine
branch, where neuromelanin matters for Parkinson's and the funding followed.

**What would settle it.** For the colour sequence, a kinetic model fitted to
time-resolved full-spectrum data. For the dark end, solid-state NMR and degradative
analysis of the adrenaline-derived polymer: a serious piece of lab work.

**Simulation verdict: Computable for the colour, lab only for the polymer.** The
colour part is done below, and it produced the most interesting result in this
document.

---

### Q4. How fast does adrenochrome decompose, and were the 1950s labs testing the same substance?

**This question is substantially answered, and an earlier draft of this document
did not know it.** Heacock and Mattok measured it in 1963
([Can J Chem 41:139](https://doi.org/10.1139/v63-018), Table II, read in full).
First-order rearrangement of adrenochrome to 5,6-dihydroxy-N-methylindole:

| medium | k₁ (min⁻¹) | half-life |
|---|---|---|
| water, 30.2 °C | 1.10 × 10⁻⁴ | 105 h |
| water, 35 °C | 2.04 × 10⁻⁴ | 56.6 h |
| 8.50 × 10⁻⁵ M NaOH (pH ≈ 9.9), 35 °C | 22.4 × 10⁻⁴ | 5.16 h |
| 9.50 × 10⁻⁴ M Zn(OAc)₂, 35 °C | 13.4 × 10⁻⁴ | 8.62 h |

They note that hydroxide is about ten times the catalyst zinc is on a molar
basis, and remark, pointedly, that "solutions of noradrenochrome are not as
unstable as they are generally considered to be". In 1963 the authors were
already pushing back on the instability folklore.

**The other number is not the patent's, and it is not wrong.** The figures this
project had been attributing to the 1943 Liege patent (35 minutes near
physiological conditions, 4 minutes in dilute acid, 40 seconds in dilute
ammonia) are verbatim **Green and Richter 1937**
([Biochem J 31:596](https://doi.org/10.1042/bj0310596), "Properties of
adrenochrome", read in full). The patent reproduces them without attribution.
That matters, because the primary source states the conditions the patent omits:

> "Adrenochrome is a very unstable substance: it is completely destroyed in
> 4 min. by 1% hydrochloric acid, and in 40 sec. by 1% ammonia. **At pH 7.3 and
> 37 deg the red colour disappears in 35 min.**"

**The gap between them is real, large, and unexplained.** Heacock and Mattok's
two media give a hydroxide-catalysed rate law for the rearrangement,
`k = k0 + kOH[OH-]`, with k0 = 2.04e-4 /min and kOH = 23.9 /M/min. Extrapolated
to Green and Richter's pH 7.3 and corrected to 37 C using Heacock and Mattok's
own two water temperatures, that predicts a rearrangement half-life of
**43 hours**. Green and Richter watched the red go in **35 minutes**: a factor
of **73**.

**What causes that gap is not settled here, and three explanations survive.**

1. *A parallel oxidative route.* Green and Richter describe it in the same
   paragraph: at pH 7.3 the red "rapidly decomposed to give a black melanin-like
   substance", while "at pH 5 the red compound was much more stable".
2. *General base catalysis of the rearrangement by buffer.* Heacock and Mattok
   used sodium hydroxide only, so their series cannot see it. They note
   themselves that "the catalyst does not play a single role in the reaction",
   and the earlier polarographic study they cite (Zambotti and Moret) was run in
   **phosphate** buffer, where general base catalysis is exactly what one
   expects. Green and Richter do not state their buffer.
3. *The endpoint.* "The red colour disappears in 35 min" is a visual note in a
   qualitative Properties paragraph, not a kinetic measurement. Treating it as a
   half-life is already generous.

If and only if explanation 2 is absent does the arithmetic give an upper bound
of **98.6%** on the share of colour loss belonging to a non-rearrangement route.
That condition is not established, so the figure is a bound and not a result.
An earlier version of this document reported it as a result; that is withdrawn.

**A caution against borrowing rates between aminochromes.** Ito et al. 2020 give
dopachrome a half-life of about **29 minutes** at neutral pH
([Int J Mol Sci 21:6080](https://doi.org/10.3390/ijms21176080), s6.2), roughly
**118x faster** than adrenochrome's rearrangement in water. Dopachrome has a
decarboxylation route that adrenochrome lacks, so it is not a like-for-like
comparison, but it shows these rates span two orders of magnitude on structure
alone.

**What would settle it, cheaply.** Follow the 480 nm band at pH 7.3 and 37 C
under nitrogen and under air, in a non-catalytic buffer and in phosphate. Under
nitrogen the oxidative route is shut off, so what remains is the rearrangement;
the phosphate and non-phosphate pair separates general base catalysis from it.
Four runs on a stopped-flow instrument, one afternoon, and a number that has
been missing since 1937 exists.

The calculation and all three caveats are in
[`code/two_pathways.py`](code/two_pathways.py).

**Where the record stops.** The oxidative route now has one number inferred
from a 1937 observation, not a measured rate constant, and nothing at all on its
pH or oxygen dependence. Heacock and Mattok cover the rearrangement in water,
dilute alkali and zinc acetate at 30 to 50 C. Nobody has run the two routes side
by side across a pH series at physiological temperature with the products
identified, which is the experiment that would turn the inference above into a
measurement. It would take a stopped-flow instrument and a week.

**Why it stopped there.** Partly funding: the 1950s hypothesis fell out of favour
and the compound stopped being interesting, and partly that the question is
genuinely awkward: you are trying to measure the lifetime of something that is
decomposing while you measure it.

**What would settle it.** Stopped-flow with diode-array detection across a pH
series, with the products identified by LC-MS at each condition. Unglamorous,
entirely feasible, and nobody has published it.

**Why this matters for the history.** It bears directly on whether the Saskatchewan
reports and the later failures to reproduce were testing the same material. Note the
Boston 1954 attempt used the *semicarbazone*, which is a different compound. Two
labs working with a substance whose measured half-life runs from five hours in
dilute alkali to several days in neutral water, but which darkens oxidatively on
standing, with 1950s transport and storage, could easily have been working with
different mixtures without either knowing it. The measured stability makes this
less damning than the patent's 35 minutes implied, but age and aeration still
matter. That is a sufficient explanation for a reproducibility
failure, and it is more parsimonious than either fraud or suppression. It is not,
however, *demonstrated*. It is a hypothesis that the decomposition study above
would test.

**Simulation verdict: Partly computable.** Computed activation barriers for the
ring-opening and rearrangement steps would predict the pH dependence. That is a
real calculation (DFT with explicit water and a continuum model, transition-state
search) and would cost perhaps $200–500 of cloud compute. **What it would not
prove:** barrier heights for multi-step reactions in water are good to maybe
2–3 kcal/mol, which is a factor of 30–100 in rate. Useful for ranking pathways;
not a substitute for a measurement.

---

### Q5. What controls the autoxidation: oxygen, pH, metal ions, and the semiquinone step?

**What is established.** The mechanism is an ECC′ sequence, electron transfer,
then two chemical steps, established electrochemically by Hawley and Adams in 1967.
The rate depends on the phenolate fraction, hence steeply on pH. Metal ions catalyse it.

**The semiquinone is not an inference; it has been seen, and its lifetime measured.**
Two primary sources, both read in full for this document:

- **Borg 1965** ([PNAS 53:633](https://doi.org/10.1073/pnas.53.3.633)) recorded EPR
  spectra from adrenochrome itself, in acid and in alkali, at **g = 2.003**, and
  found radicals formed by **both univalent oxidation and univalent reduction**,
  "occasionally involving multiple free radical species in sequence". He also notes
  that "semiquinones are notoriously **less stable at neutrality** than in acid or
  alkali", which is independent of Q4 but points the same way: a radical-mediated
  route should run fastest near physiological pH, exactly where Green and Richter
  watched the colour go.
- **Kalyanaraman, Felix and Sealy 1985**
  ([Environ Health Perspect 64:185](https://doi.org/10.1289/ehp.8564185)) give the
  number a spin-dynamics calculation would have to reproduce. "Except at high pH,
  o-semiquinone radicals are transient, decaying rapidly via **disproportionation**
  to give the catechol and o-quinone", and **for dopa the measured radical half-life
  was 2 ms**. Complexed to Zn(II) or Mg(II) the decay stays second order but "the
  radical lifetime is now **several seconds**", a three-order-of-magnitude extension
  by metal binding alone. They also confirm that adrenochrome "forms both
  one-electron reduced and one-electron oxidized radicals", and that ascorbate
  reduces it to leucoadrenochrome **via a free radical mechanism**.
Kazin and colleagues reported a **magnetic field effect** on adrenaline oxidation,
interpreted with radical-pair theory
([Magnetochemistry 8:70, 2022](https://doi.org/10.3390/magnetochemistry8070070)).

**Where the record stops.** There is no single consistent set of rate constants for
the individual steps across pH and oxygen tension. Published rate constants are
nearly all *observed* lumped quantities under one set of conditions.

**Why it stopped there.** Real unknown, plus methods of the day: separating the
elementary steps needs techniques that were not routine when most of this work was done.

**What would settle it.** A global fit of a full mechanistic model to
time-resolved multi-wavelength data across a pH and oxygen matrix.

**Simulation verdict: Computable, and the radical-pair part is unusually
attractive.** A magnetic field effect is a strong constraint: it says a radical pair
with a specific lifetime and hyperfine structure is on the path. Spin-dynamics
simulation of the radical pair against the measured field dependence is a
well-posed problem that would pin down the intermediate's lifetime, and thanks to
Kalyanaraman there is now a **measured target to hit**: a few milliseconds free, a
few seconds metal-complexed. A simulation that lands in that window for the right
reasons, and reproduces the field dependence, would be saying something. This is the
most *novel* computational opportunity in this document. It is real physics, the
data exist, and nobody has modelled them. *Cost: modest; spin-dynamics codes are
cheap compared with quantum chemistry.* **What it would not prove:** anything about
the biology. It is a statement about one elementary step in a cuvette.

---

### Q6. How does adrenochrome relate to aminochrome, and does the glutathione-transferase story carry over?

**What is established.** This is the live research area, and the film barely touched
it. Aminochrome from dopamine is central to current Parkinson's work.
Baez, Segura-Aguilar and colleagues showed GST M2-2 conjugates aminochrome,
dopachrome and noradrenochrome efficiently, while **adrenochrome is a poor M2-2
substrate** and is handled better by GST M1-1; M2-2 is expressed in human substantia
nigra ([Biochem J 324:25, 1997](https://doi.org/10.1042/bj3240025)).

**Their Table 1 quantifies that, and the gap is large enough to matter.** Specific
activity, in nmol/min per mg of protein, at 300 µM quinone and 1 mM glutathione:

| GST isoform | aminochrome | dopachrome | noradrenochrome | **adrenochrome** |
|---|---|---|---|---|
| **M2-2** | **148,000** | 64,000 | 75,000 | **630** |
| M1-1 | 763 | 1,200 | 470 | **975** |
| P1-1 | 81 | 36 | 17 | 21 |
| A1-1 | 37 | 18 | 45 | 4 |
| T1-1 | 0 | 0 | 0 | 0 |

GST M2-2 is **235 times less active on adrenochrome than on aminochrome**, and the
paper says so in words: M2-2 was the most efficient enzyme for every quinone
tested "except for adrenochrome", where M1-1 took over. Note also that the best
enzyme anyone has for adrenochrome, M1-1 at 975, is itself **about 150 times
weaker** than the best enzyme for aminochrome.

The uncatalysed reaction runs the same way. With 1 mM glutathione the initial rate
was **8.6 µM/min for aminochrome but only 0.7 for adrenochrome**, a factor of 12.
For aminochrome the enzyme accelerates the reaction by 4 to 6 million fold
(kcat/Km 21 × 10⁵ M⁻¹s⁻¹ at pH 6.5 against an uncatalysed 0.47 M⁻¹s⁻¹).

**So the answer to this question's second half is no.** Adrenochrome is both
slower to react with glutathione on its own and far worse as a substrate for the
enzyme the protective story is built on. The aminochrome rescue mechanism does not
transfer, and saying it does is the mistake this question exists to catch.

**And the enzyme that does handle adrenochrome is missing in about half of
people.** GSTM1 is deleted homozygously, the null genotype, in **roughly 50% of
Caucasians**
([Norppa 2001, Int J Hyg Environ Health 204:31](https://doi.org/10.1078/1438-4639-00069)).
If M1-1 is the best route for adrenochrome and half the population has no M1-1 at
all, that is a real and testable asymmetry. It is also, to be careful, exactly the
kind of chain that looks more impressive than it is: three true facts in a row are
not a mechanism, and nobody has measured adrenochrome flux in a GSTM1-null cell.
Segura-Aguilar's group has since described the aminochrome paradox and an
astrocyte exosomal GST M2-2 rescue mechanism
([Antioxidants 11:296, 2022](https://doi.org/10.3390/antiox11020296);
[Neural Regen Res 17:1861, 2022](https://doi.org/10.4103/1673-5374.335690)).
Bindoli, Rigobello and Galzigna documented aminochrome redox cycling and thiol
depletion ([Toxicol Lett 48:3, 1989](https://doi.org/10.1016/0378-4274%2889%2990180-x)).
Separately, Harada and colleagues reported a GSTM1 null allele association with
disorganized-type schizophrenia
([BBRC 281:267, 2001](https://doi.org/10.1006/bbrc.2001.4347)): an interesting
coincidence of pathways that is a long way from being a mechanism.

**Where the record stops.** The adrenochrome/GST M1-1 observation is a single
finding from 1997 that has not been followed up with structural or kinetic detail
in the thirty years since, even as the aminochrome side became a substantial
field.

**Why it stopped there.** Funding and focus: dopamine and Parkinson's carried the field.

**What would settle it.** Enzyme kinetics with purified isoforms, and a structure
of the enzyme–substrate complex.

**Simulation verdict: Partly computable, with the docking caveat in force.**
Comparative MD and free-energy calculations across GST isoforms could rationalise
the selectivity and predict which residues drive it, giving the mutagenesis
experiment to run. *Cost: this is the expensive one: a proper free-energy study
across several isoforms is thousands of dollars of GPU time and weeks of work.*
**What it would not prove: nothing here would be evidence of a drug effect, a
clinical relevance, or an in-vivo flux.** A computed preference of one isoform over
another is a hypothesis about enzymology, full stop.

---

### Q7. What is adrenochrome's redox behaviour with glutathione and ascorbate?

**What is established.** Adrenochrome is reduced back to adrenaline-type species by
ascorbate; the quinone/aminochrome class redox-cycles with thiols and depletes them
(Bindoli et al., above). This is also, incidentally, the chemistry behind the
bisulfite in adrenaline injectables: Brustugun and colleagues showed adrenochrome
*sulfonate* drives photodegradation of epinephrine via singlet oxygen
(Pharmazie 59:457, 2004, [PMID 15248461](https://pubmed.ncbi.nlm.nih.gov/15248461/)) 
which connects the preservative in the vial to the sulfonated drug on the market.

**The glutathione reaction has actually been measured, and adrenochrome is the
slowest of its family.** With 1 mM glutathione at pH 6.5, the uncatalysed initial
rate was **0.7 µM/min for adrenochrome against 8.6 for aminochrome**, with
dopachrome at 0.9 and noradrenochrome at 2.9
([Baez et al. 1997](https://doi.org/10.1042/bj3240025)). Adrenochrome is roughly
**12 times slower** to be mopped up by glutathione than aminochrome is. Numbers
and the enzyme-catalysed comparison are under Q6.

**Both one-electron and two-electron routes are documented, and which one runs
matters more than the potential does.** Kalyanaraman, Felix and Sealy showed
adrenochrome forms **both one-electron reduced and one-electron oxidised
radicals**, that ascorbate reduces it to leucoadrenochrome by a free radical
mechanism, and, pointedly, that there is "evidence for increased toxicity (e.g.,
myocardial necrosis) from adrenochrome in the presence of the reducing agents,
ascorbic acid and cysteine"
([Environ Health Perspect 64:185, 1985](https://doi.org/10.1289/ehp.8564185)).
That is the counter-intuitive part: a reducing agent making a quinone *more*
dangerous, because one-electron reduction feeds a cycle rather than ending it.
Against that, quinone reductase 2 performs the **two-electron** reduction, which
skips the radical entirely, at near the diffusion limit
([Fu et al. 2008](https://doi.org/10.1074/jbc.M801371200)). Same molecule, two
fates, decided by which electron count gets there first. See Q10.

**Where the record stops.** No reliable standard reduction potential for
adrenochrome under physiological conditions, which is exactly the number that
would say how the one-electron and two-electron routes compete.

**Why it stopped there.** Measuring a reduction potential for a compound that
decomposes on the electrochemistry timescale is hard.

**Simulation verdict: Computable.** Reduction potentials are among the things DFT
does respectably, roughly ±0.1–0.15 V with a good functional, a continuum solvent
and an isodesmic reference reaction. That is enough to place adrenochrome on the
same scale as glutathione and ascorbate and say which way electrons go. This is
probably the **best value-for-money calculation** on the whole list: one compound,
one number, directly useful, perhaps $50 of compute. **What it would not prove:**
a thermodynamic potential says which direction is downhill, not how fast, and says
nothing about what happens in a cell.

---

### Q8. Why does carbazochrome work, or not?

**What is established.** Carbazochrome (adrenochrome monosemicarbazone) is an
ordinary, stable haemostatic medicine with a long and strange regulatory history:
a Liège patent in 1939/1943, Japanese development as AC-17/Adona from 1956, US
marketing as Adrenosem, withdrawal by the FDA in 1982 for lack of demonstrated
efficacy, and continued widespread use in several countries today, including trials
in dengue. It is a *different compound* from adrenochrome and should never be
conflated with it.

**The modern trial record is better than the FDA withdrawal suggests, and it is
the only human safety data anywhere near this chemistry.** Three randomized
controlled trials in joint-replacement surgery, about 350 patients in total, all
report no safety signal:

| Study | Patients | Finding |
|---|---|---|
| [Luo et al. 2022](https://doi.org/10.1016/j.otsr.2021.103092) | 150, randomized placebo-controlled, 3 arms | "No differences were observed in thromboembolic and other outcomes among the groups." Level of evidence I |
| [Han et al. 2024](https://doi.org/10.1177/10225536241293544) | 100, bilateral hip replacement | "No thromboembolic complications occurred in either group"; does not increase thromboembolic complications |
| [Onodera et al. 2012](https://doi.org/10.1016/j.arth.2011.02.004) | 100, knee replacement, **ultrasound screening** | Risk of asymptomatic deep vein thrombosis "comparable between groups" |

Two of the three also found it **reduced** inflammatory marker levels. The
clotting-risk question is the one that matters most for a haemostatic drug, and
one trial screened for silent clots by ultrasound rather than waiting for
symptoms, which is the harder test.

**This is not a human safety record for adrenochrome, and must not be presented as
one.** Carbazochrome is the monosemicarbazone, and the trials above use the
sulfonate salt, which is a third compound again. The entire point of the
derivative is that the reactive quinone chemistry has been capped: it is stable
where adrenochrome is not, which is why it can be a medicine at all. What the
trials do establish is narrower and still worth stating: **the adrenochrome
scaffold, once its reactive part is blocked, is well tolerated in people at
therapeutic doses.** The hazard discussed under Q10 lives in the part that was
removed to make the drug.

A detail that is itself part of the confusion: PubMed indexes all three of these
trials under the MeSH term **"Adrenochrome"**. A database search for adrenochrome
in humans returns surgical bleeding trials of a different molecule. Anyone
reading quickly, in either direction, will come away misinformed.

**Where the record stops.** The mechanism is not established. The FDA's 1982 action
was about efficacy evidence, not a demonstration that it does nothing.

**Why it stopped there.** The drug predates modern mechanism-of-action expectations,
and the commercial incentive to investigate an old off-patent compound is nil.

**What would settle it.** Target identification by the usual chemical-biology
routes. The efficacy question has moved on without the mechanism: the trials above
are properly randomized and report real reductions in blood loss, so the live
question is no longer whether it does anything but how.

**Simulation verdict: Lab only, essentially.** Cheminformatics can characterise the
molecule's properties cheaply, and target-prediction tools will happily produce a
list of candidate proteins, but that list would be a hypothesis generator of
modest quality, and presenting it as an explanation of a clinical effect would be
exactly the error this document warns about. **A docking score is not evidence of a
drug effect.**

---

### Q9. Does adrenochrome bind anything in the brain?

**What is established.** Very little, and that is the honest answer. The 1950s
hypothesis assumed a central action; Smythies, one of its original authors, moved
away from it between 1954 and 2002.

**Simulation verdict: Lab only, in the sense that matters.** You can dock a small
redox-active quinone into every receptor in the PDB and you will get hits, because
docking always gives hits. None of it would be evidence. The informative experiments
are binding assays against a panel, and they are cheap by modern standards, this is
a question that computation should be kept away from, not because it is hard but
because the computation would produce confident-looking numbers that mean nothing.

---

### Q10. If adrenochrome did get into a body, what does the cell and animal data say would happen?

*Sources in this section were retrieved from PubMed. This section is about what
the published toxicology shows. It is not medical advice, and nothing here is a
guide to exposure.*

**The short answer is that the toxicology is real, well mapped, and happens at
concentrations around a million times higher than the chemistry says a body could
reach.** That is not a dismissal. It is the most interesting thing in this
section, because both halves are quantified.

**What is established, part one: the cell biology is not vague.** The close
relative **aminochrome**, formed when dopamine rather than adrenaline is oxidised,
is one of the better-characterised endogenous neurotoxins in the Parkinson's
literature. Segura-Aguilar's group in Chile has spent two decades on it, and the
mechanisms are specific and reproduced:

| mechanism | effect |
|---|---|
| mitochondrial dysfunction | ATP down ~70%, membrane potential collapse, at 75 µM |
| lysosomal dysfunction | inactivates vacuolar H+-ATPase, blocking mitophagy |
| proteasomal dysfunction | impaired protein degradation |
| alpha-synuclein | stabilises neurotoxic protofibrils and oligomers |
| cytoskeleton | forms adducts with alpha- and beta-tubulin, blocking vacuole fusion |
| ER stress and neuroinflammation | both reported |

The 75 µM mitochondrial figures are from
[Huenchuguala, Muñoz and Segura-Aguilar 2017](https://doi.org/10.1021/acschemneuro.7b00152),
and the mechanism list from
[Segura-Aguilar et al. 2022](https://doi.org/10.3390/antiox11020296) and
[Muñoz et al. 2012](https://doi.org/10.1155/2012/920953).

**What is established, part two: adrenaline's quinone is the *less* dangerous
one, and there is a structural reason.** Ito and colleagues, reviewing the
o-quinone chemistry
([Int J Mol Sci 21:6080](https://doi.org/10.3390/ijms21176080)), cite Hawley's
electrochemistry for the key numbers: the o-quinones from **epinephrine and
norepinephrine cyclise 140 times and 10 times faster** than dopamine's. And then
the sentence that matters:

> "the high tendency of epinephrinequinone and norepinephrinequinone to cyclize to
> form stable aminochromes is related to the **lower cytotoxicity** of epinephrine
> and norepinephrine"

The reason is mechanistic. The damage from catecholamine oxidation is done by the
**open quinone**, which attacks cysteine thiols in proteins, denaturing them and
inhibiting thiol enzymes. Ring closure takes that reactive group out of
circulation. **Cyclising to adrenochrome is the step that stops the damage.**
Adrenochrome is downstream of the dangerous species, not identical with it. The
same logic explains why dopa is less cytotoxic than dopamine: its quinone also
cyclises faster.

**What is established, part three: adrenochrome's own cardiotoxicity was claimed,
disputed, and settled, and the settlement is a concentration.** A Winnipeg group
reported in 1980 that perfusing isolated rat hearts with adrenochrome caused
contractile failure and myocardial necrosis
([Yates et al., Br J Exp Pathol 61:242](https://pubmed.ncbi.nlm.nih.gov/7426380/)),
and that beta-blockers and the MAO inhibitor iproniazid prevented it. They
concluded that catecholamine cardiotoxicity "is mediated through the formation of
adrenochrome". They used **25 to 50 mg/L, which is 140 to 279 µM**.

Two other groups then tested it properly against a dose-response.
[Wheatley, Thandroyen and Opie 1985](https://doi.org/10.1016/s0022-2828%2885%2980134-6)
found adrenochrome from 1 µM to 100 µM produced **no** enzyme leakage over 45
minutes; only at 100 µM for 120 minutes did any appear, and then "only a third of
that induced by epinephrine 10⁻⁶ M over 45 min". Their verdict: epinephrine's
cardiac damage is a direct beta-adrenergic effect, and "adrenochrome [is] not
responsible", because that concentration "does not appear to have
pathophysiological relevance". Rump and Klaus in Cologne reached the same place
from a different direction
([Arch Toxicol 68:571](https://doi.org/10.1007/s002040050116);
[Pharmacol Toxicol 77:102](https://doi.org/10.1111/j.1600-0773.1995.tb00997.x)):
effects appear at 100 µM, the mechanism is **coronary vasoconstriction** worsening
the oxygen supply-to-demand balance rather than free radical damage, and adding
superoxide dismutase does not help
([Arzneimittelforschung 51:964](https://pubmed.ncbi.nlm.nih.gov/11799843/)), which
argues against superoxide as the mediator.

**The number.** Every reported adrenochrome effect on heart tissue sits at
**3.6 µM at the most sensitive endpoint and 100 µM for actual damage**. This
project's own modelling of the plasma steady state (Q2) gives **9 to 181 pM**.

| | concentration | ratio to modelled plasma (39 pM) |
|---|---|---|
| damage threshold, Wheatley and Rump | 100 µM | **~2,600,000×** |
| most sensitive endpoint, Rump 1995 EC50 | 3.6 µM | **~92,000×** |
| aminochrome mitochondrial effects | 75 µM | ~1,900,000× |
| modelled plasma steady state | 9 to 181 pM | 1 |

**Roughly five to seven orders of magnitude.** For comparison, that gap is wider
than the gap between a therapeutic dose of most drugs and their lethal dose.

**What is established, part four: this class of compound cannot spread.** The most
recent review from the Chilean group makes a point that follows directly from the
instability discussed in Q4
([Huenchuguala and Segura-Aguilar 2024](https://doi.org/10.3390/antiox13091125)):
aminochrome "is rapidly reduced by flavoenzymes and/or forms adducts with
proteins, which implies that it is **impossible for it to have a propagative
neurotoxic effect on neighboring neurons**". They build a "single-neuron
degeneration model" on exactly that. The same chemistry that made adrenochrome
almost impossible to study in the 1950s also confines whatever it does to the cell
that made it.

**The body does have a specific defence against adrenochrome, but it is not
either of the two that get cited, and getting this right took two corrections.**

The famous pair protect against **aminochrome**. **DT-diaphorase** (NQO1, also
called quinone reductase 1) reduces aminochrome by two electrons straight to the
stable leuco form, skipping the one-electron radical, and is expressed in the very
neurons at risk. **Glutathione transferase M2-2** conjugates it and is supplied to
neurons by astrocytes inside exosomes
([Segura-Aguilar et al. 2022](https://doi.org/10.3390/antiox11020296)). Together
they are why, as Segura-Aguilar puts it, healthy people reach old age with these
neurons intact despite making aminochrome inside them every day. An earlier
version of this section cited both as defences against adrenochrome. **Neither
one is.**

- **GST M2-2 barely touches adrenochrome.** Specific activity **630 against
  148,000 for aminochrome, a factor of 235**, and the paper states M2-2 was the
  best enzyme for every quinone tested except adrenochrome
  ([Baez et al. 1997](https://doi.org/10.1042/bj3240025)). Numbers under Q6.
- **DT-diaphorase does not touch it at all.** Fu, Buryanovskyy and Zhang tested
  this directly and report that **"QR1 showed no catalytic activity toward
  adrenochrome with any of the electron donors"**
  ([JBC 283:23829, 2008](https://doi.org/10.1074/jbc.M801371200)).

**The enzyme that does handle adrenochrome is quinone reductase 2 (NQO2), and it
is very good at it.** The same paper reports QR2 is **"specific for the reduction
of adrenochrome"**, with **Km 34 µM and a catalytic efficiency near the diffusion
control limit, kcat/Km of about 10⁸ M⁻¹s⁻¹**. That is close to the ceiling for any
enzyme: essentially every encounter between enzyme and substrate produces a
reaction. They also solved the **crystal structure of QR2 with adrenochrome
bound**, and traced the whole specificity difference to the side-chain rotation of
a single residue, phenylalanine 106, which is why the structurally similar QR1
cannot do the same job. So this is not an inference: there is a human enzyme with
a solved structure whose apparent speciality is reducing adrenochrome, by the
two-electron route that skips the radical.

**Two caveats keep this from being a blanket reassurance.** First, QR2 only works
with its own electron donors: with NADH it had **no activity on adrenochrome at
all**, and the authors note this "separates QR2 from NADH that is involved in the
general cellular redox state". Whether its preferred donor is abundant where it
would be needed is a separate question this paper does not settle. Second, both
genes that matter here are polymorphic in humans: GSTM1 is deleted in about half
of Caucasians, and the QR2 promoter carries a 29 base-pair insertion/deletion that
the authors note is "associated with various neurological disorders", Parkinson's
among them.

**The nearest thing to human data points the same way, for a different reason.**
Carbazochrome, adrenochrome's deliberately stabilised derivative, has been through
randomized controlled trials in roughly 350 surgical patients with no safety
signal, including one trial that screened for silent clots by ultrasound (Q8).
That is not evidence about adrenochrome, because the derivative exists precisely to
cap the reactive chemistry. But it does mean the scaffold itself is not inherently
toxic to people, and that what makes adrenochrome a hazard in a dish is the part
chemists removed to make a medicine.

**So the corrected picture is cleaner than either version before it.** The
aminochrome defences do not carry over, and anyone citing the astrocyte exosome
story about adrenochrome, this document included until recently, is borrowing a
result from a different molecule. But adrenochrome is not undefended. It has its
own enzyme, working by the safe two-electron route, running near the physical
speed limit, with a crystal structure to show for it. This strengthens the
section's conclusion rather than weakening it, and it strengthens it with
different evidence than the concentration gap does.

**Where the record stops, and what is genuinely open.**

1. **The one-electron reduction is the real hazard, and it is not well quantified
   for adrenochrome.** Kalyanaraman's review notes "evidence for increased
   toxicity (e.g. myocardial necrosis) from adrenochrome **in the presence of the
   reducing agents, ascorbic acid and cysteine**"
   ([Environ Health Perspect 64:185](https://doi.org/10.1289/ehp.8564185)). The
   danger is not the stable red compound; it is redox cycling back through the
   radical. Nobody has measured the partition between one-electron and two-electron
   reduction for adrenochrome specifically in a tissue.
2. **Nobody has repeated the Winnipeg work with modern methods.** Three groups
   disagreed in the 1980s and 1990s and the question was dropped rather than
   resolved. The uptake study ([Fliegel et al. 1985](https://pubmed.ncbi.nlm.nih.gov/3850768/))
   showing adrenochrome binds irreversibly to the sarcolemma has never been
   followed up.
3. **Whether the aminochrome mechanisms transfer to adrenochrome at all is
   assumed, not shown.** Adrenochrome has an N-methyl group and a side-chain
   hydroxyl that aminochrome lacks, and Q4 and the dopachrome comparison both show
   that small structural differences move rates in this family by two orders of
   magnitude.

**Simulation verdict: partly computable, and the useful part is the redox
partition.** The one-electron and two-electron reduction potentials of
adrenochrome against those of aminochrome are a standard quantum-chemistry
calculation, and they would say whether adrenochrome is more or less prone than
aminochrome to the radical cycling that the literature identifies as the actual
hazard. That is a real, answerable question with a published comparator.
*Cost: hours on one GPU; the same calculation this project already has running.*
**What it would not prove:** anything about whether this happens in a cell.
Reduction potentials do not tell you which enzyme wins in a cytosol, and a
calculated potential is not a toxicology result. The concentration gap above comes
from measurements, not from simulation, and it is the load-bearing number here.

---


## Checking a claim about amphibians

*Sources in this section were retrieved from PubMed. This section checks a
comparative-biology claim against the primary literature. It is not about
obtaining anything from any organism.*

The claim, as it was actually made, is that the historical sources were **frog and
ox glands**, so the idea of taking the material from people makes no sense.
**The conclusion is sound and the ox half is exactly right. The frog half is right
about the animal but wrong about the role, and the strongest argument is not a
biological argument at all.**

**Ox glands were the real thing.** Jokichi Takamine crystallised adrenaline from
the adrenal glands of **beef cattle** in 1900, patented it in 1901, and produced it
commercially with Parke, Davis and Company under the name Adrenalin. A single
preparation took at least a kilogram of glands. Slaughterhouse bovine adrenals were
the world's supply of adrenaline, and the adrenal medulla is where the compound is
most concentrated in any animal. That is the correct answer to "where did it come
from", and it is an ox.

**Frogs are in this history too, but as the test, not the source.** Frog
preparations were standard assay tissue in early catecholamine pharmacology: the
frog pupil, the perfused frog arteriole, later the isolated frog heart, which
survives for hours in oxygenated Krebs solution. They were used to measure how much
adrenaline activity a preparation had. They were not a supply of it, and the
contemporary literature found them unreliable even for measuring: an Edinburgh
study of methods for standardising suprarenal preparations judged the frog pupil
response uncertain and the perfused frog arteriole "tedious and uncertain", and a
1972 study of isolated perfused frog hearts found the minimum effective adrenaline
concentration varying between individual hearts across **six orders of magnitude**,
from 10⁻¹¹ to 10⁻⁵ g/mL. So frog tissue in this story is something adrenaline was
measured *on*, not something it was taken *from*.

That distinction is worth keeping because it runs the same way as the skin
chemistry below: adrenaline's relationship to frog tissue is as a **stimulus**, not
as cargo.

**Frog skin is not a store of it either.** Sjöberg applied the
Falck-Hillarp fluorescence technique to frog skin and found the bright
fluorescence in the granular gland came from the secretory granules filling the
lumen, in the spectral range of **5-hydroxytryptamine**, with brightness
indicating "a very high content of this amine". Then the sentence that settles it:

> "Fluorimetric analysis showed that **no catecholamines were present in the
> secretion**."

([Acta Physiol Scand 100:452, 1977](https://doi.org/10.1111/j.1748-1716.1977.tb05970.x))

Bennett and colleagues reached the same place in *Xenopus laevis*, finding high
levels of **5-HT and thyrotrophin releasing hormone** specifically in the dermal
granular glands
([Comp Biochem Physiol C 72:257, 1982](https://doi.org/10.1016/0306-4492%2882%2990092-2)).
Frog skin glands are a serotonin store. Adrenaline's role there is as the
**trigger**: it is the signal that makes the glands discharge, through
alpha-adrenoceptors on the myoepithelial cells that squeeze them
([Holmes et al. 1977](https://doi.org/10.1016/0309-1651%2877%2990051-0)). That is
almost the opposite of being a reservoir.

**Toads are a different animal, and for them the catecholamine claim holds.**
Regueira and
colleagues, working histologically on the bufonid *Rhinella arenarum*, found that
the granular glands of the large warts and the central parotoid region "**contain
catecholamines**, lipids, and glycoconjugates", while the dorsal glands between
the warts contain protein instead
([Anat Rec 299:141, 2016](https://doi.org/10.1002/ar.23284)). So the catecholamine
claim is specifically a **toad parotoid** claim, not a general frog-skin claim.
Those are different families, and the 1977 study found the opposite in the frogs
it examined.

**The genuine comparative fact is in the adrenal gland, and it turns out to be
seasonal.** Capaldo and colleagues counted chromaffin granules in the interrenal
gland of the newt *Triturus carnifex* and found the balance shifts through the
year:

| | noradrenaline granules/µm² | adrenaline granules/µm² |
|---|---|---|
| March | 3.88 | 3.36 (nearly equal) |
| July | 7.42 | **0.32** (almost none) |

([J Morphol 259:33, 2004](https://doi.org/10.1002/jmor.10157))

In July this animal's chromaffin cells are almost pure noradrenaline. So
"amphibians have more adrenaline" is not even a stable statement about amphibians.
It depends on the month. Across vertebrates generally, adrenal chromaffin cells
are present in mammals, birds, reptiles, amphibians and bony fish alike, with
amphibians in the same range as birds and reptiles
([Wolfensberger et al. 1995](https://doi.org/10.1007/BF00307798)).

**The strongest argument is industrial chemistry, and it is not close.**
Adrenaline has been made by **total chemical synthesis since 1904**, when
Friedrich Stolz at Hoechst produced it from an ordinary coal-tar-derived aromatic
feedstock. It was the first artificial production of a hormone (Stolz F, "Ueber Adrenalin und
Alkylaminoacetobrenzcatechin", *Ber. dtsch. chem. Ges.* **37**:4149-4154, 1904;
cited without a link because no DOI for it could be verified against Crossref,
and this document does not print URLs it has not checked).
Before that the commercial source was the bovine adrenal gland described above.
And adrenochrome is a single oxidation step from adrenaline, which is the whole
point of Green and Richter's 1937 paper.

So the premise fails for a reason that has nothing to do with comparative biology:
**for 120 years there has been no reason for any biological source at all.** The
material is a bulk-chemical problem, and has been since before the First World
War. Arguing about which animal has more of it concedes a premise that the 1904
literature already closed.

### Does it matter that the source was an animal rather than a human?

This is the sharper version of the question and it deserves a direct answer.
**The instinct behind it is correct, and it is one of the hardest-learned lessons
in twentieth-century medicine. It just does not apply to this particular
molecule, and the reason is specific rather than reassuring-sounding.**

**Where the instinct is exactly right: hormones that are proteins.** Taking a
hormone out of glands and putting it into people has caused catastrophe, and the
clearest case is growth hormone. From 1963 to 1985 roughly **10,000 children**
were treated with growth hormone extracted from cadaver pituitary glands. The
pooled product transmitted **Creutzfeldt-Jakob disease**, a fatal
neurodegenerative prion disease, and the programme was stopped in 1985
([Rappaport 1987, Neurology 37:1520](https://doi.org/10.1212/wnl.37.9.1520)).
Animal-sourced insulin raised the other version of the problem: because an
insulin molecule is a chain of amino acids whose sequence differs between
species, bovine and porcine insulin differ from human insulin at a few positions,
and the immune system can recognise that difference and react to it. So "material
from glands, from another species or another person, can hurt you" is not
paranoia. It is documented history with a body count.

**Why it does not carry over to adrenaline or adrenochrome: these are small
molecules, not proteins.** Adrenaline is a single compound, C9H13NO3, 183 daltons,
with one chiral centre. There is no bovine adrenaline the way there is bovine
insulin, because there is no sequence to differ. An ox, a frog and a human that
make adrenaline all make **the identical molecule**, atom for atom. Adrenochrome
is likewise one compound, C9H9NO3. A protein hormone is a long chain that each
species spells slightly differently; a small molecule is a single arrangement of
twenty-six atoms that is either that arrangement or something else. This is why
adrenaline could be replaced by a synthetic in 1904 while insulin had to wait for
recombinant DNA in the 1980s.

**But the history did have a real purity problem, and it runs the opposite way to
the intuition.** Two things, both documented:

1. **The contaminants, not the hormone.** The trouble with crude gland extracts
   was everything else in them. That is precisely why Takamine's achievement was
   **crystallising** adrenaline rather than merely extracting it, and why the
   synthetic route mattered: it starts from a defined feedstock with no animal
   material in it at all.
2. **The mirror-image problem, which inverts the question.** Adrenaline from a
   gland is a single mirror image, the levorotatory form. Stolz's 1904 synthetic
   was a **racemate**, an even mix of both mirror images, and the other one is far
   weaker. Arthur Cushny's work on exactly this is cited as the **first clear
   demonstration that optical isomers differ in pharmacological action**, a
   landmark in its own right. So in the historical record the **animal-derived
   material was the pure, fully active substance and the synthetic was the
   adulterated one**, which is the reverse of what the worry predicts. The size of
   the difference is not settled by the sources consulted here: Cushny is reported
   as finding the natural form about twice as potent as the racemate, while an
   early physiological chemistry textbook puts the active isomer at "at least 15
   times" the other. Those disagree, and this document does not resolve them.

**The species difference that is real.** What does vary between animals is not
what adrenaline *is* but **how much of it there is relative to noradrenaline**, and
that varies even within one animal across a year, as the newt data above shows:
nearly equal in March, almost pure noradrenaline by July. That is a genuine,
measurable, interesting species and season difference. It is a difference in the
mixture, not in the molecules, and it would change what you got out of a gland
rather than making what you got out of it chemically foreign.

**So the honest answer has two halves.** The worry is sound reasoning and in the
case of pituitary growth hormone it was tragically correct. Applied to adrenaline
and adrenochrome it does not hold, because a small molecule has no species
identity to carry. The things that genuinely went wrong with gland-derived
adrenaline were contamination and the wrong mirror image, and both of those were
solved by chemistry over a century ago.

---

**What this does not establish.** The frog-as-assay-tissue account above is
assembled from secondary summaries of the early standardisation literature and one
1972 frog-heart paper; the primary Edinburgh paper has not been read in full for
this document, and the claim that frog preparations were never used as a *source*
is an argument from how the literature uses them, not a documented negative. The
1977 frog-skin result is one study with the methods of its day, on the frogs it examined, and a null result for catecholamines
by fluorimetry is weaker than a modern mass-spectrometric null would be. If
anything turns on frog skin specifically, it deserves a modern assay. The toad
parotoid result is histochemical, which shows presence rather than quantity: no
one in this literature reports µg/g figures for parotoid catecholamines that could
be set against the adrenal.

---

## The computation that was run

The cheapest worthwhile calculation, run locally. Three Python scripts, no
specialised chemistry packages, because none were installed and installing them
was not the best use of the session (see "What was not feasible" below).

All inputs are in [`data/literature_constants.json`](data/literature_constants.json),
each with its source. Code in [`code/`](code/), outputs in [`results/`](results/).

### Kinetics and identifiability ([`code/kinetics.py`](code/kinetics.py))

A lumped four-pool model (adrenaline → adrenochrome → adrenolutin → dark products)
driven by the published pseudo-first-order rate constant.

**Self-consistency check.** Model initial rate 8.61 × 10⁻⁷ M/s against the published
8.7 × 10⁻⁷ M/s: a 1% agreement, confirming the rate law was implemented as the
authors intended. Adrenaline half-life 209 s; 44.9% consumed in 180 s.

**Result 1, withdrawn: the "extinction-coefficient contradiction".** Closing the
mass balance gives an effective ε₃₄₇ ≈ **3 522 M⁻¹cm⁻¹** (3 351–3 693). This was
originally reported as contradicting a published 140 000 at 311 nm by a factor of
39.8. **That comparison was wrong and the claim is withdrawn**; see Q1. The
published figure is a deconvolved component of a sulfite-containing mixture,
tentatively assigned, and the 347 nm band has three contributors rather than one,
so dividing its absorbance by total adrenaline yields a mixture average and not
any compound's ε. The arithmetic stands; what it was said to prove does not.

**Result 2: a bound on adrenochrome's lifetime.** The 2023 paper calls the 480 nm
band "insignificant" without quantifying it. That word does real work, and the
bound depends entirely on it:

| If peak A₄₈₀ ≤ | then t½(adrenochrome) ≤ |
|---|---|
| 0.01 | 2.0 s |
| 0.02 | 4.0 s |
| 0.05 | 10 s |
| 0.10 | 20 s |
| 0.20 | 40 s |
| 0.41 | 82 s |

The 1943 patent's 40 seconds in dilute ammonia matches only if that band was near
A = 0.2, which in a 1 cm cell is a plainly visible pink, not an "insignificant"
one. So either the word is doing too much work, or the patent's endpoint for
"decomposition" is not loss of the 480 nm band. Both are worth knowing; neither is
currently resolved.

**Result 3: why one wavelength cannot count steps.** Fitting sequential equal-rate
chains of varying length to a simulated 347 nm trace with 2% noise:

| Hidden steps | RMSE | × the noise |
|---|---|---|
| 1 | 0.01516 | 1.84 |
| 2 | 0.01116 | 1.36 |
| 3 | 0.00940 | 1.14 |
| 5 | 0.00817 | 0.99 |
| 8 | 0.00802 | 0.98 |

One step is distinguishable. **Three, five and eight are not**, their RMSEs span
only 1.17×, all at or below the noise. A rising absorbance curve at a single
wavelength tells you "more than one step" and then stops. This is a formal reason
why two careful labs could watch the same colour develop and report different
mechanisms without either being careless.

![kinetics](results/fig1_kinetics.png)
![identifiability](results/fig2_identifiability.png)

### Carrying the rate to physiological pH ([`code/ph_scaling.py`](code/ph_scaling.py))

| pKa assumed | t½ at pH 7.4 | share of adrenaline turnover |
|---|---|---|
| 8.6 | 1.9 h | 1.7% |
| 9.3 | 8.6 h | 0.38% |
| 10.0 | 36.6 h | 0.09% |

This is the quantitative content of Giulivi and Cadenas's "extremely slow or
nonexistent at physiological pH". Implied plasma steady state: **9 to 181 pM**.
Against Millar's 1959 methods-section limit of **1.09 nM**, that is **6x to 121x
too insensitive** (about 28x at the mid-range pKa); against the modern derivative
method, **16x**, i.e. 1.2 orders of magnitude short. An earlier version of this
table used a 1963 trade-press figure of ~112 nM and so claimed ~2 850x; that
input was wrong by two orders of magnitude and is corrected here.

The pKa assignment for adrenaline is itself disputed in the literature (8.6–10.0),
which is why three rows appear rather than one. The spread is the honest answer.

![pH scaling](results/fig3_ph_scaling.png)

### The colour ([`code/colour.py`](code/colour.py))

Model Gaussian absorbance bands at the literature band centres, summed over the
running cascade, converted to CIE XYZ under an equal-energy illuminant (so plain
buffer is white by construction) and rendered as sRGB. Band *centres* and the one
visible ε are from the literature; band *widths* are assumed (60–110 nm FWHM),
and that assumption is tested below.

This produced the strongest result in the project, though not by the route first
claimed. The first version of this section reported that the red never appears.
That was true of the inputs it was given and false of the chemistry, and the
difference turned out to be one bad rate constant.

Holding the pH 7–8 formation rate fixed and asking how long adrenochrome must
survive:

| Target redness | Required t½(adrenochrome) | as a fraction of the formation half-life |
|---|---|---|
| a* ≥ 5 | 50 min | 0.18× |
| a* ≥ 15 | **287 min (4.8 h)** | 1.03× |
| a* ≥ 30 | 78 h | 16.8× |

**The model therefore demanded an adrenochrome half-life of about 287 minutes for
the reported red to appear.** Nothing in the chain that produced that figure was
fitted to a colour or to a stability measurement: it came from published band
centres, one published extinction coefficient, the published formation rate and
the CIE 1931 observer.

**Heacock and Mattok measured 309 minutes in 1963**
([Can J Chem 41:139](https://doi.org/10.1139/v63-018), Table II: k₁ = 22.4 × 10⁻⁴
min⁻¹ in 8.50 × 10⁻⁵ M NaOH at 35 °C). The prediction and the measurement agree
to **7%**.

| regime | adrenochrome t½ | peak a* | end colour |
|---|---|---|---|
| alkaline assay, 10 min | 0.2 min | 1.61 | `#fff4e8` |
| pH 7-8, the 1943 patent's figure | 35 min | 3.96 | `#f3c394` |
| what the reported colours demand | 290 min | 15.54 | `#fdc495` |
| **measured, Heacock and Mattok 1963** | **309 min** | **33.0** | `#f4c08f` |

So the "tension between two parts of the literature" that the earlier draft
claimed was not a tension in the literature at all. It was this project using a
1943 patent's decomposition claim as though it were a half-life for the
rearrangement, when a measured value had existed since 1963. With the measured
constant the historical blood-red solutions are exactly what the chemistry
produces. **The finding is now a successful prediction rather than a discrepancy,
which is a better outcome and a less flattering story.**

![colour strips](results/fig5_colour_strips.png)
![red regime](results/fig6_red_regime.png)

**Two caveats, both of which I checked rather than waved at.**

*Concentration.* Even the "demanded" regime renders amber, not cherry red, at the
0.26 mM of a spectrophotometric assay. Scaling concentration at the same peak moment:

| Starting adrenaline | a* | rendered |
|---|---|---|
| 0.26 mM | 15.5 | pale amber |
| 0.52 mM | 27.7 | orange |
| 1.04 mM | 43.5 | strong orange-red |
| 2.08 mM | 57.1 | red |
| 4.16 mM | 62.1 | deep red |

A millimolar solution does go properly red. So the historical descriptions are
consistent with the published spectra, provided the solutions were preparative
concentrations, not assay concentrations. Which is exactly what a 1950s bench would
have had.

*Band shape.* The depth of colour follows from the published ε; the hue also depends
on the band width, which I assumed. Varying it from 80 to 200 nm FWHM moves the
rendered colour from #ffc472 (amber) through #ff8253 to #da6c52 (red-brown). **The
hue in these figures should not be trusted to better than "warm orange to red".**
The *a** values, which drive every conclusion above, are much less sensitive.

![species spectra](results/fig4_species_spectra.png)

### What these numbers do and do not show

**They do show:** that two published extinction coefficients cannot both be right;
that the 1958–63 negative blood results were far below the sensitivity needed to
mean anything; that a single-wavelength kinetic trace cannot distinguish three steps
from eight; and that the published colour sequence requires a longer-lived
adrenochrome than the patent's stability figure allows.

**They do not show:** anything about what adrenochrome does in a person. Every
number above is arithmetic on other people's measurements, run forward through a
lumped model with assumed band widths and a disputed pKa. The model has no metal
catalysis, no enzymes, no ascorbate, no glutathione and no protein binding. It is a
consistency engine for the literature, not a simulation of biology. Where it
disagrees with the literature, the most likely explanation is still that the model
is too simple: the second most likely is that one of the published numbers is wrong,
and the point of the exercise is that in at least one case the second explanation
looks hard to avoid.

### What it took to get the quantum chemistry running

An earlier draft of this document said the quantum chemistry was not feasible here,
on the grounds that no package was installed and that PySCF has no Windows wheels.
The second half of that was wrong, and it is recorded here because it changed the
shape of the project.

PySCF 2.15.1 installs on Windows without trouble under Python 3.12, together with
RDKit and geomeTRIC. The install failure that produced the original claim was h5py
having no wheel for Python 3.15, which is a dependency problem specific to that
interpreter, not a PySCF platform limitation. A Python 3.12 environment fixed it in
one command.

The real obstacle was memory, and it took three failed runs to diagnose honestly.
The first two failures were blamed on the DFT integration grid and "fixed" by
shrinking the basis and the memory cap, which did not help. The actual allocation
that failed was the PCM cavity's pair matrix, which scales as the square of the
number of surface tesserae: PySCF's default `lebedev_order = 29` puts about 185
tesserae on every atom, so a 26-atom molecule asks for a 5,560 x 5,560 x 3 array,
about 708 MiB in one block. Dropping to `lebedev_order = 17` (about 75 per atom)
reduces that roughly sixfold. That got the SCF to converge for the first time, but
the machine had only about 1.6 GB free of 16 GB, and every run still died somewhere:
in the TD-DFT response solver, or in the gradient's grid blocks, or when two jobs
competed. The calculations are not large. The machine was simply full.

They are therefore running on Kaggle, which gives about 30 GB, from a single
self-contained script mirroring [`code/tddft.py`](code/tddft.py) and
[`code/redox.py`](code/redox.py) with the memory caps lifted and the cavity back at
full density. Results are written after every molecule so a timeout still leaves
whatever finished. **Cost: nothing.** The earlier estimate of $100-250 of cloud
compute was wrong by the full amount; a free tier is enough for molecules this size.

**A second correction, about GPUs.** An earlier version of this section said GPUs
would not help. That was also wrong. Running the same calculations through
[GPU4PySCF](https://github.com/pyscf/gpu4pyscf) 1.9.4 on a rented A100, the
geometry optimisation of adrenaline finished in **43 to 54 seconds against 1,371
seconds on CPU**, a speedup of about **25 times**. Geometry optimisation is the
expensive step here, so that is the number that matters.

**But GPU TD-DFT does not work in this configuration, and the error message sends
you the wrong way.** With the solvent model switched on, the excited-state solver
fails with `RuntimeError: GGT matrix is not positive definite. SCF not correctly
converged is likely to cause this error.` Taking that hint at face value, the SCF
was tightened to `conv_tol = 1e-11`, `conv_tol_grad = 1e-8` and a denser
integration grid. **The SCF then converged, confirmed, and the failure was
identical.** Removing density fitting did not help either. So the convergence
advice in the message is a red herring for this case, and the problem appears
specific to gpu4pyscf's TD-DFT-with-PCM path rather than to the reference
wavefunction.

The arrangement that works, and the mistake worth naming: the original fallback
let the *whole function* retry on CPU, which re-optimised the geometry there and
spent about 1,371 seconds per molecule reproducing a result the GPU already had.
The fix keeps the GPU geometry and moves **only** the excited-state solve to the
CPU. Anyone running TD-DFT with a continuum solvent on gpu4pyscf should expect to
split the job this way rather than treating the GPU as all-or-nothing.

One important correction to any claim of novelty: **TD-DFT spectra of these compounds
already exist.** Guzov and colleagues published computed spectra for adrenaline,
adrenolutin and adrenochrome, with calculated bands at 293 and 369 nm
([J Appl Spectrosc 85:1107, 2019](https://doi.org/10.1007/s10812-019-00766-9)). The
gap is not that nobody has ever run a calculation; it is that nobody has used one to
adjudicate the extinction-coefficient conflict. A PubMed search for
`adrenochrome AND density functional theory` returns three hits, none about
adrenochrome's own electronic structure, so the field is genuinely thin, just not empty.

---

## Where only a lab can help

Stated plainly, because the temptation to over-promise computation is the main
hazard of a document like this:

- **Detecting the compound in human plasma.** The single most informative experiment available. No simulation substitutes.
- **Characterising the dark polymer.** Solid-state NMR and degradative analysis.
- **Measuring the decomposition products across pH.** Stopped-flow plus LC-MS.
- **Whether adrenochrome binds anything in the brain.** Binding panels, and computation should be kept away from this one.
- **Whether carbazochrome works.** Clinical trials. Nothing else counts.
- **Resolving the extinction coefficient definitively.** Computation can tell you which order of magnitude; only a measurement with an internal standard closes it.

---

## Sources

Primary literature cited above, with links:

- Ivanova MA, Nefedova EK, Mal'tseva EM, Kalenskii AV, Zvekov AA. [Study of adrenalin autooxidation with UV-Vis spectroscopy methods](https://doi.org/10.47612/0514-7506-2022-89-5-701-708). *Zh Prikl Spektrosk* 89:701 (2022); CC-BY Russian original of *J Appl Spectrosc* 89:905. **Read in full.** The source of the 140 000 figure, and of its conditions: sulfite present, spectra deconvolved, assignment tentative, three products absorbing at 347 nm.
- Green DE, Richter D. [Adrenaline and adrenochrome](https://doi.org/10.1042/bj0310596). *Biochem J* 31:596 (1937). The isolation and naming.
- LaBrosse EH, Axelrod J, Kopin IJ, Kety SS. [Metabolism of 7-³H-epinephrine-d-bitartrate in normal young men](https://doi.org/10.1172/JCI104251). *J Clin Invest* 40:253 (1961). Read for its methods: confirms the NIMH group recovered catecholamines on alumina columns. It is not itself a search for adrenochrome, and does not mention the compound.
- Heacock RA, Mattok GL. [The chemistry of the aminochromes, Part V](https://doi.org/10.1139/v63-018). *Can J Chem* 41:139 (1963).
- Heacock RA, Nerenberg C, Payza AN. [The chemistry of the "aminochromes", Part I: the preparation and paper chromatography of pure adrenochrome](https://doi.org/10.1139/v58-124). *Can J Chem* 36:853 (1958).
- Borg DC. [Transient free radical forms of hormones: EPR spectra from catecholamines and adrenochrome](https://doi.org/10.1073/pnas.53.3.633). *PNAS* 53:633 (1965). Bears on Q5.
- Kalyanaraman B, et al. [Semiquinone anion radicals of catechol(amine)s, catechol estrogens, and their metal ion complexes](https://doi.org/10.1289/ehp.8564185). *Environ Health Perspect* 64:185 (1985).
- Ito S, et al. [Chemical reactivities of ortho-quinones produced in living organisms](https://doi.org/10.3390/ijms21176080). *Int J Mol Sci* 21:6080 (2020).
- Sugumaran M, et al. [Reactivities of quinone methides versus o-quinones in catecholamine metabolism](https://doi.org/10.3390/ijms17091576). *Int J Mol Sci* 17:1576 (2016).
- Valk AdeT Jr, Price HL. [The chemical estimation of epinephrine and norepinephrine in human and canine plasma. I. A critique of the ethylenediamine condensation method](https://doi.org/10.1172/JCI103337). *J Clin Invest* 35:837 (1956). Open access; read in full. Documents the alumina/catechol preparation step and the sensitivity of both assays of the period.
- Heacock RA, Mattok GL. [The chemistry of the aminochromes, Part V: rearrangements in the presence of sodium hydroxide and zinc acetate](https://doi.org/10.1139/v63-018). *Can J Chem* 41:139 (1963). **Read in full.** Table II is the measured first-order rearrangement of adrenochrome: 2.04e-4 /min in water and 22.4e-4 /min in dilute alkali at 35 C. The number this project needed and did not have.
- Heacock RA, Mahon ME. [The chemistry of the "aminochromes", Part II: the preparation, paper chromatography, and spectroscopic properties of pure adrenolutin; the infrared spectrum of adrenochrome](https://doi.org/10.1139/v58-226). *Can J Chem* 36:1550 (1958). Open access; read in full. The source of the phenoxide-in-alkali statement and the fluorescence maxima.
- Lund A. The fluorimetric series, *Acta Pharmacol Toxicol (Copenh)* vol 5 (1949). **None of it accessible, none of it read.** Bibliographic details verified against PubMed, correcting a wrong DOI carried in an earlier draft of this document:
  - **I. Isolation of the fluorescent oxidation product of adrenaline.** 5(1):75-94. [10.1111/j.1600-0773.1949.tb03375.x](https://doi.org/10.1111/j.1600-0773.1949.tb03375.x), PMID 18119725.
  - **II. The chemical constitution of adrenolutine.** 5(2):121-128. [10.1111/j.1600-0773.1949.tb03378.x](https://doi.org/10.1111/j.1600-0773.1949.tb03378.x), PMID 18143950.
  - **III. A new sensitive and specific method.** 5(3):231-247. [10.1111/j.1600-0773.1949.tb03389.x](https://doi.org/10.1111/j.1600-0773.1949.tb03389.x), PMID 15393454. 143 citations. **This is the assay paper, and an earlier draft of this document did not list it at all.** Its methods section should give a real, primary detection limit for the trihydroxyindole route, which is exactly the number Q2 currently takes second-hand from a 1963 trade-press quote.
  - Lund A. Simultaneous fluorimetric determinations of adrenaline and noradrenaline in blood. *Acta Pharmacol Toxicol* 6(2):137-146 (1950). [10.1111/j.1600-0773.1950.tb03460.x](https://doi.org/10.1111/j.1600-0773.1950.tb03460.x), PMID 24537959.

  Open Access Button lists Part III explicitly as **Closed**, so there is no open copy to find; parts I and II return no open copy either. The route is a library or interlibrary request to Wiley.
- Macarthur H, Westfall TC, Riley DP, Misko TP, Salvemini D. [Inactivation of catecholamines by superoxide gives new insights on the pathogenesis of septic shock](https://doi.org/10.1073/pnas.97.17.9753). *PNAS* 97:9753 (2000).
- Giulivi C, Cadenas E. [Oxidation of adrenaline by ferrylmyoglobin](https://doi.org/10.1016/s0891-5849%2898%2900027-6). *Free Radic Biol Med* 25:175 (1998).
- Matthews SB, Henderson AH, Campbell AK. [The adrenochrome pathway: the major route for adrenalin catabolism by polymorphonuclear leucocytes](https://doi.org/10.1016/s0022-2828%2885%2980133-4). *J Mol Cell Cardiol* 17:339 (1985).
- Baez S, Segura-Aguilar J, Widersten M, Johansson AS, Mannervik B. [Glutathione transferases catalyse the detoxication of oxidized metabolites (o-quinones) of catecholamines](https://doi.org/10.1042/bj3240025). *Biochem J* 324:25 (1997).
- Solano F, Hearing VJ, García-Borrón JC. [Neurotoxicity due to o-quinones: neuromelanin formation and possible mechanisms for o-quinone detoxification](https://doi.org/10.1007/BF03033287). *Neurotox Res* 1:153 (2000).
- Segura-Aguilar J, et al. [Aminochrome as a preclinical model for Parkinson's disease](https://doi.org/10.3390/antiox11020296). *Antioxidants* 11:296 (2022).
- Segura-Aguilar J, et al. [Astrocytes protect dopaminergic neurons against aminochrome neurotoxicity](https://doi.org/10.4103/1673-5374.335690). *Neural Regen Res* 17:1861 (2022).
- Bindoli A, Rigobello MP, Galzigna L. [Toxicity of aminochromes](https://doi.org/10.1016/0378-4274%2889%2990180-x). *Toxicol Lett* 48:3 (1989).
- Harada S, Tachikawa H, Kawanishi Y. [Glutathione S-transferase M1 gene deletion may be associated with susceptibility to certain forms of schizophrenia](https://doi.org/10.1006/bbrc.2001.4347). *BBRC* 281:267 (2001).
- Dhalla KS, Ganguly PK, Rupp H, Beamish RE, Dhalla NS. [Measurement of adrenolutin as an oxidation product of catecholamines in plasma](https://doi.org/10.1007/BF00421086). *Mol Cell Biochem* 87:85 (1989).
- Hu C, et al. [Determination of carbazochrome sodium sulfonate in human plasma by LC-ESI-MS/MS](https://doi.org/10.1016/j.jchromb.2014.01.014). *J Chromatogr B* 951-952:1 (2014).
- Brustugun J, Kristensen S, Tønnesen HH. Photostability of epinephrine: the influence of bisulfite and degradation products. *Pharmazie* 59:457 (2004). [PMID 15248461](https://pubmed.ncbi.nlm.nih.gov/15248461/).
- Mal'tseva/Ivanova et al. [Kinetics of adrenaline autoxidation](https://doi.org/10.3390/antiox12081530). *Antioxidants* 12:1530 (2023).
- Ivanova et al. [Spectral characteristics of adrenaline oxidation products](https://doi.org/10.1007/s10812-022-01446-x). *J Appl Spectrosc* 89:905 (2022).
- Guzov et al. [Calculated electronic spectra of adrenaline and its oxidation products](https://doi.org/10.1007/s10812-019-00766-9). *J Appl Spectrosc* 85:1107 (2019).
- Kazin, Guzov, Moshareva, Pliss. [Magnetic field effect in adrenaline oxidation](https://doi.org/10.3390/magnetochemistry8070070). *Magnetochemistry* 8:70 (2022).
- Misra HP, Fridovich I. [The role of superoxide anion in the autoxidation of epinephrine and a simple assay for superoxide dismutase](https://doi.org/10.1016/S0021-9258%2819%2945228-9). *J Biol Chem* 247:3170 (1972).
- Wyman C, Sloan PP, Shirley P. [Simple analytic approximations to the CIE XYZ color matching functions](https://jcgt.org/published/0002/02/01/). *JCGT* 2(2):1 (2013)., used for the colour rendering, not for the chemistry.

---

*Research document. Not medical advice. No preparation method, dose, route of
administration or source appears here or in any of the code.*
