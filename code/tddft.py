"""TD-DFT: can adrenolutin's reported extinction coefficient be right?

Q1 in Open-Questions.md is a conflict between two published numbers:

  eps_347(adrenolutin) ~   3,522 M-1cm-1   derived here from mass balance
  eps_311(adrenolutin) = 140,000 M-1cm-1   as reported

They differ by a factor of 40. An oscillator strength settles which order of
magnitude is right, because f and eps_max are related through the band width:

    f = 4.32e-9 * integral(eps d(nu~))         [nu~ in cm-1]
    for a Gaussian band, integral ~ 1.065 * eps_max * FWHM
    so  eps_max ~ f / (4.32e-9 * 1.065 * FWHM)

With a typical organic band FWHM of 4,500 cm-1 that is eps_max ~ 48,000 * f.
So eps = 3,500 needs f ~ 0.07, and eps = 140,000 needs f ~ 2.9. An oscillator
strength near 3 in a single band of a small indole would be extraordinary.

**Adrenaline is included as a positive control.** Its eps_280 ~ 2,700 M-1cm-1
is long established, so if the method reproduces that, the same method applied
to adrenolutin can be believed to within the factor of 40 at issue.

Method: RDKit ETKDG + MMFF geometry, B3LYP/6-31G(d) optimisation, then
TD-DFT at CAM-B3LYP/def2-SVP with a PCM water continuum, 8 states.

Run:  python tddft.py          (writes results/tddft_results.json)
"""

from __future__ import annotations

import json
import os
import time

os.environ.setdefault("OMP_NUM_THREADS", "6")

# The machine is shared; PySCF sizes its DFT grid blocks from max_memory,
# so this is set well below free RAM rather than left at the 4 GB default.
MAX_MEMORY_MB = 1200

import numpy as np
from rdkit import Chem
from rdkit.Chem import AllChem

from pyscf import gto, dft, tdscf
from pyscf.geomopt.geometric_solver import optimize

from common import RESULTS, ROOT

MODELS_DIR = ROOT / "models"
MODELS_DIR.mkdir(exist_ok=True)

# f -> eps_max conversion. FWHM is the one assumed quantity; the range is
# carried through so the conclusion can be checked against the assumption.
FWHM_CM1 = 4500.0
FWHM_RANGE = (3000.0, 6000.0)


def eps_from_f(f, fwhm=FWHM_CM1):
    """Gaussian-band peak molar absorptivity, M^-1 cm^-1."""
    return f / (4.32e-9 * 1.065 * fwhm)


MOLECULES = {
    "adrenaline": {
        "smiles": "CNC[C@H](O)c1ccc(O)c(O)c1",
        "role": "positive control",
        "measured_eps": 2700.0,
        "measured_nm": 280.0,
        "note": "epsilon long established; validates the f -> eps conversion",
    },
    "adrenolutin": {
        "smiles": "Cn1cc(O)c2cc(O)c(O)cc21",
        "role": "the question",
        "measured_eps": None,
        "measured_nm": 347.0,
        "note": "derived 3522 at 347 nm vs reported 140000 at 311 nm",
    },
    "adrenochrome": {
        "smiles": "CN1CC(C2=CC(=O)C(=O)C=C21)O",
        "role": "the red band",
        "measured_eps": 4020.0,
        "measured_nm": 480.0,
        "note": "Misra & Fridovich 1972; a second check on the method",
    },
}


def build_geometry(smiles):
    """SMILES -> 3D, MMFF-relaxed, as a PySCF atom list."""
    mol = Chem.AddHs(Chem.MolFromSmiles(smiles))
    params = AllChem.ETKDGv3()
    params.randomSeed = 20261229
    AllChem.EmbedMolecule(mol, params)
    AllChem.MMFFOptimizeMolecule(mol, maxIters=2000)
    conf = mol.GetConformer()
    atoms = []
    for i, a in enumerate(mol.GetAtoms()):
        p = conf.GetAtomPosition(i)
        atoms.append([a.GetSymbol(), (p.x, p.y, p.z)])
    return atoms, mol.GetNumAtoms()


def run_one(name, spec):
    t0 = time.time()
    atoms, natoms = build_geometry(spec["smiles"])
    print(f"\n{'='*66}\n{name}  ({spec['role']})  {natoms} atoms")
    print(f"  SMILES {spec['smiles']}")

    # ---- geometry optimisation, small basis, gas phase
    mol = gto.M(atom=atoms, basis="6-31g(d)", verbose=0, charge=0, spin=0,
                max_memory=MAX_MEMORY_MB)
    mf = dft.RKS(mol, xc="b3lyp").density_fit()
    mf.grids.level = 2
    mf.max_memory = MAX_MEMORY_MB
    print("  optimising geometry (B3LYP/6-31G(d)) ...", flush=True)
    mol_eq = optimize(mf, maxsteps=60)
    print(f"    done, {time.time()-t0:.0f} s")

    # ---- TD-DFT, bigger basis, water continuum
    mol2 = gto.M(atom=mol_eq.atom, basis="def2-svp", verbose=0,
                 max_memory=MAX_MEMORY_MB)
    mf2 = dft.RKS(mol2, xc="cam-b3lyp").density_fit()
    mf2.grids.level = 3
    mf2.max_memory = MAX_MEMORY_MB
    mf2 = mf2.PCM()
    mf2.with_solvent.eps = 78.3553          # water
    mf2.with_solvent.method = "C-PCM"
    mf2.with_solvent.lebedev_order = 17   # ~75 tesserae/atom
    print("  SCF (CAM-B3LYP/def2-SVP, PCM water) ...", flush=True)
    mf2.kernel()

    print("  TD-DFT, 8 states ...", flush=True)
    td = tdscf.TDDFT(mf2)
    td.nstates = 8
    td.max_memory = MAX_MEMORY_MB
    td.kernel()
    osc = td.oscillator_strength()
    nm = 1e7 / (td.e * 219474.63)           # hartree -> cm-1 -> nm
    print(f"    done, {time.time()-t0:.0f} s")

    states = []
    for k in range(len(nm)):
        states.append({
            "state": k + 1,
            "lambda_nm": round(float(nm[k]), 1),
            "f": round(float(osc[k]), 4),
            "eps_max_est": int(round(eps_from_f(osc[k]))),
        })

    # the strongest state in the visible/near-UV window that matters
    window = [s for s in states if s["lambda_nm"] >= 250.0]
    brightest = max(window, key=lambda s: s["f"]) if window else None

    print("  state   lambda      f      eps_max (est)")
    for s in states:
        mark = "  <-- brightest >250 nm" if s is brightest else ""
        print(f"   {s['state']:>3}   {s['lambda_nm']:7.1f}   {s['f']:7.4f}"
              f"   {s['eps_max_est']:>9,}{mark}")

    xyz = MODELS_DIR / f"{name}_b3lyp.xyz"
    with open(xyz, "w", encoding="utf-8") as fh:
        fh.write(f"{natoms}\n{name} B3LYP/6-31G(d) optimised\n")
        for sym, (ax, ay, az) in mol_eq.atom:
            fh.write(f"{sym:2s} {ax*0.52917721:12.6f} {ay*0.52917721:12.6f}"
                     f" {az*0.52917721:12.6f}\n")

    out = {
        "role": spec["role"],
        "optimised_xyz": f"models/{name}_b3lyp.xyz",
        "smiles": spec["smiles"],
        "n_atoms": natoms,
        "note": spec["note"],
        "measured_eps": spec["measured_eps"],
        "measured_nm": spec["measured_nm"],
        "states": states,
        "brightest_above_250nm": brightest,
        "seconds": round(time.time() - t0, 1),
    }
    if brightest:
        f = brightest["f"]
        out["eps_range_over_fwhm_assumption"] = {
            f"fwhm_{int(FWHM_RANGE[1])}_cm1": int(round(eps_from_f(f, FWHM_RANGE[1]))),
            f"fwhm_{int(FWHM_CM1)}_cm1": int(round(eps_from_f(f, FWHM_CM1))),
            f"fwhm_{int(FWHM_RANGE[0])}_cm1": int(round(eps_from_f(f, FWHM_RANGE[0]))),
        }
        if spec["measured_eps"]:
            out["ratio_computed_over_measured"] = round(
                eps_from_f(f) / spec["measured_eps"], 2)
            print(f"  measured eps = {spec['measured_eps']:,.0f}; "
                  f"computed/measured = {out['ratio_computed_over_measured']}x")
    return out


def main():
    print("TD-DFT on the adrenaline oxidation series")
    print(f"f -> eps uses a Gaussian band, FWHM {FWHM_CM1:.0f} cm-1 "
          f"(range {FWHM_RANGE[0]:.0f}-{FWHM_RANGE[1]:.0f})")
    print(f"an oscillator strength of f gives eps_max ~ {eps_from_f(1.0):,.0f} * f")

    results = {
        "method": "RDKit ETKDG/MMFF -> B3LYP/6-31G(d) opt -> "
                  "TD-DFT CAM-B3LYP/def2-SVP, C-PCM water, 8 states",
        "f_to_eps": {
            "relation": "eps_max = f / (4.32e-9 * 1.065 * FWHM)",
            "fwhm_cm1_assumed": FWHM_CM1,
            "fwhm_cm1_range": list(FWHM_RANGE),
            "eps_per_unit_f": int(round(eps_from_f(1.0))),
        },
        "molecules": {},
    }
    for name, spec in MOLECULES.items():
        try:
            results["molecules"][name] = run_one(name, spec)
        except Exception as exc:                       # keep partial results
            print(f"  FAILED: {type(exc).__name__}: {exc}")
            results["molecules"][name] = {"error": f"{type(exc).__name__}: {exc}"}

    # ---- the adjudication
    al = results["molecules"].get("adrenolutin", {})
    if al.get("brightest_above_250nm"):
        f = al["brightest_above_250nm"]["f"]
        needed = 140000.0 * 4.32e-9 * 1.065 * FWHM_CM1
        results["adjudication"] = {
            "f_computed_adrenolutin": f,
            "f_needed_for_eps_140000": round(needed, 2),
            "factor_short": round(needed / f, 1) if f > 0 else None,
            "derived_eps_3522_needs_f": round(
                3522.0 * 4.32e-9 * 1.065 * FWHM_CM1, 4),
        }
        print(f"\n{'='*66}\nADJUDICATION")
        print(f"  computed f for adrenolutin's brightest band : {f:.3f}")
        print(f"  f needed for eps = 140,000                  : {needed:.2f}")
        print(f"  f needed for eps =   3,522                  : "
              f"{results['adjudication']['derived_eps_3522_needs_f']:.3f}")

    with open(RESULTS / "tddft_results.json", "w", encoding="utf-8") as fh:
        json.dump(results, fh, indent=2)
    print("\nwrote results/tddft_results.json")


if __name__ == "__main__":
    main()
