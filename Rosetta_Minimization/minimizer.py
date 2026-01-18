import io
import argparse
import pandas as pd

from openeye_tools import *
from genpot_tools import *
from pyrosetta_tools import *


def args(): 

    parser = argparse.ArgumentParser()

    parser.add_argument("-ligand-mol2", required=True,
                        help="MOL2 file of ligand")
    parser.add_argument("-protein-pdb", required=True,
                        help="PDB file of protein")
    parser.add_argument("-flexible-radii", required=True, type=float,
                        help="Radii in angstroms for defining flexible residues during minimization")
    parser.add_argument("-minimized-output", required=True,
                        help="PDB file of minimized protein-ligand complex")

    args = parser.parse_args()

    return args


if __name__ == '__main__':

    args = args()

    ligand_fname = args.ligand_mol2
    protein_fname = args.protein_pdb
    minimizeable_radii = args.flexible_radii
    output_fname = args.minimized_output

    # read protein pdb
    protein_pdb = open(protein_fname, "r").read()

    # add am1bcc charges

    charged_ligand = charge_mol2(ligand_fname)
    charged_ligand = io.StringIO(charged_ligand)

    # generate pdb and params
    
    options = OptionClass(["", "-s", ligand_fname, "--comment_bonds=true"])
    molecule = MoleculeClass(charged_ligand, options)
    
    ligand_pdb = molecule.report_pdbfile().getvalue()
    ligand_params = molecule.report_paramsfile().getvalue()

    # initialize pyrosetta
    pyrosetta.init(f"-beta -extra_res_fa GTP.params -ex1 -ex2 -ex2aro -in:auto_setup_metals -flip_HNQ true")
    
    # prepare protein-ligand complex 
    prot_lig_pose = create_protein_ligand_pose(protein_pdb, ligand_pdb, ligand_params)
    ligand_resi_number = get_residue_number(prot_lig_pose, name="LG1")

    # define flexible residues
    flexible_residues = get_around_residues(prot_lig_pose, radii=minimizeable_radii)
    print(flexible_residues)

    # minimize protein-ligand complex 
    minimized_prot_lig_pose = minimize_pose(prot_lig_pose, constraints=False, flexible_residues=flexible_residues)

    # prepare stats calculations
    minimized_unbound_prot_lig_pose = move_ligand_from_protein(minimized_prot_lig_pose, residue_id=ligand_resi_number)
    interaction_energy = get_interaction_score(minimized_prot_lig_pose, minimized_unbound_prot_lig_pose)

    # define protein-ligand contacts
    hbonds = pd.DataFrame(get_hbonds(minimized_prot_lig_pose))
    hbonds = hbonds[(hbonds["ACC_RES"] == "LG1") | (hbonds["DON_RES"] == "LG1")]
    hbonds = hbonds.to_string(index=False)

    # dump information
    minimized_prot_lig_pdb = get_pdb_from_pose(minimized_prot_lig_pose)

    with open(output_fname, "w") as fwr:
        fwr.write(minimized_prot_lig_pdb.split("# All scores below are weighted scores, not raw scores.\n")[0] + "\n")
        fwr.write(f"# Interaction energy: {interaction_energy}\n")
        fwr.write(f"# HBonds \n")
        fwr.write(f"{hbonds}\n")

        fwr.close()




