# 3D models

Ball-and-stick models of the four compounds this repository keeps apart.

| file | what it is |
|---|---|
| `*.pipe` | the scene source, readable text: atom positions, bonds, materials, lights, camera |
| `*.glb` | glTF binary — opens in three.js, Blender, Windows 3D Viewer, most web viewers |
| `*.stl` | geometry only; **GitHub previews this in the browser — click one to rotate it** |
| `*.png` | path-traced render, transparent background |
| `*_b3lyp.xyz` | the DFT-optimised geometry, if `code/tddft.py` has been run |
| `manifest.json` | SMILES, molecular formula, atom and bond counts |

## How the geometry was made

`code/molecules3d.py` takes each SMILES, embeds it in 3D with RDKit's ETKDGv3,
and relaxes it with MMFF94. For rigid aromatics of this size that reproduces
bond lengths to roughly 0.02 Å. The molecule is then rotated onto its own
principal axes, so the ring system faces the camera instead of being shot
edge-on.

Nothing here is drawn by hand or by an image model. Every atom position comes
from the force field and every bond from the molecular graph.

`code/tddft.py` additionally writes B3LYP/6-31G(d)-optimised geometries as
`.xyz`. Those are the better coordinates; the MMFF ones are what the renders
use, and at this scale the two are visually indistinguishable.

## The four compounds

| | formula | |
|---|---|---|
| **Adrenaline** | C₉H₁₃NO₃ | the colourless starting material |
| **Adrenochrome** | C₉H₉NO₃ | the red one, λ_max ≈ 480 nm, unstable |
| **Adrenolutin** | C₉H₉NO₃ | the gold rearrangement product |
| **Carbazochrome** | C₁₀H₁₂N₄O₃ | the stable haemostatic medicine |

Adrenochrome and adrenolutin are **isomers** — same formula, different
connectivity. Carbazochrome is the semicarbazone and a genuinely different
compound. Writing on this subject confuses all three routinely; the 1954
Boston attempt to reproduce the Saskatchewan results used the semicarbazone.

## Colours

Standard CPK, warmed slightly to match the repository's palette: carbon dark
grey, oxygen red, nitrogen blue, hydrogen off-white. These are *atom* colours
and have nothing to do with the colour of the compound in solution — for that,
see the rendered swatches in `results/fig0_cascade.png`, which are computed
from the published extinction coefficients.

## Rebuilding them

```bash
pip install rdkit
cd ../code && python molecules3d.py
cd ../models
for m in adrenaline adrenochrome adrenolutin carbazochrome; do
  bob eval -q --render $m.png --out $m.glb --scene $m.pipe
  bob eval -q --out $m.stl --scene $m.pipe
done
```
