"""Build accurate 3D ball-and-stick models of the cascade, for Bob to render.

The geometry is real: RDKit ETKDGv3 embedding followed by MMFF94 optimisation,
which for rigid aromatics of this size reproduces bond lengths to about
0.02 A. Nothing here is drawn by hand or by an image model — every atom
position comes from the force field, and every bond from the molecular graph.

Writes one .pipe scene per molecule into ../models/, which Bob renders to PNG
and exports to GLB.

Run:  python molecules3d.py
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
from rdkit import Chem
from rdkit.Chem import AllChem

ROOT = Path(__file__).resolve().parent.parent
MODELS = ROOT / "models"
MODELS.mkdir(exist_ok=True)

ANG = 0.10          # 1 angstrom -> 0.10 m in the scene

# CPK-ish, warmed slightly to sit with the repository's palette.
ELEMENT = {
    "C": {"r": 0.050, "colour": "#3a3531", "mat": "plastic"},
    "N": {"r": 0.052, "colour": "#2f6690", "mat": "plastic"},
    "O": {"r": 0.052, "colour": "#b2182b", "mat": "plastic"},
    "H": {"r": 0.030, "colour": "#e8e2d8", "mat": "plastic"},
}
BOND_R = 0.016
BOND_COLOUR = "#8a8178"

MOLECULES = {
    "adrenaline": {
        "smiles": "CNC[C@H](O)c1ccc(O)c(O)c1",
        "title": "Adrenaline",
        "note": "the colourless starting material",
    },
    "adrenochrome": {
        "smiles": "CN1CC(C2=CC(=O)C(=O)C=C21)O",
        "title": "Adrenochrome",
        "note": "the red one, lambda_max 480 nm",
    },
    "adrenolutin": {
        "smiles": "Cn1cc(O)c2cc(O)c(O)cc21",
        "title": "Adrenolutin",
        "note": "the gold rearrangement product",
    },
    "carbazochrome": {
        "smiles": "CN1CC(O)C2=CC(=O)C(=NNC(N)=O)C=C12",
        "title": "Carbazochrome",
        "note": "the stable medicine -- a different compound",
    },
}


def geometry(smiles):
    """SMILES -> MMFF94-optimised 3D, centred on its centroid."""
    mol = Chem.AddHs(Chem.MolFromSmiles(smiles))
    p = AllChem.ETKDGv3()
    p.randomSeed = 20261229
    if AllChem.EmbedMolecule(mol, p) != 0:
        raise RuntimeError(f"embedding failed for {smiles}")
    AllChem.MMFFOptimizeMolecule(mol, maxIters=5000)
    conf = mol.GetConformer()
    pos = [(conf.GetAtomPosition(i).x, conf.GetAtomPosition(i).y,
            conf.GetAtomPosition(i).z) for i in range(mol.GetNumAtoms())]
    syms = [a.GetSymbol() for a in mol.GetAtoms()]

    # Orient the molecule so its ring system faces the camera. Principal-axis
    # analysis on the heavy atoms: the two largest-variance directions become
    # x and y, the smallest (the ring normal, for anything near-planar)
    # becomes z. Without this a flat bicyclic is shot edge-on and reads as a
    # stick rather than a recognisable structure.
    P = np.asarray(pos, dtype=float)
    heavy = np.asarray([s != "H" for s in syms])
    P = P - P[heavy].mean(axis=0)
    _, _, vt = np.linalg.svd(P[heavy] - P[heavy].mean(axis=0),
                             full_matrices=False)
    R = vt                      # rows: principal axes, largest variance first
    if np.linalg.det(R) < 0:    # keep it a rotation, not a reflection
        R[2] *= -1.0
    P = P @ R.T
    pos = [tuple(v * ANG) for v in P]
    bonds = [(b.GetBeginAtomIdx(), b.GetEndAtomIdx()) for b in mol.GetBonds()]
    return syms, pos, bonds, mol


def fmt(p):
    return f"({p[0]:.4f},{p[1]:.4f},{p[2]:.4f})"


def write_pipe(name, spec):
    syms, pos, bonds, mol = geometry(spec["smiles"])
    lines = [
        f"# {spec['title']} -- {spec['note']}",
        f"# SMILES {spec['smiles']}",
        "# geometry: RDKit ETKDGv3 + MMFF94. 1 angstrom = 0.10 scene units.",
        "",
    ]

    # one part per element, so each can carry its own material
    for el, style in ELEMENT.items():
        pts = [fmt(p) for s, p in zip(syms, pos) if s == el]
        if not pts:
            continue
        lines.append(
            f"atoms_{el} = sphere({style['r']}, segs=48, at=[{','.join(pts)}])"
            f' | mat("{style["mat"]}", color="{style["colour"]}",'
            f" roughness=0.34)"
        )

    # bonds: one tube each, accumulated into a single part
    seg = [f"tube([{fmt(pos[i])},{fmt(pos[j])}], r={BOND_R}, segs=20)"
           for i, j in bonds]
    lines.append("")
    lines.append(f"bonds = {seg[0]}")
    for s in seg[1:]:
        lines.append(f"  | add({s})")
    lines.append(f'  | mat("plastic", color="{BOND_COLOUR}", roughness=0.42)')

    # a soft studio, shot three-quarter on
    lines += [
        "",
        '# key, fill and rim; the ring plane is xy, so the camera sits on +z',
        'light("area", at=(-0.75,-0.95,1.5), look=(0,0,0), power=85, size=1.3)',
        'light("area", at=(1.15,-0.35,0.75), look=(0,0,0), power=34, size=1.0)',
        'light("area", at=(0.0,1.25,0.55), look=(0,0,0), power=26, size=1.2)',
        "camera((0.32,-0.60,1.80), (0,0,0), fov=33)",
        "render(size=(1200,1200), spp=220, transparent=true, ground=false,",
        "       tonemap=aces, bounces=8)",
    ]

    path = MODELS / f"{name}.pipe"
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    counts = {}
    for s in syms:
        counts[s] = counts.get(s, 0) + 1
    formula = "".join(f"{e}{counts[e]}" for e in ("C", "H", "N", "O")
                      if e in counts)
    print(f"  {spec['title']:14s} {formula:12s} "
          f"{len(syms):2d} atoms, {len(bonds):2d} bonds -> models/{name}.pipe")
    return {"title": spec["title"], "smiles": spec["smiles"],
            "formula": formula, "n_atoms": len(syms), "n_bonds": len(bonds),
            "note": spec["note"]}


def main():
    print("building 3D models (RDKit ETKDGv3 + MMFF94)")
    manifest = {name: write_pipe(name, spec)
                for name, spec in MOLECULES.items()}
    (MODELS / "manifest.json").write_text(
        json.dumps(manifest, indent=2), encoding="utf-8")
    print(f"\n  wrote {len(manifest)} scenes and models/manifest.json")


if __name__ == "__main__":
    main()
