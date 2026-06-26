from utils.dataset_imports import *
import pandas as pd

cell_names_in_lineage_tree = {
    # Stem
    "LTHSC.34-.BM",
    "LTHSC.34+.BM",
    "STHSC.150-.BM",
    "MPP4.135+.BM",
    "MPP3.48+.BM",

    # B lineage
    "proB.CLP.BM",
    "proB.FrA.BM",
    "proB.FrBC.BM",
    "preB.FrD.BM",
    "B.FrE.BM",
    "B1b.PC",
    "B.T1.Sp",
    "B.Sp",
    "B.Fem.Sp",
    "B.T2.Sp",
    "B.T3.Sp",
    "B.Fo.Sp",
    "B.MZ.Sp",
    "B.GC.CB.Sp",
    "B.GC.CC.Sp",
    "B.PB.Sp",
    "B.mem.Sp",
    "B.PC.Sp",
    "B.PC.BM",

    # γδ T
    "Tgd.Sp",
    "Tgd.g2+d17.24a+.Th",
    "Tgd.g2+d1.24a+.Th",
    "Tgd.g1.1+d1.24a+.Th",
    "Tgd.g2+d17.LN",
    "Tgd.g2+d1.LN",
    "Tgd.g1.1+d1.LN",

    # αβ T developmental
    "preT.DN1.Th",
    "preT.DN2a.Th",
    "preT.DN2b.Th",
    "preT.DN3.Th",
    "T.DN4.Th",
    "T.ISP.Th",
    "T.DP.Th",
    "T.4.Th",
    "T.8.Th",
    "T.4.Nve.Sp",
    "T.8.Nve.Sp",

    # Activated T
    "T8.TN.P14.Sp",
    "T8.Tcm.LCMV.d180.Sp",
    "T8.MP.LCMV.d7.Sp",
    "T8.Tem.LCMV.d180.Sp",
    "T8.TE.LCMV.d7.Sp",
    "T8.IEL.LCMV.d7.SI",
    "Treg.4.25hi.Sp",
    "Treg.4.FP3+.Nrplo.Co",
    "T.4.Sp.aCD3+CD40.18hr",
    "NKT.Sp",
    "NKT.Sp.LPS.3hr",
    "NKT.Sp.LPS.18hr",
    "NKT.Sp.LPS.3d",

    # NK / ILC
    "NK.27+11b-.Sp",
    "NK.27+11b-.BM",
    "NK.27+11b+.Sp",
    "NK.27+11b+.BM",
    "NK.27-11b+.Sp",
    "NK.27-11b+.BM",
    "ILC3.NKp46+.SI",
    "ILC3.NKp46-CCR6-.SI",
    "ILC3.CCR6+.SI",
    "ILC2.SI",

    # Monocytes
    "Mo.6C+II-.Bl",
    "Mo.6C-II-.Bl",

    # Macrophages 
    "MF.Alv.Lu",
    "MF.pIC.Alv.Lu",
    "MF.microglia.CNS",
    "MF.PC",
    "MF.RP.Sp",
    "MF.LP.SI",
    "MF.226+II+480lo.PC",

    # Granulocytes
    "GN.BM",
    "GN.Thio.PC",
    "GN.Sp",

    # Dendritic cells
    "DC.pDC.Sp",
    "DC.8+.Sp",
    "DC.4+.Sp",
    "DC.103+11b+.SI",
    "DC.103+11b-.SI",

    # Stromal
    "BEC.SLN",
    "Ep.MEChi.Th",
    "FRC.CD140a+",
    "Madcam-.CD35-.SLN",
    "IAP.SLN",
    "LEC.SLN",
}

group5 = {
    # Stem
    "STHSC.150-.BM",

    # Monocytes
    "Mo.6C+II-.Bl",
    "Mo.6C-II-.Bl",

    # Macrophages
    "MF.LP.SI",
    "MF.226+II+480lo.PC",

    # Granulocytes
    "GN.BM",
    "GN.Thio.PC",
    "GN.Sp",

    # Dendritic cells
    "DC.pDC.Sp",
    "DC.8+.Sp",
    "DC.4+.Sp",
    "DC.103+11b+.SI",
    "DC.103+11b-.SI",
}

stromal_MFs = {
    "MF.Alv.Lu",
    "MF.pIC.Alv.Lu",
    "MF.microglia.CNS",
    "MF.PC",
    "MF.RP.Sp",
    'MF.Fem.PC',
    'MF.ICAM+480hi.PC'
}

df_rna_seq = fetch_df("df_rna_seq")
cell_names_in_rna_seq = set(df_rna_seq.columns[1:])

df_atac_seq = fetch_df("df_atac_seq")
cell_names_in_atac_seq = set(df_atac_seq.columns[8:])

print("Cell types not present in ATAC-seq file but in lineage tree")
print(cell_names_in_lineage_tree - cell_names_in_atac_seq, "\n")
print("Cell types not present in lineage tree but in ATAC-seq file")
print(cell_names_in_atac_seq - cell_names_in_lineage_tree, "\n")
print("\n\n")

print("Cell types not present in RNA-seq file but in lineage tree")
print(cell_names_in_lineage_tree - cell_names_in_rna_seq, "\n")
print("Cell types not present in lineage tree but in RNA-seq file")
print(cell_names_in_rna_seq - cell_names_in_lineage_tree, "\n")
print("\n\n")

print("Cell types not present in RNA-seq file but in ATAC-seq file")
print(cell_names_in_atac_seq - cell_names_in_rna_seq, "\n")
print("Cell types not present in ATAC-seq file but in RNA-seq file")
print(cell_names_in_rna_seq - cell_names_in_atac_seq, "\n")
print("\n\n")

print("Cell types not present in ATAC-seq file but in group_5's marked area")
print(group5 - cell_names_in_atac_seq, "\n")
print("Cell types not present in RNA-seq file but in group_5's marked area")
print(group5 - cell_names_in_rna_seq, "\n")

#sets filtered for occurence in ATAC-seq and RNA-seq data

in_rna_and_atac_seq = cell_names_in_rna_seq & cell_names_in_atac_seq
print("Cells in RNA and ATAC seq")
print(in_rna_and_atac_seq)
print(len(in_rna_and_atac_seq))

cell_names_group_5_canonically = group5 & in_rna_and_atac_seq
cell_names_group_5_and_stromal_macrophages = (group5 | stromal_MFs) & in_rna_and_atac_seq
cell_names_stromal_macrophages = stromal_MFs & in_rna_and_atac_seq
cell_names_all_macrophages = {"MF.Alv.Lu", "MF.pIC.Alv.Lu", "MF.microglia.CNS", "MF.PC", "MF.RP.Sp", "MF.LP.SI", "MF.226+II+480lo.PC"} & in_rna_and_atac_seq
cell_names_entire_tree = cell_names_in_lineage_tree & in_rna_and_atac_seq
cell_names_not_group_5 = cell_names_in_lineage_tree & in_rna_and_atac_seq - cell_names_group_5_canonically
cell_names_not_in_rna_but_atac = cell_names_in_atac_seq - cell_names_in_rna_seq
cell_names_not_in_atac_but_rna = cell_names_in_rna_seq - cell_names_in_atac_seq

cell_name_lists = [
    (cell_names_group_5_canonically, "cell_names_group_5_canonically"),
    (cell_names_group_5_and_stromal_macrophages, "cell_names_group_5_and_stromal_macrophages"),
    (cell_names_stromal_macrophages, "cell_names_stromal_macrophages"),
    (cell_names_all_macrophages, "cell_names_all_macrophages"),
    (cell_names_entire_tree, "cell_names_entire_tree"),
    (cell_names_not_group_5, "cell_names_not_group_5"),
    (in_rna_and_atac_seq, "cell_names_in_rna_and_atac_seq"),
    (cell_names_not_in_atac_but_rna, "cell_names_not_in_atac_but_rna"),
    (cell_names_not_in_rna_but_atac, "cell_names_not_in_rna_but_atac")
]

for cell_name_list, list_name in cell_name_lists:
    save_cell_list(cell_name_list, list_name)
