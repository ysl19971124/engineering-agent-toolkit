#!/usr/bin/env python3
"""
Cheminformatics & Molecular File Format Generator
Demonstrates standard computational chemistry & AI drug discovery file specifications:
1. drug_candidates.smi     - Simplified Molecular Input Line Entry System (SMILES)
2. aspirin.mol             - MDL Molfile V2000 standard connection table (Atoms + Bonds)
3. molecules_dataset.sdf   - Structure-Data File (SDF) multi-compound database
4. molecular_properties.json - Lipinski Rule of 5 & Physicochemical Descriptors
"""

import json
import os

def generate_cheminformatics_artifacts():
    output_dir = os.path.dirname(os.path.abspath(__file__))
    
    # 1. SMILES format (Standard 1D chemical string representation)
    smiles_content = """# Compound Database: Common Reference Therapeutics
# SMILES Notation: Canonical
CC(=O)Oc1ccccc1C(=O)O Aspirin (Acetylsalicylic Acid)
Cn1cnc2c1c(=O)n(c(=O)n2C)C Caffeine
CC(C)Cc1ccc(cc1)C(C)C(=O)O Ibuprofen
"""
    smi_path = os.path.join(output_dir, "drug_candidates.smi")
    with open(smi_path, "w", encoding="utf-8") as f:
        f.write(smiles_content)
    print(f"[1/4] Generated SMILES Database: {smi_path}")
    
    # 2. MDL Molfile V2000 for Aspirin (C9H8O4)
    # Header Block (Line 1: Name, Line 2: Generator/Date, Line 3: Comments)
    # Counts Block (13 atoms, 13 bonds, V2000)
    # Atom Block (x, y, z, symbol, ...)
    # Bond Block (atom1, atom2, type, stereo, ...)
    aspirin_mol = """Aspirin
  EngineeringToolkit-20261130
Chemical Structure of Acetylsalicylic Acid (C9H8O4)
 13 13  0  0  0  0  0  0  0  0999 V2000
    2.8660    0.0000    0.0000 C   0  0  0  0  0  0  0  0  0  0  0  0
    2.1515    1.2375    0.0000 C   0  0  0  0  0  0  0  0  0  0  0  0
    0.7225    1.2375    0.0000 C   0  0  0  0  0  0  0  0  0  0  0  0
    0.0080    0.0000    0.0000 C   0  0  0  0  0  0  0  0  0  0  0  0
    0.7225   -1.2375    0.0000 C   0  0  0  0  0  0  0  0  0  0  0  0
    2.1515   -1.2375    0.0000 C   0  0  0  0  0  0  0  0  0  0  0  0
   -0.7065    0.0000    0.0000 O   0  0  0  0  0  0  0  0  0  0  0  0
   -1.4210    1.2375    0.0000 C   0  0  0  0  0  0  0  0  0  0  0  0
   -2.8500    1.2375    0.0000 C   0  0  0  0  0  0  0  0  0  0  0  0
   -0.7065    2.4750    0.0000 O   0  0  0  0  0  0  0  0  0  0  0  0
    2.8660    2.4750    0.0000 C   0  0  0  0  0  0  0  0  0  0  0  0
    4.2950    2.4750    0.0000 O   0  0  0  0  0  0  0  0  0  0  0  0
    2.1515    3.7125    0.0000 O   0  0  0  0  0  0  0  0  0  0  0  0
  1  2  2  0  0  0  0
  2  3  1  0  0  0  0
  3  4  2  0  0  0  0
  4  5  1  0  0  0  0
  5  6  2  0  0  0  0
  6  1  1  0  0  0  0
  4  7  1  0  0  0  0
  7  8  1  0  0  0  0
  8  9  1  0  0  0  0
  8 10  2  0  0  0  0
  2 11  1  0  0  0  0
 11 12  1  0  0  0  0
 11 13  2  0  0  0  0
M  END
"""
    mol_path = os.path.join(output_dir, "aspirin.mol")
    with open(mol_path, "w", encoding="utf-8") as f:
        f.write(aspirin_mol)
    print(f"[2/4] Generated MDL Molfile V2000: {mol_path}")
    
    # 3. Structure-Data File (SDF) multi-compound with properties
    sdf_content = aspirin_mol + """$$$$
Caffeine
  EngineeringToolkit-20261130
Chemical Structure of 1,3,7-Trimethylxanthine (C8H10N4O2)
 14 15  0  0  0  0  0  0  0  0999 V2000
    0.7225    1.2375    0.0000 N   0  0  0  0  0  0  0  0  0  0  0  0
    1.4370    0.0000    0.0000 C   0  0  0  0  0  0  0  0  0  0  0  0
    0.7225   -1.2375    0.0000 N   0  0  0  0  0  0  0  0  0  0  0  0
   -0.7065   -1.2375    0.0000 C   0  0  0  0  0  0  0  0  0  0  0  0
   -1.4210    0.0000    0.0000 C   0  0  0  0  0  0  0  0  0  0  0  0
   -0.7065    1.2375    0.0000 C   0  0  0  0  0  0  0  0  0  0  0  0
    2.8660    0.0000    0.0000 O   0  0  0  0  0  0  0  0  0  0  0  0
   -2.8500    0.0000    0.0000 N   0  0  0  0  0  0  0  0  0  0  0  0
   -3.4866   -1.2375    0.0000 C   0  0  0  0  0  0  0  0  0  0  0  0
   -2.4545   -2.0000    0.0000 N   0  0  0  0  0  0  0  0  0  0  0  0
   -1.4210    2.4750    0.0000 O   0  0  0  0  0  0  0  0  0  0  0  0
    1.4370    2.4750    0.0000 C   0  0  0  0  0  0  0  0  0  0  0  0
    1.4370   -2.4750    0.0000 C   0  0  0  0  0  0  0  0  0  0  0  0
   -3.4866    1.2375    0.0000 C   0  0  0  0  0  0  0  0  0  0  0  0
  1  2  1  0  0  0  0
  2  3  1  0  0  0  0
  3  4  1  0  0  0  0
  4  5  2  0  0  0  0
  5  6  1  0  0  0  0
  6  1  1  0  0  0  0
  2  7  2  0  0  0  0
  5  8  1  0  0  0  0
  8  9  1  0  0  0  0
  9 10  2  0  0  0  0
 10  4  1  0  0  0  0
  6 11  2  0  0  0  0
  1 12  1  0  0  0  0
  3 13  1  0  0  0  0
  8 14  1  0  0  0  0
M  END
> <PUBCHEM_COMPOUND_CID>
2519

> <MOLECULAR_FORMULA>
C8H10N4O2

> <MOLECULAR_WEIGHT>
194.19

$$$$
"""
    sdf_path = os.path.join(output_dir, "molecules_dataset.sdf")
    with open(sdf_path, "w", encoding="utf-8") as f:
        f.write(sdf_content)
    print(f"[3/4] Generated Multi-Molecule SDF Database: {sdf_path}")
    
    # 4. Lipinski Rule of Five & Descriptors JSON
    properties = {
        "dataset_name": "Therapeutic_Lead_Compounds",
        "standard": "Lipinski Rule of Five (Pfizer Oral Bioavailability Rule)",
        "compounds": [
            {
                "compound_name": "Aspirin",
                "smiles": "CC(=O)Oc1ccccc1C(=O)O",
                "iupac_name": "2-acetoxybenzoic acid",
                "formula": "C9H8O4",
                "molecular_weight_g_mol": 180.16,
                "logP_lipophilicity": 1.19,
                "h_bond_donors": 1,
                "h_bond_acceptors": 4,
                "rotatable_bonds": 3,
                "topological_polar_surface_area_tpsa": 63.6,
                "lipinski_rule_of_five_pass": True,
                "violations": 0
            },
            {
                "compound_name": "Caffeine",
                "smiles": "Cn1cnc2c1c(=O)n(c(=O)n2C)C",
                "iupac_name": "1,3,7-trimethylpurine-2,6-dione",
                "formula": "C8H10N4O2",
                "molecular_weight_g_mol": 194.19,
                "logP_lipophilicity": -0.07,
                "h_bond_donors": 0,
                "h_bond_acceptors": 6,
                "rotatable_bonds": 0,
                "topological_polar_surface_area_tpsa": 58.4,
                "lipinski_rule_of_five_pass": True,
                "violations": 0
            }
        ],
        "lipinski_thresholds": {
            "max_molecular_weight": 500.0,
            "max_logP": 5.0,
            "max_h_bond_donors": 5,
            "max_h_bond_acceptors": 10
        }
    }
    props_path = os.path.join(output_dir, "molecular_properties.json")
    with open(props_path, "w", encoding="utf-8") as f:
        json.dump(properties, f, indent=2, ensure_ascii=False)
    print(f"[4/4] Generated Molecular Properties JSON: {props_path}")

if __name__ == "__main__":
    generate_cheminformatics_artifacts()
