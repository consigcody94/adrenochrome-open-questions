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

**1. Resolve the adrenolutin extinction-coefficient conflict.** The derived value
from mass balance is ~3 500 M⁻¹cm⁻¹ at 347 nm. The same research group reports
140 000 M⁻¹cm⁻¹ at 311 nm. Those differ by a factor of 40, and reconciling them
would require only ~2.5% of the adrenaline to end up as adrenolutin, which the
group's own HPLC contradicts. One of the published numbers is wrong, and which one
matters for every assay built on the 347 nm band, including decades of superoxide
dismutase measurements. This is checkable in an afternoon by anyone with the
compound and a spectrophotometer, and it is computationally approachable too.
*Cost: near zero to state the contradiction precisely (done below); a few hundred
dollars of cloud compute to put a TD-DFT oscillator strength against it.*

**2. Point a modern mass spectrometer at the parent compound in plasma.** The
"adrenochrome was never found in blood" result is from 1958–63, with an assay
that could see about 112 nM. The chemistry predicts 9–180 pM. That assay was
~2 850× too insensitive. It could not have found the compound whether or not it
was there. Meanwhile the *stable derivative*, carbazochrome sodium sulfonate, is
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

**What is established.** Adrenochrome rearranges to adrenolutin (3,5,6-trihydroxy-
1-methylindole) in alkali. The 347 nm band is the basis of a large body of assay
work. Ivanova and colleagues report ε = 140 000 M⁻¹cm⁻¹ at 311 nm and
129 000 M⁻¹cm⁻¹ at 373 nm for adrenolutin
([J Appl Spectrosc 89:905, 2022](https://doi.org/10.1007/s10812-022-01446-x)).
The same group's 2023 kinetic run gives a measured ΔA₃₄₇ of 0.411 ± 0.020 over
three minutes at pH 10.65, starting from 2.6 × 10⁻⁴ M adrenaline with
k_obs = 13.2 M⁻¹s⁻¹ ([Antioxidants 12:1530, 2023](https://doi.org/10.3390/antiox12081530)).

**Where the record stops.** Those two sets of numbers are not consistent with each
other. Running the published rate law forward for 180 s consumes 44.9% of the
adrenaline. If essentially all of it becomes adrenolutin, closing the mass balance
against the measured absorbance requires ε₃₄₇ ≈ **3 522 M⁻¹cm⁻¹** (range
3 351–3 693 over the stated error). That is **40× smaller** than the reported 311 nm
figure. Band ratios cannot plausibly cover a factor of 40: 347 nm lies *between*
the two reported maxima, 36 nm above one and 26 nm below the other, so it sits in
the overlap of two bands of ε ≈ 130 000–140 000, not in a trough beyond them. Even
a deep minimum between two such bands would leave several tens of thousands.
The alternative is that only ~2.5% of the adrenaline ends as adrenolutin, which
the group's own chromatography does not support.

Put most carefully, the claim is not that any one number is wrong. It is that
**three published numbers cannot all be right at once**: the rate constant
(13.2 M⁻¹s⁻¹), the absorbance change (ΔA₃₄₇ = 0.411 in 180 s), and the molar
absorptivity (~10⁵ near 347 nm). Any two of them fix the third, and the third
then contradicts what was published. That is a conflict internal to one group's
own work, which is what makes it checkable rather than a matter of opinion.

**How much the starting concentration could move this.** The paper's methods give
"0.2 mL of a 0.1% solution of epinephrine hydrochloride" made up to 4.26 mL. Read
as 1 g/L of the hydrochloride salt (MW 219.66) that is 2.14 × 10⁻⁴ M; read as 1 g/L
expressed as free base (MW 183.21) it is 2.56 × 10⁻⁴ M. The wording favours the
salt. Both were carried through: the derived ε₃₄₇ is 4 283 or 3 572 M⁻¹cm⁻¹, and the
discrepancy with the reported figure is **33× or 39×**. The ambiguity is worth
17% and changes nothing that matters.

**A sanity check that needs no computer at all.** Turn the reported ε into an
oscillator strength. For a Gaussian band, f ≈ ε_max × FWHM × 4.6 × 10⁻⁹; at a
typical organic band width of 4 500 cm⁻¹, ε = 140 000 implies **f ≈ 2.9**, and
ε = 3 500 implies f ≈ 0.07. An oscillator strength near 3 in one band of a
bicyclic molecule with ten heavy atoms in its ring system would be remarkable.
For scale: indole and tryptophan absorb at 280 nm with ε ≈ 5 500; the largest
ε values in common use belong to far bigger chromophores, chlorophyll *a*'s
Soret band at ≈ 111 000, cyanine dyes at 150 000–250 000, each with a much more
extended conjugated system than a trihydroxyindole has. A small indole with an
ε above chlorophyll's would be an outlier of a kind that does not go unremarked.
This argument is crude (band widths vary, and two overlapping transitions can
share intensity), but it is independent of the kinetics, and it points the same
way.

**What the original source actually says.** Heacock and Mahon prepared pure
crystalline adrenolutin and characterised it
([Can J Chem 36:1550, 1958](https://doi.org/10.1139/v58-226), open access, read
in full). Four things from it bear directly on this question:

- They do **not** report their own extinction coefficients. They state that their
  UV and visible spectra "corresponded well with those previously published",
  citing **Lund, *Acta Pharmacol. Toxicol.* 5, 75 and 121 (1949)**. So the
  canonical absorption data for adrenolutin traces back to a 1949 paper. That
  paper is not in PubMed and is not openly available; it was not read here, and
  the trail for the classical ε ends there.
- "**In alkaline solution the molecule existed in the phenoxide ion form.**" This
  is a primary-source confirmation of the caveat above: the alkaline measurements
  are of an anion, not of neutral adrenolutin.
- The compound's analytical value is **fluorimetric**, not absorptiometric:
  excitation at 405 nm, emission at 490 nm in acetone, and 515 nm in alkali. The
  whole trihydroxyindole family of catecholamine assays is built on measuring
  adrenolutin's fluorescence. That is a weak argument but it points the same way
  as the others: a compound with ε ≈ 140 000 would give ample sensitivity by
  absorbance alone, and the field did not take that route.
- Adrenolutin is a **bright yellow** crystalline solid, consistent with the gold
  in the colour cascade and with the "lemon hue" of the alkaline solution.

**Why it stopped there.** Nobody appears to have cross-checked the two papers
against each other. Extinction coefficients for unstable compounds are notoriously
hard: you cannot weigh out a standard of something that decomposes while you weigh
it, so ε is usually inferred, and inferred values propagate uncorrected for decades.

**What would settle it.** A single careful measurement with an internal standard.
Failing that, a TD-DFT oscillator strength for the adrenolutin chromophore would
say which order of magnitude is right, which is all that is needed here.

**Simulation verdict: Consistency check only → Computable.** The inconsistency is
already demonstrated below with arithmetic, at zero cost. Turning it into a
positive answer needs TD-DFT (ωB97X-D/def2-TZVP with a continuum solvent, several
tautomers): a few hundred CPU-hours, perhaps $50–200 of cloud compute. **What it
would not prove:** a computed oscillator strength within a factor of two is a good
result for this class of molecule, so TD-DFT can tell 3 500 from 140 000, but it
cannot replace a measurement if the true answer is, say, 8 000. **One further
caveat that applies to any calculation here:** adrenolutin is a trihydroxyindole,
and the measurements in question were made in alkali, where it is very likely at
least singly deprotonated. A calculation on the neutral molecule is therefore not
strictly a calculation of the species that was measured. Deprotonating a phenol
usually shifts a band to the red and raises its intensity somewhat, but not by a
factor of forty, which is why the order-of-magnitude question survives the
ambiguity even though a precise ε does not.

---

### Q2. Does adrenochrome form in the living body in any meaningful amount, and could anyone detect it?

**What is established.** Giulivi and Cadenas showed ferrylmyoglobin oxidises
adrenaline through the o-semiquinone to adrenochrome and adrenolutin, and stated
plainly that autoxidation at physiological pH is *extremely slow or nonexistent*
([Free Radic Biol Med 25:175, 1998](https://doi.org/10.1016/s0891-5849(98)00027-6)).
Matthews, Henderson and Campbell found the adrenochrome pathway accounts for over
80% of adrenaline catabolism by stimulated neutrophils, detected at 480 nm within
five minutes ([J Mol Cell Cardiol 17:339, 1985](https://doi.org/10.1016/s0022-2828(85)80133-4)).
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

**Where the record stops.** The human negative results are from 1958–63. Their
detection limit was about 2 × 10⁻⁵ g/L, i.e. ~112 nM.

**A caveat about that number, stated plainly.** It is not from a methods section.
It is "20 millionths of a gram per litre", quoted from E. H. LaBrosse in a 1963
*Chemical & Engineering News* exchange
([C&EN 41(6):4](https://doi.org/10.1021/cen-v041n006.p004)). That is trade-press
reporting of a researcher's remark, not a validated limit of detection, and this
document leans on it for the sensitivity ratio below. The ratio should be read as
an order-of-magnitude statement whose input has not been traced to a primary
source. Finding the actual assay papers from those years, and their stated limits,
is the single cheapest way to firm up or overturn this section. Until then, treat
"~2 850×" as "three to four orders of magnitude, source not primary".

**Why it stopped there.** Because the assay could not have worked. Carrying the
published alkaline rate constant down to pH 7.4 on the phenolate-fraction rate law
gives an autoxidation half-life of 1.9 h (pKa 8.6), 8.6 h (9.3) or 36.6 h (10.0) 
0.09% to 1.7% of adrenaline turnover against roughly two minutes of enzymatic
clearance. Combined with the 1943 patent's observation that adrenochrome is largely
gone in 35 minutes near physiological pH, that implies a plasma steady state of
**9–181 pM** (39 pM at the mid-range pKa). The 1963 assay was **~2 850× too
insensitive**. Those negative results are equally consistent with absence and with
presence at a level nobody could then reach. They settle nothing, and they should
stop being cited as though they do.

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
([Misra & Fridovich, 1972](https://doi.org/10.1016/S0021-9258(19)45228-9)); adrenolutin's
is in the UV. The dark end is generally taken to be a melanin-like polymer, by
analogy with the well-characterised dopamine → aminochrome → neuromelanin route.

**The one external check the colour model passes.** The forward model here takes
published extinction coefficients and published rate constants, runs the cascade,
and pushes the resulting transmittance through the CIE 1931 observer. Nothing in
that chain is fitted to any observed colour. Run at pH 10.65 it predicts that the
red never appears: peak CIELAB a* reaches only 1.6, and the solution is dominated
throughout by adrenolutin's yellow. The paper that supplied the rate constants
describes exactly that solution as having a **"lemon hue"**. The agreement is
qualitative, and one matched adjective is not a validation of the whole model 
but it is an independent observable the model was not built to reproduce, and it
got it right. The same model run at pH 7–8 is what fails to reproduce the reported
red, which is the finding below.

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

**What is established.** The 1943 Liège patent records decomposition times: about
35 minutes near physiological conditions, 4 minutes in dilute acid, 40 seconds in
dilute ammonia. The compound's instability is the reason the stabilised derivative
(carbazochrome) exists at all.

**Where the record stops.** There is no modern, well-controlled decomposition study
across pH with product identification at each point.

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
labs working with a substance that half-decomposes in 35 minutes, with 1950s
transport and storage, could easily have been working with different mixtures
without either knowing it. That is a sufficient explanation for a reproducibility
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
The semiquinone radical intermediate is real and has been observed. The rate depends
on the phenolate fraction, hence steeply on pH. Metal ions catalyse it.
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
well-posed problem that would pin down the intermediate's lifetime. This is the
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
Segura-Aguilar's group has since described the aminochrome paradox and an
astrocyte exosomal GST M2-2 rescue mechanism
([Antioxidants 11:296, 2022](https://doi.org/10.3390/antiox11020296);
[Neural Regen Res 17:1861, 2022](https://doi.org/10.4103/1673-5374.335690)).
Bindoli, Rigobello and Galzigna documented aminochrome redox cycling and thiol
depletion ([Toxicol Lett 48:3, 1989](https://doi.org/10.1016/0378-4274(89)90180-x)).
Separately, Harada and colleagues reported a GSTM1 null allele association with
disorganized-type schizophrenia
([BBRC 281:267, 2001](https://doi.org/10.1006/bbrc.2001.4347)): an interesting
coincidence of pathways that is a long way from being a mechanism.

**Where the record stops.** The adrenochrome/GST M1-1 observation is a single
finding that has not been followed up with structural or kinetic detail.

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

**Where the record stops.** No reliable standard reduction potential for
adrenochrome under physiological conditions.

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

**Where the record stops.** The mechanism is not established. The FDA's 1982 action
was about efficacy evidence, not a demonstration that it does nothing.

**Why it stopped there.** The drug predates modern mechanism-of-action expectations,
and the commercial incentive to investigate an old off-patent compound is nil.

**What would settle it.** Properly powered modern trials, and target identification
by the usual chemical-biology routes.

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

**Result 1: the extinction-coefficient contradiction.** Closing the mass balance
requires ε₃₄₇(adrenolutin) ≈ **3 522 M⁻¹cm⁻¹** (3 351–3 693), against a reported
140 000 at 311 nm. **Ratio 39.8×.**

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
nonexistent at physiological pH". Implied plasma steady state: **9–181 pM**.
Against the 1963 limit of ~112 nM, that is **~2 850× too insensitive**; against the
modern derivative method, **16×**, i.e. 1.2 orders of magnitude short.

The pKa assignment for adrenaline is itself disputed in the literature (8.6–10.0),
which is why three rows appear rather than one. The spread is the honest answer.

![pH scaling](results/fig3_ph_scaling.png)

### The colour ([`code/colour.py`](code/colour.py))

Model Gaussian absorbance bands at the literature band centres, summed over the
running cascade, converted to CIE XYZ under an equal-energy illuminant (so plain
buffer is white by construction) and rendered as sRGB. Band *centres* and the one
visible ε are from the literature; band *widths* are assumed (60–110 nm FWHM),
and that assumption is tested below.

This produced the most interesting result of the three, and it was not the expected
one.

**With the published rate constants, the red never appears.** Peak CIELAB *a** 
a redness measure, reaches only **1.6** in the alkaline assay regime and **4.0**
at pH 7–8 with the patent's 35-minute adrenochrome lifetime. Both render as pale
amber. The reported pink → orange → red → dark-brown sequence is simply not what
those numbers produce.

Holding the pH 7–8 formation rate fixed and asking how long adrenochrome must
survive:

| Target redness | Required t½(adrenochrome) | as a fraction of the formation half-life |
|---|---|---|
| a* ≥ 5 | 50 min | 0.18× |
| a* ≥ 15 | **287 min (4.8 h)** | 1.03× |
| a* ≥ 30 | 78 h | 16.8× |

**So the published colour sequence demands an adrenochrome that survives about as
long as it takes to form, roughly 4.8 hours, around 8× longer than the 1943
patent's 35 minutes.** That is a genuine, quantified tension between two parts of
the literature, and it is new as far as I can tell.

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

- Valk AdeT Jr, Price HL. [The chemical estimation of epinephrine and norepinephrine in human and canine plasma. I. A critique of the ethylenediamine condensation method](https://doi.org/10.1172/JCI103337). *J Clin Invest* 35:837 (1956). Open access; read in full. Documents the alumina/catechol preparation step and the sensitivity of both assays of the period.
- Heacock RA, Mahon ME. [The chemistry of the "aminochromes", Part II: the preparation, paper chromatography, and spectroscopic properties of pure adrenolutin; the infrared spectrum of adrenochrome](https://doi.org/10.1139/v58-226). *Can J Chem* 36:1550 (1958). Open access; read in full. The source of the phenoxide-in-alkali statement and the fluorescence maxima.
- Lund A. *Acta Pharmacol Toxicol* 5, 75 and 121 (1949). The original UV/visible spectra of adrenolutin, to which Heacock and Mahon defer. **Not accessible and not read**; listed because the classical extinction coefficients trace to it and anyone settling Q1 will need it.
- Macarthur H, Westfall TC, Riley DP, Misko TP, Salvemini D. [Inactivation of catecholamines by superoxide gives new insights on the pathogenesis of septic shock](https://doi.org/10.1073/pnas.97.17.9753). *PNAS* 97:9753 (2000).
- Giulivi C, Cadenas E. [Oxidation of adrenaline by ferrylmyoglobin](https://doi.org/10.1016/s0891-5849(98)00027-6). *Free Radic Biol Med* 25:175 (1998).
- Matthews SB, Henderson AH, Campbell AK. [The adrenochrome pathway: the major route for adrenalin catabolism by polymorphonuclear leucocytes](https://doi.org/10.1016/s0022-2828(85)80133-4). *J Mol Cell Cardiol* 17:339 (1985).
- Baez S, Segura-Aguilar J, Widersten M, Johansson AS, Mannervik B. [Glutathione transferases catalyse the detoxication of oxidized metabolites (o-quinones) of catecholamines](https://doi.org/10.1042/bj3240025). *Biochem J* 324:25 (1997).
- Solano F, Hearing VJ, García-Borrón JC. [Neurotoxicity due to o-quinones: neuromelanin formation and possible mechanisms for o-quinone detoxification](https://doi.org/10.1007/BF03033287). *Neurotox Res* 1:153 (2000).
- Segura-Aguilar J, et al. [Aminochrome as a preclinical model for Parkinson's disease](https://doi.org/10.3390/antiox11020296). *Antioxidants* 11:296 (2022).
- Segura-Aguilar J, et al. [Astrocytes protect dopaminergic neurons against aminochrome neurotoxicity](https://doi.org/10.4103/1673-5374.335690). *Neural Regen Res* 17:1861 (2022).
- Bindoli A, Rigobello MP, Galzigna L. [Toxicity of aminochromes](https://doi.org/10.1016/0378-4274(89)90180-x). *Toxicol Lett* 48:3 (1989).
- Harada S, Tachikawa H, Kawanishi Y. [Glutathione S-transferase M1 gene deletion may be associated with susceptibility to certain forms of schizophrenia](https://doi.org/10.1006/bbrc.2001.4347). *BBRC* 281:267 (2001).
- Dhalla KS, Ganguly PK, Rupp H, Beamish RE, Dhalla NS. [Measurement of adrenolutin as an oxidation product of catecholamines in plasma](https://doi.org/10.1007/BF00421086). *Mol Cell Biochem* 87:85 (1989).
- Hu C, et al. [Determination of carbazochrome sodium sulfonate in human plasma by LC-ESI-MS/MS](https://doi.org/10.1016/j.jchromb.2014.01.014). *J Chromatogr B* 951-952:1 (2014).
- Brustugun J, Kristensen S, Tønnesen HH. Photostability of epinephrine: the influence of bisulfite and degradation products. *Pharmazie* 59:457 (2004). [PMID 15248461](https://pubmed.ncbi.nlm.nih.gov/15248461/).
- Mal'tseva/Ivanova et al. [Kinetics of adrenaline autoxidation](https://doi.org/10.3390/antiox12081530). *Antioxidants* 12:1530 (2023).
- Ivanova et al. [Spectral characteristics of adrenaline oxidation products](https://doi.org/10.1007/s10812-022-01446-x). *J Appl Spectrosc* 89:905 (2022).
- Guzov et al. [Calculated electronic spectra of adrenaline and its oxidation products](https://doi.org/10.1007/s10812-019-00766-9). *J Appl Spectrosc* 85:1107 (2019).
- Kazin, Guzov, Moshareva, Pliss. [Magnetic field effect in adrenaline oxidation](https://doi.org/10.3390/magnetochemistry8070070). *Magnetochemistry* 8:70 (2022).
- Misra HP, Fridovich I. [The role of superoxide anion in the autoxidation of epinephrine and a simple assay for superoxide dismutase](https://doi.org/10.1016/S0021-9258(19)45228-9). *J Biol Chem* 247:3170 (1972).
- Wyman C, Sloan PP, Shirley P. [Simple analytic approximations to the CIE XYZ color matching functions](https://jcgt.org/published/0002/02/01/). *JCGT* 2(2):1 (2013)., used for the colour rendering, not for the chemistry.

---

*Research document. Not medical advice. No preparation method, dose, route of
administration or source appears here or in any of the code.*
