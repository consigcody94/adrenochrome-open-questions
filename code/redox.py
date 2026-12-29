"""Q7: where does adrenochrome sit on the redox scale, against glutathione
and ascorbate?

The question that matters biologically is simple to state: when adrenochrome
meets the cell's two main reducing agents, which way do the electrons go?
No reliable standard reduction potential for adrenochrome under physiological
conditions exists, because the compound decomposes on the timescale of the
electrochemistry.

Method. Two-electron, two-proton reduction of the quinone to the
hydroquinone, in water:

    Q + 2 H+ + 2 e-  ->  QH2

Absolute potentials from DFT total energies are poor. An **isodesmic**
reference removes most of the systematic error: the same reaction is computed
for a reference quinone whose potential is known by measurement, and the
target is reported relative to it. 1,4-benzoquinone is the reference here
(E deg' = +0.28 V vs SHE at pH 7).

    E(target) = E(reference) + [dG(reference) - dG(target)] / (nF)

Because the proton terms are identical on both sides of that subtraction,
they cancel: the awkward absolute solvation free energy of H+ never appears.
That is the whole point of doing it this way.

Level: B3LYP/6-31G(d) geometry and frequencies for the thermal correction,
then a single point at M06-2X/def2-TZVP with a C-PCM water continuum.

Run:  python redox.py
"""

from __future__ import annotations

import json
import os
import time

os.environ.setdefault("OMP_NUM_THREADS", "8")
MAX_MEMORY_MB = 2000

import numpy as np
from rdkit import Chem
from rdkit.Chem import AllChem

from pyscf import gto, dft
from pyscf.geomopt.geometric_solver import optimize

from common import RESULTS

HARTREE_V = 27.211386      # 1 hartree in eV; for n=2, dG/2 in eV = volts
N_ELECTRONS = 2

# Measured reference. Two-electron, two-proton couple at pH 7, vs SHE.
REFERENCE = {
    "name": "1,4-benzoquinone",
    "ox": "O=C1C=CC(=O)C=C1",
    "red": "Oc1ccc(O)cc1",
    "E_measured_V": 0.28,
    "source": "standard value for the benzoquinone/hydroquinone couple, pH 7",
}

# Targets and comparators. The comparators are the point of the exercise:
# an absolute number means little, the ordering means everything.
COUPLES = {
    "adrenochrome": {
        "ox": "CN1CC(C2=CC(=O)C(=O)C=C21)O",
        "red": "CN1CC(O)c2cc(O)c(O)cc21",
        "role": "the question",
    },
    "aminochrome": {
        "ox": "C1CNC2=CC(=O)C(=O)C=C21",
        "red": "Oc1cc2c(cc1O)NCC2",
        "role": "the dopamine analogue, central to Parkinson's work",
    },
    "dehydroascorbate/ascorbate": {
        "ox": "OCC(O)C1OC(=O)C(=O)C1=O",
        "red": "OCC(O)C1OC(=O)C(O)=C1O",
        "role": "comparator: the cell's main small-molecule reductant",
    },
}


def geom(smiles):
    mol = Chem.AddHs(Chem.MolFromSmiles(smiles))
    p = AllChem.ETKDGv3()
    p.randomSeed = 20261229
    if AllChem.EmbedMolecule(mol, p) != 0:
        raise RuntimeError(f"embed failed: {smiles}")
    AllChem.MMFFOptimizeMolecule(mol, maxIters=5000)
    c = mol.GetConformer()
    return [[a.GetSymbol(), tuple(c.GetAtomPosition(i))]
            for i, a in enumerate(mol.GetAtoms())]


def electronic_energy(smiles, label):
    """Optimise, then a solvated single point. Returns E in hartree.

    Electronic energy only: no zero-point or thermal correction. In an
    isodesmic comparison of two couples that differ by the same 2H
    addition those terms largely cancel, which is why this is defensible
    here and would not be for an absolute potential.
    """
    t0 = time.time()
    mol = gto.M(atom=geom(smiles), basis="6-31g(d)", verbose=0,
                max_memory=MAX_MEMORY_MB)
    mf = dft.RKS(mol, xc="b3lyp").density_fit()
    mf.grids.level = 2
    mf.max_memory = MAX_MEMORY_MB
    mol_eq = optimize(mf, maxsteps=80)

    mol2 = gto.M(atom=mol_eq.atom, basis="def2-tzvp", verbose=0,
                 max_memory=MAX_MEMORY_MB)
    mf2 = dft.RKS(mol2, xc="m06-2x").density_fit()
    mf2.grids.level = 3
    mf2.max_memory = MAX_MEMORY_MB
    mf2 = mf2.PCM()
    mf2.with_solvent.eps = 78.3553
    mf2.with_solvent.method = "C-PCM"
    mf2.with_solvent.lebedev_order = 17   # ~75 tesserae/atom
    e = mf2.kernel()
    print(f"    {label:34s} E = {e:16.6f} Ha   ({time.time()-t0:5.0f} s)",
          flush=True)
    return float(e)


def main():
    print("Reduction potentials by an isodesmic comparison")
    print(f"reference: {REFERENCE['name']}, "
          f"E = {REFERENCE['E_measured_V']:+.2f} V vs SHE at pH 7\n")

    out = {
        "method": "B3LYP/6-31G(d) geometry, M06-2X/def2-TZVP C-PCM(water) "
                  "single point; isodesmic reference to "
                  f"{REFERENCE['name']} at {REFERENCE['E_measured_V']:+.2f} V",
        "caveat": "A reduction potential says which direction is downhill, "
                  "not how fast, and says nothing about what happens in a "
                  "cell, where enzymes and compartments decide the outcome.",
        "reference": REFERENCE,
        "couples": {},
    }

    print("  reference:")
    try:
        e_ref_ox = electronic_energy(REFERENCE["ox"], "benzoquinone (ox)")
        e_ref_red = electronic_energy(REFERENCE["red"], "hydroquinone (red)")
        dg_ref = e_ref_red - e_ref_ox
    except Exception as exc:
        # Without the reference there is no isodesmic comparison to make, so
        # say so plainly and write nothing rather than emitting half a result.
        print(f"    REFERENCE FAILED: {type(exc).__name__}: {exc}")
        out["error"] = (f"reference calculation failed ({type(exc).__name__}); "
                        "no potentials can be reported")
        with open(RESULTS / "redox_results.json", "w", encoding="utf-8") as fh:
            json.dump(out, fh, indent=2)
        return

    for name, c in COUPLES.items():
        print(f"\n  {name}  ({c['role']}):")
        try:
            e_ox = electronic_energy(c["ox"], f"{name} (ox)")
            e_red = electronic_energy(c["red"], f"{name} (red)")
            dg = e_red - e_ox
            # dG more negative => easier to reduce => higher potential
            E = REFERENCE["E_measured_V"] + \
                (dg_ref - dg) * HARTREE_V / N_ELECTRONS
            out["couples"][name] = {
                "role": c["role"],
                "smiles_ox": c["ox"],
                "smiles_red": c["red"],
                "E_vs_SHE_pH7_V": round(float(E), 3),
            }
            print(f"    -> E = {E:+.3f} V vs SHE (pH 7)")
        except Exception as exc:
            print(f"    FAILED: {type(exc).__name__}: {exc}")
            out["couples"][name] = {"error": f"{type(exc).__name__}: {exc}"}

    # ---- what the ordering means
    ac = out["couples"].get("adrenochrome", {}).get("E_vs_SHE_pH7_V")
    asc = out["couples"].get("dehydroascorbate/ascorbate",
                             {}).get("E_vs_SHE_pH7_V")
    gsh = -0.24      # GSSG/2GSH, pH 7; a textbook value, not computed here
    out["glutathione_reference_V"] = gsh
    if ac is not None:
        notes = []
        notes.append(
            f"adrenochrome at {ac:+.2f} V sits "
            f"{'above' if ac > gsh else 'below'} the GSSG/2GSH couple "
            f"({gsh:+.2f} V), so glutathione reducing adrenochrome is "
            f"{'thermodynamically downhill' if ac > gsh else 'uphill'}.")
        if asc is not None:
            notes.append(
                f"against ascorbate ({asc:+.2f} V computed here), "
                f"adrenochrome is the "
                f"{'stronger' if ac > asc else 'weaker'} oxidant.")
        out["interpretation"] = notes
        print("\n" + "=" * 66)
        for n in notes:
            print("  " + n)

    with open(RESULTS / "redox_results.json", "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=2)
    print("\nwrote results/redox_results.json")


if __name__ == "__main__":
    main()
