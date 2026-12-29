"""Q8 and background: molecular properties of the four compounds.

This is the cheap, honest end of computation. Descriptors say something real
about whether a molecule can cross a membrane or be excreted quickly. They
say **nothing** about whether a drug works. Carbazochrome's efficacy is a
clinical question and these numbers do not touch it.

The one genuinely useful thing here is the contrast: adrenochrome and
adrenolutin are isomers with nearly identical descriptors, while carbazochrome
is a different compound with a different profile -- which is why the three
should never be treated as interchangeable.

Run:  python properties.py
"""

from __future__ import annotations

import json

from rdkit import Chem
from rdkit.Chem import AllChem, Crippen, Descriptors, rdMolDescriptors

from common import RESULTS

COMPOUNDS = {
    "adrenaline": ("CNC[C@H](O)c1ccc(O)c(O)c1", "the starting material"),
    "adrenochrome": ("CN1CC(C2=CC(=O)C(=O)C=C21)O", "the red, unstable"),
    "adrenolutin": ("Cn1cc(O)c2cc(O)c(O)cc21", "the gold rearrangement product"),
    "carbazochrome": ("CN1CC(O)C2=CC(=O)C(=NNC(N)=O)C=C12",
                      "the stable medicine"),
    "aminochrome": ("C1CNC2=CC(=O)C(=O)C=C21", "the dopamine analogue"),
    "dopamine": ("NCCc1ccc(O)c(O)c1", "for comparison"),
}


def describe(smiles):
    m = Chem.MolFromSmiles(smiles)
    if m is None:
        raise ValueError(smiles)
    return {
        "formula": rdMolDescriptors.CalcMolFormula(m),
        "mw": round(Descriptors.MolWt(m), 2),
        "clogp": round(Crippen.MolLogP(m), 2),
        "tpsa": round(rdMolDescriptors.CalcTPSA(m), 1),
        "hbd": rdMolDescriptors.CalcNumHBD(m),
        "hba": rdMolDescriptors.CalcNumHBA(m),
        "rotatable_bonds": rdMolDescriptors.CalcNumRotatableBonds(m),
        "aromatic_rings": rdMolDescriptors.CalcNumAromaticRings(m),
        "heavy_atoms": m.GetNumHeavyAtoms(),
        "fraction_csp3": round(rdMolDescriptors.CalcFractionCSP3(m), 3),
    }


def main():
    print("Molecular properties (RDKit)\n")
    hdr = (f"{'compound':15s} {'formula':13s} {'MW':>7s} {'cLogP':>7s} "
           f"{'TPSA':>6s} {'HBD':>4s} {'HBA':>4s} {'rot':>4s}")
    print(hdr)
    print("-" * len(hdr))

    out = {
        "caveat": "Descriptors describe a molecule, not a drug effect. "
                  "Nothing here bears on whether carbazochrome works; that "
                  "is a clinical question.",
        "compounds": {},
    }
    for name, (smiles, role) in COMPOUNDS.items():
        d = describe(smiles)
        d["role"] = role
        d["smiles"] = smiles
        out["compounds"][name] = d
        print(f"{name:15s} {d['formula']:13s} {d['mw']:7.2f} {d['clogp']:7.2f} "
              f"{d['tpsa']:6.1f} {d['hbd']:4d} {d['hba']:4d} "
              f"{d['rotatable_bonds']:4d}")

    # the isomer point, stated as a number
    ac = out["compounds"]["adrenochrome"]
    al = out["compounds"]["adrenolutin"]
    cz = out["compounds"]["carbazochrome"]
    out["isomer_check"] = {
        "adrenochrome_formula": ac["formula"],
        "adrenolutin_formula": al["formula"],
        "same_formula": ac["formula"] == al["formula"],
        "carbazochrome_formula": cz["formula"],
        "mw_difference_ac_vs_carbazochrome": round(cz["mw"] - ac["mw"], 2),
    }
    print(f"\n  adrenochrome and adrenolutin share a formula "
          f"({ac['formula']}): {out['isomer_check']['same_formula']}")
    print(f"  carbazochrome is {out['isomer_check']['mw_difference_ac_vs_carbazochrome']}"
          f" g/mol heavier and a different compound entirely")
    print(f"  cLogP: adrenochrome {ac['clogp']}, adrenolutin {al['clogp']}, "
          f"carbazochrome {cz['clogp']}")

    with open(RESULTS / "properties_results.json", "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=2)
    print("\nwrote results/properties_results.json")


if __name__ == "__main__":
    main()
