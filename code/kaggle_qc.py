"""Quantum chemistry for the adrenochrome open-questions project.

Run on Kaggle because the local machine has ~1.6 GB of free RAM and every
attempt died in the PCM cavity or the DFT grid. Kaggle gives ~30 GB.

Two jobs, in priority order, each writing its results as it goes so a
timeout still leaves answers behind:

  1. TD-DFT oscillator strengths (Q1). Is adrenolutin's reported
     eps_311 = 140,000 M-1cm-1 physically possible? For a Gaussian band of
     FWHM 4500 cm-1, eps_max ~ 48,301 * f, so eps = 140,000 demands f ~ 2.9
     in a single band of a small indole. Adrenaline (eps_280 ~ 2,700, long
     established) and adrenochrome (eps_480 = 4,020, Misra & Fridovich 1972)
     are positive controls: if the method reproduces those, the adrenolutin
     number can be believed to within the factor of 40 at issue.

  2. Two-electron reduction potentials by isodesmic comparison (Q7),
     referenced to 1,4-benzoquinone at +0.28 V vs SHE at pH 7, so that the
     proton solvation terms cancel.

Mirrors science/code/tddft.py and science/code/redox.py, with the memory
caps lifted and the PCM cavity back at PySCF's default density.
"""

import json
import os
import subprocess
import sys
import time

os.environ.setdefault("OMP_NUM_THREADS", "4")

OUT = "/kaggle/working"
RESULTS = {}


def save():
    """Write after every molecule, so a timeout keeps what finished."""
    with open(f"{OUT}/qc_results.json", "w") as fh:
        json.dump(RESULTS, fh, indent=2)


def pip(*pkgs):
    subprocess.check_call([sys.executable, "-m", "pip", "install", "-q", *pkgs])


print("installing pyscf, rdkit, geometric ...", flush=True)
t_install = time.time()
pip("pyscf==2.15.1", "rdkit", "geometric")
print(f"  done, {time.time()-t_install:.0f} s", flush=True)

import numpy as np
from rdkit import Chem
from rdkit.Chem import AllChem
from pyscf import gto, dft, tdscf
from pyscf.geomopt.geometric_solver import optimize

MAX_MEMORY_MB = 12000
FWHM_CM1 = 4500.0
HARTREE_EV = 27.211386245988
F_CONST = 23.060548  # kcal/mol per eV, not used; kept for clarity of units


def eps_from_f(f, fwhm=FWHM_CM1):
    return f / (4.32e-9 * 1.065 * fwhm)


def build_geometry(smiles, seed=20261229):
    mol = Chem.AddHs(Chem.MolFromSmiles(smiles))
    params = AllChem.ETKDGv3()
    params.randomSeed = seed
    AllChem.EmbedMolecule(mol, params)
    AllChem.MMFFOptimizeMolecule(mol, maxIters=2000)
    conf = mol.GetConformer()
    atoms = []
    for i, a in enumerate(mol.GetAtoms()):
        p = conf.GetAtomPosition(i)
        atoms.append([a.GetSymbol(), (p.x, p.y, p.z)])
    formula = Chem.rdMolDescriptors.CalcMolFormula(mol)
    return atoms, mol.GetNumAtoms(), formula


def optimise(atoms, label, basis="6-31g(d)", xc="b3lyp"):
    mol = gto.M(atom=atoms, basis=basis, verbose=0, charge=0, spin=0,
                max_memory=MAX_MEMORY_MB)
    mf = dft.RKS(mol, xc=xc).density_fit()
    mf.grids.level = 2
    mf.max_memory = MAX_MEMORY_MB
    print(f"  optimising geometry ({xc.upper()}/{basis}) ...", flush=True)
    t = time.time()
    mol_eq = optimize(mf, maxsteps=100)
    print(f"    done, {time.time()-t:.0f} s", flush=True)
    return mol_eq


# ----------------------------------------------------------------- Q1

TDDFT_MOLECULES = {
    "adrenaline": {
        "smiles": "CNC[C@H](O)c1ccc(O)c(O)c1",
        "role": "positive control",
        "measured_eps": 2700.0, "measured_nm": 280.0,
    },
    "adrenolutin": {
        "smiles": "Cn1cc(O)c2cc(O)c(O)cc21",
        "role": "the question",
        "measured_eps": None, "measured_nm": 347.0,
    },
    "adrenochrome": {
        "smiles": "CN1CC(C2=CC(=O)C(=O)C=C21)O",
        "role": "second control",
        "measured_eps": 4020.0, "measured_nm": 480.0,
    },
}


def run_tddft(name, spec):
    t0 = time.time()
    atoms, natoms, formula = build_geometry(spec["smiles"])
    print(f"\n{'='*66}\n{name}  ({spec['role']})  {formula}  {natoms} atoms",
          flush=True)

    mol_eq = optimise(atoms, name)

    mol2 = gto.M(atom=mol_eq.atom, basis="def2-svp", verbose=0,
                 max_memory=MAX_MEMORY_MB)
    mf2 = dft.RKS(mol2, xc="cam-b3lyp").density_fit()
    mf2.grids.level = 3
    mf2.max_memory = MAX_MEMORY_MB
    mf2 = mf2.PCM()
    mf2.with_solvent.eps = 78.3553
    mf2.with_solvent.method = "C-PCM"
    print("  SCF (CAM-B3LYP/def2-SVP, C-PCM water) ...", flush=True)
    mf2.kernel()

    print("  TD-DFT, 8 states ...", flush=True)
    td = tdscf.TDDFT(mf2)
    td.nstates = 8
    td.max_memory = MAX_MEMORY_MB
    td.kernel()
    osc = td.oscillator_strength()
    nm = 1e7 / (td.e * 219474.63)

    states = [{"state": k + 1,
               "lambda_nm": round(float(nm[k]), 1),
               "f": round(float(osc[k]), 4),
               "eps_max_est": int(round(eps_from_f(osc[k])))}
              for k in range(len(nm))]

    window = [s for s in states if s["lambda_nm"] >= 250.0]
    brightest = max(window, key=lambda s: s["f"]) if window else None

    print("  state   lambda      f      eps_max (est)", flush=True)
    for s in states:
        mark = "  <-- brightest >250 nm" if s is brightest else ""
        print(f"   {s['state']:>3}   {s['lambda_nm']:7.1f}   {s['f']:7.4f}"
              f"   {s['eps_max_est']:>9,}{mark}", flush=True)

    with open(f"{OUT}/{name}_b3lyp.xyz", "w") as fh:
        fh.write(f"{natoms}\n{name} B3LYP/6-31G(d) optimised\n")
        for sym, (ax, ay, az) in mol_eq.atom:
            fh.write(f"{sym:2s} {ax*0.52917721:12.6f} {ay*0.52917721:12.6f}"
                     f" {az*0.52917721:12.6f}\n")

    return {"role": spec["role"], "formula": formula, "n_atoms": natoms,
            "smiles": spec["smiles"], "measured_eps": spec["measured_eps"],
            "measured_nm": spec["measured_nm"], "states": states,
            "brightest_above_250nm": brightest,
            "seconds": round(time.time() - t0)}


# ----------------------------------------------------------------- Q7

REFERENCE = {"name": "1,4-benzoquinone", "E_V": 0.28,
             "ox": "O=C1C=CC(=O)C=C1", "red": "Oc1ccc(O)cc1"}

COUPLES = {
    "adrenochrome": {"ox": "CN1CC(C2=CC(=O)C(=O)C=C21)O",
                     "red": "CN1CC(O)c2cc(O)c(O)cc21"},
    "aminochrome": {"ox": "C1CNC2=CC(=O)C(=O)C=C21",
                    "red": "Oc1cc2c(cc1O)NCC2"},
    "dehydroascorbate": {"ox": "OCC(O)C1OC(=O)C(=O)C1=O",
                         "red": "OCC(O)C1OC(=O)C(O)=C1O"},
}


def electronic_energy(smiles, label):
    """M06-2X/def2-TZVP // B3LYP/6-31G(d), C-PCM water.

    No thermal or zero-point correction is applied. In an isodesmic
    comparison where both sides gain the same 2 H, those corrections
    largely cancel; the residual is well inside the +/-0.1 to 0.15 V that
    DFT reduction potentials carry anyway. Stated so the number is not
    mistaken for a free energy.
    """
    atoms, natoms, formula = build_geometry(smiles)
    print(f"\n  {label}  {formula}  {natoms} atoms", flush=True)
    mol_eq = optimise(atoms, label)
    mol2 = gto.M(atom=mol_eq.atom, basis="def2-tzvp", verbose=0,
                 max_memory=MAX_MEMORY_MB)
    mf2 = dft.RKS(mol2, xc="m06-2x").density_fit()
    mf2.grids.level = 3
    mf2.max_memory = MAX_MEMORY_MB
    mf2 = mf2.PCM()
    mf2.with_solvent.eps = 78.3553
    mf2.with_solvent.method = "C-PCM"
    print("    single point (M06-2X/def2-TZVP, C-PCM water) ...", flush=True)
    e = mf2.kernel()
    print(f"    E = {e:.6f} Ha", flush=True)
    return float(e), formula


# ----------------------------------------------------------------- go

print("\n" + "#" * 66)
print("# Q1: TD-DFT oscillator strengths")
print("#" * 66, flush=True)

RESULTS["tddft"] = {"method": ("B3LYP/6-31G(d) geometry, then TD-DFT "
                               "CAM-B3LYP/def2-SVP with C-PCM water, 8 states"),
                    "fwhm_cm1": FWHM_CM1,
                    "eps_per_f": round(1.0 / (4.32e-9 * 1.065 * FWHM_CM1)),
                    "molecules": {}}
save()

for name, spec in TDDFT_MOLECULES.items():
    try:
        RESULTS["tddft"]["molecules"][name] = run_tddft(name, spec)
    except Exception as exc:
        print(f"  FAILED: {type(exc).__name__}: {exc}", flush=True)
        RESULTS["tddft"]["molecules"][name] = {"error":
                                               f"{type(exc).__name__}: {exc}"}
    save()

print("\n" + "#" * 66)
print("# Q7: reduction potentials, isodesmic vs 1,4-benzoquinone")
print("#" * 66, flush=True)

RESULTS["redox"] = {"method": ("M06-2X/def2-TZVP // B3LYP/6-31G(d), C-PCM "
                               "water; electronic energies only, isodesmic "
                               "against 1,4-benzoquinone at +0.28 V vs SHE, "
                               "pH 7"),
                    "reference": REFERENCE,
                    "comparator_note": ("GSSG/2GSH is about -0.24 V; that is a "
                                        "textbook value, not computed here"),
                    "couples": {}}
save()

try:
    e_ref_ox, f_ref_ox = electronic_energy(REFERENCE["ox"], "benzoquinone (ox)")
    e_ref_red, f_ref_red = electronic_energy(REFERENCE["red"], "hydroquinone (red)")
    dg_ref = e_ref_red - e_ref_ox
    RESULTS["redox"]["reference_delta_Ha"] = round(dg_ref, 6)
    save()
except Exception as exc:
    print(f"  REFERENCE FAILED: {type(exc).__name__}: {exc}", flush=True)
    RESULTS["redox"]["error"] = (f"reference failed ({type(exc).__name__}); "
                                 "no potentials can be reported")
    dg_ref = None
    save()

if dg_ref is not None:
    for name, pair in COUPLES.items():
        try:
            e_ox, f_ox = electronic_energy(pair["ox"], f"{name} (ox)")
            e_red, f_red = electronic_energy(pair["red"], f"{name} (red)")
            dg = e_red - e_ox
            # E(target) = E(ref) + [dG(ref) - dG(target)] / (nF); n = 2
            dE = (dg_ref - dg) * HARTREE_EV / 2.0
            E = REFERENCE["E_V"] + dE
            print(f"    {name}: E = {E:+.3f} V vs SHE at pH 7", flush=True)
            RESULTS["redox"]["couples"][name] = {
                "formula_ox": f_ox, "formula_red": f_red,
                "delta_Ha": round(dg, 6),
                "E_V_vs_SHE_pH7": round(E, 3)}
        except Exception as exc:
            print(f"    FAILED: {type(exc).__name__}: {exc}", flush=True)
            RESULTS["redox"]["couples"][name] = {
                "error": f"{type(exc).__name__}: {exc}"}
        save()

print("\n" + "=" * 66)
print("done. results in qc_results.json")
print(json.dumps(RESULTS, indent=2)[:4000], flush=True)
save()
