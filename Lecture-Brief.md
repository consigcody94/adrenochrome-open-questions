# Lecture brief: what the research found

A brief for the session making the explanation lecture. This is **not** a
correction video. Nobody outside this project has seen the repository, so there
is nothing public to correct. It is a research lecture about what came out of
going through the adrenochrome literature properly.

Everything here is sourced in [Open-Questions.md](Open-Questions.md), which has
the papers, DOIs and the code. Read that for detail; this is the shape of the
talk and the standard the explanations have to meet.

---

## The one rule for this lecture: explain, do not list

The failure mode is reciting jargon as though naming a thing explains it. A line
like "aminochrome causes mitochondrial dysfunction, proteasomal dysfunction,
lysosomal dysfunction and alpha-synuclein aggregation" is six pieces of jargon in
a row and teaches nothing. Each one has to be unpacked into what actually happens
to a cell, in words a viewer without biology can follow.

Worked examples of the depth required:

- **"Mitochondrial dysfunction, ATP down about 70%."** Mitochondria are where a
  cell makes ATP, the molecule it spends to do everything: pump ions, move
  cargo, hold its shape. Measured in these experiments, ATP fell to roughly a
  third of normal and the voltage the mitochondrion maintains across its inner
  membrane collapsed. A neuron at a third of its power budget cannot keep up the
  electrical work of being a neuron.
- **"Lysosomal dysfunction."** A lysosome is the cell's recycling bin, and it only
  digests things because a pump keeps its inside acidic. Aminochrome inactivates
  that pump, the vacuolar H+-ATPase. The bin stops working, and rubbish that
  should be broken down, including worn-out mitochondria, piles up instead. That
  is why the two failures are connected rather than separate.
- **"Proteasomal dysfunction."** The proteasome is the other disposal route, for
  individual damaged proteins rather than whole organelles. Block both and the
  cell has no way to take out its own garbage.
- **"Alpha-synuclein pushed into toxic oligomers."** Alpha-synuclein is a normal
  brain protein. Its harmful form is not the single molecule but small clumps,
  and the clumps are what is found in Parkinson's. Aminochrome does not create
  the protein; it stabilises the clumped form, holding it in the shape that does
  damage.
- **"Tubulin adducts."** Tubulin is the building block of the cell's internal
  scaffolding, the tracks it uses to move things around. Aminochrome bonds to it
  chemically, the scaffolding tangles, and vesicles that need to reach a lysosome
  cannot get there. Another reason the recycling failure compounds.
- **"ER stress."** The endoplasmic reticulum is where proteins are folded. When
  it cannot keep up, the cell triggers an alarm response that, held long enough,
  tells it to die.

Note the structure: name it, say what the part normally does, say what goes wrong,
say why it matters. Do that for every technical term in the talk. Where the
mechanisms interact, say so, because the interaction is the actual finding.

Attribute it: this is about twenty years of cell work from Juan Segura-Aguilar's
group at the University of Chile, with Patricia Muñoz and Sandro Huenchuguala.
Real people, a real lab, a long programme.

---

## The findings, in the order they should probably be told

### 1. The "35 minutes" everyone quotes is from 1937, not from a 1943 patent

The figure for how fast adrenochrome falls apart has been circulating attached to
a Belgian patent. It is **verbatim Green and Richter 1937**, the paper that named
the compound. The patent reproduced it. The primary source also supplies what the
patent leaves out: pH 7.3, 37 degrees. This is the firmest thing in the project
and it is a straightforward sourcing correction anyone can check.

Worth saying plainly that the sentence is a visual observation in a paragraph
about the compound's properties, not a kinetic measurement. Someone watched the
red go.

### 2. Two famous papers disagree about that lifetime by a factor of 73, and nobody noticed

Green and Richter 1937: colour gone in 35 minutes at pH 7.3. Heacock and Mattok
1963: a half-life of 56 hours. Fitting Heacock and Mattok's two media to a
hydroxide-catalysed rate law and extrapolating to Green and Richter's exact
conditions predicts about 43 hours against their 35 minutes.

**Be careful here, and say the careful thing.** Three explanations survive and
this project does not settle between them: a second, oxidative route to melanin
that Green and Richter describe in the same paragraph; general base catalysis by
whatever buffer was used, which Heacock and Mattok's sodium-hydroxide-only series
could not have seen; or the visual endpoint simply not being a half-life. An
earlier version of this work assigned 98.6% of the loss to the oxidative route and
reported it as a result. That was wrong and is now carried as an upper bound. The
honest version is the interesting one: **the gap is real, large, and open, and the
experiment that settles it takes an afternoon** on a stopped-flow instrument.

### 3. "They looked for it in blood and found nothing" was never evidence

The negative results are from 1958 to 1963. The best assay of the era, the
trihydroxyindole fluorimetric method, had a detection limit of 0.20 µg/L,
documented in the methods chapter of R. A. Millar's 1959 McGill thesis. The
chemistry predicts a blood level of 9 to 181 picomolar. That assay was between 6
and 121 times too insensitive, about 28 times at the middle estimate.

The vivid detail: in his earlier Edinburgh thesis Millar used a different method
whose stated sensitivity was 1 µg/L, then reported plasma adrenaline in 22 adults
averaging **0.09 µg/L with one extreme of minus 0.14**. A negative concentration,
which is what you get when the blank reads higher than the sample. And he wrote of
his own data that the signal he was calling noradrenaline was probably "one or
more other substances". That is the state of the art against which the compound
was declared absent.

This does **not** mean adrenochrome is in blood. It means the question was never
actually asked with instruments that could answer it.

### 4. The toxicity is real, and it happens about a million times above anything a body could reach

This is the section that most needs the full-explanation treatment above.

The mechanisms are genuine and specific. But every reported effect sits between
3.6 µM and 280 µM, and the modelled plasma level is 9 to 181 pM: a gap of five to
seven orders of magnitude, wider than the gap between a normal dose of most
medicines and a fatal one.

Three things that invert the intuition, and all three are good lecture material:

- **Making adrenochrome is the step that stops the damage.** The harmful species
  is the open-ring quinone one step earlier, which attacks sulfur atoms in
  proteins and wrecks them. Closing the ring takes that reactive group out of
  circulation. Adrenaline's version closes its ring **140 times faster** than
  dopamine's, and that is precisely why adrenaline is less toxic to cells than
  dopamine. Adrenochrome is downstream of the hazard, not the hazard.
- **It physically cannot spread between cells.** It is destroyed or protein-bound
  where it is made, so the field models it as a single-cell problem. The same
  instability that wrecked the 1950s experiments confines it.
- **The body has two dedicated defences:** DT-diaphorase inside the vulnerable
  neurons, and glutathione transferase M2-2 delivered to them by neighbouring
  astrocytes inside exosomes. That is why people reach old age with those neurons
  intact while making this compound inside them daily.

What stays open is narrower and better posed: the hazard is the **one-electron
reduction** back to a radical, and nobody has quantified that for adrenochrome
itself. Three labs argued about its effect on heart tissue between 1980 and 2001
and the argument was dropped rather than settled.

### 5. The frog-gland point from the first video, checked

The lecture session already knows the frog-glands material from the first video.
It has now been checked against the primary literature and the result is mixed,
which is worth saying out loud because it models how this project works.

- **For frogs the claim does not hold as stated.** Sjöberg 1977 looked at frog
  skin with fluorescence microscopy and found the granular glands packed with
  **serotonin**, not catecholamines, and states that "no catecholamines were
  present in the secretion". Adrenaline's role in frog skin is the opposite of a
  reservoir: it is the trigger that makes the glands squeeze and discharge.
- **For toads it does hold.** Regueira 2016 found catecholamines in the granular
  glands of the warts and parotoid region of a bufonid toad. Toads and frogs are
  different families, so the claim is a toad claim.
- **The real comparative fact is seasonal and genuinely surprising.** In the newt
  *Triturus carnifex*, chromaffin granules in March are nearly half adrenaline
  (3.88 noradrenaline to 3.36 adrenaline per square micron); by July they are
  7.42 to 0.32, almost pure noradrenaline. "Amphibians have more adrenaline" is
  not a stable statement about amphibians. It depends what month you ask.
- **And the decisive argument is not biology at all.** Adrenaline has been made by
  total chemical synthesis since **1904**, when Friedrich Stolz at Hoechst made it
  from an ordinary coal-tar aromatic feedstock. It was the first artificial
  production of a hormone. Adrenochrome is one oxidation step from adrenaline.
  **For 120 years there has been no reason for any biological source at all.**
  Arguing about which animal has more concedes a premise the 1904 literature
  already closed.

That last point is the strongest version of the argument and it should probably
replace the frog framing rather than sit beside it.

---

## Tone, and the thing that makes this a research lecture

The spine of the talk is not "we found the answer". It is **what it looks like to
check a literature properly**, and the honest result is a mixture: some claims
firmed up, some corrected, one of our own withdrawn, and several questions left
genuinely open with a specific experiment attached to each.

Say that the project was wrong more than once and caught it before publishing. Not
as self-flagellation, as method: the reason the numbers in this report can be
trusted is that the ones that could not be traced to a primary source were thrown
out. A viewer learns more from that than from a tidy answer.

Do not oversell. Nothing here is a breakthrough in chemistry. What is here is a
careful map of what is actually known, what was never known, and what a modest
amount of lab time would settle.

---

## Lines not to cross

Hard constraints, unchanged:

- **No synthesis route, no preparation method, no dose, no route of
  administration, nothing about obtaining anything.** Papers print some of these;
  cite the finding and leave the procedure out. The "coal tar feedstock" line is
  deliberately as far as the 1904 point goes.
- **No medical advice.** Q10 is about published toxicology, not about anyone's
  health.
- **Nothing suggesting harvesting from people is real.** It isn't, there is no
  evidence anyone has ever done it, and the 1904 synthesis is why the premise was
  never needed.
- **The 1950s psychiatric work is history.** Leave out every test on young
  patients.
- **"Proven" and "debunked" only where the record supports them.** Prefer naming
  who found what. "Green and Richter watched the red go in 35 minutes" beats
  "it's proven that".
- **No em dashes** in anything written for this project.

---

## Source of record

<https://github.com/consigcody94/adrenochrome-open-questions>

- `Open-Questions.md` is the full report: ten ranked questions, sources as real
  links, and a simulation verdict on each.
- `README.md` has the plain-English summary.
- `code/` has the models, each runnable, with the figures in `results/`.
- `data/literature_constants.json` carries every physical number with its paper.

Every DOI in the report was checked. One citation, the Stolz 1904 paper, appears
without a link because no DOI for it could be verified, and that is said in the
text rather than papered over with a plausible-looking URL.
