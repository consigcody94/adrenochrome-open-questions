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

There are six. The last two are new since this brief was first written.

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
- **The body has a dedicated defence against it, and this one took two tries to
  get right, which is worth saying on camera.** The two famous protective enzymes,
  DT-diaphorase inside the neurons and glutathione transferase M2-2 delivered by
  astrocytes inside exosomes, are **aminochrome** defences. Checked against
  adrenochrome, neither one works: M2-2 is 235 times less active on it, and
  DT-diaphorase has **no measurable activity on it at all**. The real defence is a
  different enzyme, **quinone reductase 2**, which is specific for adrenochrome,
  runs near the physical speed limit for any enzyme, and has been crystallised
  with adrenochrome sitting in its active site. Explain what "near the diffusion
  limit" means: essentially every time the enzyme and the molecule bump into each
  other, the reaction happens. You cannot go faster than that.

  This is a good teaching moment about how the project works. The first version
  of the write-up repeated the famous pair, because everyone does. Checking them
  one at a time showed both were borrowed from a different molecule. The answer
  that replaced them is *stronger*, not weaker: a named enzyme with a solved
  structure, doing the safe two-electron reduction that skips the radical
  entirely.

What stays open is narrower and better posed: the hazard is the **one-electron
reduction** back to a radical, and nobody has quantified that for adrenochrome
itself. Two caveats belong here too, because the honest version is more
interesting: quinone reductase 2 only works with its own fuel, not the cell's
general-purpose NADH, and both genes in this story are ones many people simply do
not have intact, with the GSTM1 deletion alone running at about half the
population. Three labs argued about adrenochrome's effect on heart tissue between
1980 and 2001 and the argument was dropped rather than settled.

### 5. The frog and ox glands from the first video, checked

The lecture session already knows this material from the first video, where the
point was that the historical sources were **frog and ox glands**. It has now been
checked against the primary literature. The conclusion holds. One half of the
supporting detail is exactly right and the other needs correcting, which is worth
saying out loud because it models how this project works.

- **The ox half is right, and it is the stronger half.** Jokichi Takamine
  crystallised adrenaline from the adrenal glands of **beef cattle** in 1900,
  patented it in 1901, and sold it commercially with Parke, Davis as "Adrenalin".
  One preparation took at least a kilogram of glands. Slaughterhouse bovine
  adrenals were the world's supply, and the adrenal medulla is where this compound
  is most concentrated in any animal. Lead with the ox.
- **The frog half has the animal right and the role wrong.** Frog tissue appears
  all over early adrenaline pharmacology, but as the **test**, not the source: the
  frog pupil, the perfused frog arteriole, later the isolated frog heart, used to
  measure how much adrenaline activity a preparation had. And the literature of
  the day found them unreliable even for that. A 1972 study of perfused frog
  hearts found the minimum effective adrenaline concentration varied between
  individual hearts across **six orders of magnitude**. So frogs are something
  adrenaline was measured *on*, not something it was taken *from*.
- **Frog skin is not a store of it either.** Sjöberg 1977 looked at frog
  skin with fluorescence microscopy and found the granular glands packed with
  **serotonin**, not catecholamines, and states that "no catecholamines were
  present in the secretion". Adrenaline's role in frog skin is the opposite of a
  reservoir: it is the trigger that makes the glands squeeze and discharge. Which
  runs the same way as the point above: adrenaline acts *on* frog tissue.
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

**Keep both, and run them in this order.** The frog-and-ox framing is what the
first video said and the audience already has it, so it is the way in, not
something to quietly drop. The order that works is: start where the audience
already is, correct the one detail that needs correcting, then land the argument
that settles it.

1. **Open with the ox, because it is right.** Bovine adrenal glands really were the
   world's supply of adrenaline, Takamine really did crystallise it from beef
   cattle in 1900, and a single preparation really did take a kilogram of glands.
   The audience gets to be right about something first.
2. **Correct the frog in passing, as a detail and not a retraction.** Frogs are in
   this story as the measuring instrument, not the supply, and frog skin glands
   hold serotonin rather than catecholamines. Do not make this a bigger moment
   than it is: one detail moved, the conclusion did not.
3. **Then close it with 1904, and say explicitly that this is the argument that
   ends the question.** Once adrenaline can be made from coal-tar feedstock, the
   entire debate about which animal has more of it is beside the point. Say that
   out loud: the animal framing is how we got here, and the chemistry is why we
   can stop.

That sequencing is the point. Leading with 1904 would be more efficient and much
worse television, because it answers a question the audience has not been allowed
to ask yet. Leading with the ox and arriving at 1904 lets the viewer feel the
argument close.

### 6. And the sharper question underneath the animal framing

The real worry behind "frog and ox" is: if it did not come from a human, would
that cause side effects? That instinct is **correct in general and one of the
hardest-learned lessons in twentieth-century medicine**, and the lecture should
give it its due before answering it.

- **Where it is right.** From 1963 to 1985 about **10,000 children** were treated
  with growth hormone taken from cadaver pituitary glands. It transmitted
  **Creutzfeldt-Jakob disease**, a fatal brain disease, and the programme was
  stopped. Animal insulin caused immune reactions because insulin is a chain of
  amino acids that each species spells slightly differently, so the immune system
  can tell it is foreign. Gland-derived hormones have genuinely hurt people.
- **Why it does not apply here.** Adrenaline is not a protein. It is a single
  small molecule of twenty-six atoms, and there is no sequence to differ. An ox, a
  frog and a human that make adrenaline make **the identical molecule**. This is
  why adrenaline could be replaced by a synthetic in 1904 while insulin had to
  wait for genetic engineering in the 1980s. Explain that contrast; it does the
  whole job in two sentences.
- **And the history inverts the worry.** The real problems with gland-derived
  adrenaline were contaminants, and the mirror-image problem: natural adrenaline
  from a gland is a single mirror image, while the 1904 synthetic was an even mix
  of both, and the other one barely works. Arthur Cushny's study of exactly this
  is cited as the first clear proof that mirror-image molecules differ in their
  effects on the body. So the **animal-derived material was the pure, fully active
  substance and the synthetic was the adulterated one**. The reverse of what the
  worry predicts.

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
