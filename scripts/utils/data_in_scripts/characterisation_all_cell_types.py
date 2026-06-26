# Naive Approach purely biologically

stem_progenitor_cells = {
    "LTHSC.34+.BM",
    "LTHSC.34-.BM",
    "STHSC.150-.BM",
    "MPP3.48+.BM",
    "MPP4.135+.BM",
}

b_cells = {
    "proB.CLP.BM",
    "proB.FrA.BM",
    "proB.FrBC.BM",
    "B.FrE.BM",
    "B.T1.Sp",
    "B.T2.Sp",
    "B.T3.Sp",
    "B.Fo.Sp",
    "B.MZ.Sp",
    "B.Sp",
    "B.Fem.Sp",
    "B.GC.CB.Sp",
    "B.GC.CC.Sp",
    "B.mem.Sp",
    "B.PB.Sp",
    "B.PC.Sp",
    "B.PC.BM",
    "B1b.PC",
}

alpha_beta_t_cells = {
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
    "T.4.Nve.Fem.Sp",
    "T.8.Nve.Sp",
    "T.4.Sp.aCD3+CD40.18hr",
    "T8.TN.P14.Sp",
    "T8.TE.LCMV.d7.Sp",
    "T8.MP.LCMV.d7.Sp",
    "T8.Tcm.LCMV.d180.Sp",
    "T8.Tem.LCMV.d180.Sp",
}

treg_cells = {
    "Treg.4.25hi.Sp",
    "Treg.4.FP3+.Nrplo.Co",
}

gamma_delta_t_cells = {
    "Tgd.Sp",
    "Tgd.g1.1+d1.LN",
    "Tgd.g1.1+d1.24a+.Th",
    "Tgd.g2+d1.LN",
    "Tgd.g2+d1.24a+.Th",
    "Tgd.g2+d17.LN",
    "Tgd.g2+d17.24a+.Th",
}

nkt_cells = {
    "NKT.Sp",
    "NKT.Sp.LPS.3hr",
    "NKT.Sp.LPS.18hr",
    "NKT.Sp.LPS.3d",
}

nk_cells = {
    "NK.27+11b-.BM",
    "NK.27+11b+.BM",
    "NK.27-11b+.BM",
    "NK.27+11b-.Sp",
    "NK.27+11b+.Sp",
    "NK.27-11b+.Sp",
}

ilc_cells = {
    "ILC2.SI",
    "ILC3.CCR6+.SI",
    "ILC3.NKp46+.SI",
    "ILC3.NKp46-CCR6-.SI",
}

dendritic_cells = {
    "DC.4+.Sp",
    "DC.8+.Sp",
    "DC.pDC.Sp",
}

monocytes = {
    "Mo.6C+II-.Bl",
    "Mo.6C-II-.Bl",
}

macrophages = {
    "MF.226+II+480lo.PC",
    "MF.ICAM+480hi.PC",
    "MF.Fem.PC",
    "MF.Alv.Lu",
    "MF.PC",
    "MF.pIC.Alv.Lu",
    "MF.microglia.CNS",
    "MF.RP.Sp",
}

granulocytes = {
    "GN.BM",
    "GN.Sp",
    "GN.Thio.PC",
}

stromal_cells = {
    "IAP.SLN",
    "Ep.MEChi.Th",
    "BEC.SLN",
    "FRC.SLN",
    "LEC.SLN",
}

cell_lineage_groups = {
    "Stem/progenitor": stem_progenitor_cells,
    "B cells": b_cells,
    "Alpha-beta T cells": alpha_beta_t_cells,
    "Tregs": treg_cells,
    "Gamma-delta T cells": gamma_delta_t_cells,
    "NKT cells": nkt_cells,
    "NK cells": nk_cells,
    "ILCs": ilc_cells,
    "Dendritic cells": dendritic_cells,
    "Monocytes": monocytes,
    "Macrophages": macrophages,
    "Granulocytes": granulocytes,
    "Stromal cells": stromal_cells,
}

# OCR-based Clustering of cell types with 50 PCs 
cell_lineage_groups_OCR_based_cell_clustering_extensive = {
    "Stem_and_progenitor_cells": [
        'LTHSC.34-.BM',
        'LTHSC.34+.BM',
        'STHSC.150-.BM',
        'MPP4.135+.BM',
        'proB.CLP.BM',
        'proB.FrA.BM',
        'preT.DN1.Th',
        'preT.DN2a.Th',
        'MPP3.48+.BM'],
    "B_Cells": [
        'proB.FrBC.BM',
        'B.FrE.BM',
        'B1b.PC',
        'B.T1.Sp',
        'B.T2.Sp',
        'B.T3.Sp',
        'B.Sp',
        'B.Fem.Sp',
        'B.MZ.Sp',
        'B.Fo.Sp',
        'B.mem.Sp',
        'B.GC.CB.Sp',
        'B.GC.CC.Sp'],
    "Plasma_Cells": [
        'B.PB.Sp', 
        'B.PC.Sp', 
        'B.PC.BM'],
    "Early_T_Cells": [
        'preT.DN2b.Th',
        'preT.DN3.Th',
        'T.DN4.Th',
        'T.ISP.Th',
        'T.DP.Th',
        'Tgd.g2+d17.24a+.Th',
        'Tgd.g2+d1.24a+.Th',
        'Tgd.g1.1+d1.24a+.Th'],
    "Mature_T_Cells": [
        'T.4.Th',
        'T.8.Th',
        'T.4.Nve.Sp',
        'T.4.Nve.Fem.Sp',
        'T.8.Nve.Sp',
        'T.4.Sp.aCD3+CD40.18hr',
        'Treg.4.25hi.Sp',
        'T8.TN.P14.Sp',
        'T8.Tcm.LCMV.d180.Sp',
        'T8.Tem.LCMV.d180.Sp',
        'NKT.Sp',
        'NKT.Sp.LPS.3hr',
        'NKT.Sp.LPS.18hr',
        'NKT.Sp.LPS.3d',
        'Tgd.g2+d17.LN',
        'Tgd.g2+d1.LN',
        'Tgd.g1.1+d1.LN',
        'Tgd.Sp'],
    "ILCs_and_one_Treg": [
        'Treg.4.FP3+.Nrplo.Co',
        'ILC2.SI',
        'ILC3.NKp46-CCR6-.SI',
        'ILC3.NKp46+.SI',
        'ILC3.CCR6+.SI'],
    "T8_Subcluster": ['T8.TE.LCMV.d7.Sp', 'T8.MP.LCMV.d7.Sp'],
    "NKs": [
        'NK.27+11b-.BM',
        'NK.27+11b+.BM',
        'NK.27-11b+.BM',
        'NK.27+11b-.Sp',
        'NK.27+11b+.Sp',
        'NK.27-11b+.Sp'],
    "Myeloid_Cells": [
        'GN.BM',
        'GN.Sp',
        'GN.Thio.PC',
        'Mo.6C+II-.Bl',
        'Mo.6C-II-.Bl',
        'MF.pIC.Alv.Lu',
        'MF.226+II+480lo.PC',
        'MF.ICAM+480hi.PC',
        'MF.RP.Sp',
        'MF.Alv.Lu',
        'MF.microglia.CNS',
        'MF.PC',
        'MF.Fem.PC',
        'DC.4+.Sp',
        'DC.8+.Sp',
        'IAP.SLN'], #Exception?
    "Plasmacytoid_DC": ['DC.pDC.Sp'],
    "Stromal_Cells": [
        'FRC.SLN', 
        'BEC.SLN', 
        'LEC.SLN', 
        'Ep.MEChi.Th']}

# # OCR-based Clustering of cell types with 15 PCs 
cell_lineage_groups_OCR_based_cell_clustering_cut_down = {
    "Stem_and_progenitor_cells": [
        'LTHSC.34-.BM',
        'LTHSC.34+.BM',
        'STHSC.150-.BM',
        'MPP4.135+.BM',
        'proB.CLP.BM',
        'proB.FrA.BM',
        'preT.DN1.Th',
        'preT.DN2a.Th',
        'MPP3.48+.BM'],
    "B_Cells": [
        'proB.FrBC.BM',
        'B.FrE.BM',
        'B1b.PC',
        'B.T1.Sp',
        'B.T2.Sp',
        'B.T3.Sp',
        'B.Sp',
        'B.Fem.Sp',
        'B.MZ.Sp',
        'B.Fo.Sp',
        'B.mem.Sp',
        'B.GC.CB.Sp',
        'B.GC.CC.Sp'],
    "Plasma_Cells": [
        'B.PB.Sp', 'B.PC.Sp', 'B.PC.BM'],
    "Early_T_Cells": [
        'preT.DN2b.Th',
        'preT.DN3.Th',
        'T.DN4.Th',
        'T.ISP.Th',
        'T.DP.Th',
        'Tgd.g2+d17.24a+.Th',
        'Tgd.g2+d1.24a+.Th',
        'Tgd.g1.1+d1.24a+.Th'],
        "Mature_T_Cells": ['T.4.Th',
        'T.8.Th',
        'T.4.Nve.Sp',
        'T.4.Nve.Fem.Sp',
        'T.8.Nve.Sp',
        'T.4.Sp.aCD3+CD40.18hr',
        'Treg.4.25hi.Sp',
        'T8.TN.P14.Sp',
        'T8.Tcm.LCMV.d180.Sp',
        'T8.Tem.LCMV.d180.Sp',
        'NKT.Sp',
        'NKT.Sp.LPS.3hr',
        'NKT.Sp.LPS.18hr',
        'NKT.Sp.LPS.3d',
        'Tgd.g2+d17.LN',
        'Tgd.g2+d1.LN',
        'Tgd.g1.1+d1.LN',
        'Tgd.Sp'],
    "ILCs_and_one_Treg": [
        'Treg.4.FP3+.Nrplo.Co',
        'ILC2.SI',
        'ILC3.NKp46-CCR6-.SI',
        'ILC3.NKp46+.SI',
        'ILC3.CCR6+.SI'],
    "T8_Subpopulation": ['T8.TE.LCMV.d7.Sp', 'T8.MP.LCMV.d7.Sp'],
    "NKs": [
        'NK.27+11b-.BM',
        'NK.27+11b+.BM',
        'NK.27-11b+.BM',
        'NK.27+11b-.Sp',
        'NK.27+11b+.Sp',
        'NK.27-11b+.Sp'],
    "Granulocytes": ['GN.BM', 'GN.Sp', 'GN.Thio.PC'],
    "Monocytes_and_Macrophages": [
        'Mo.6C+II-.Bl',
        'Mo.6C-II-.Bl',
        'MF.pIC.Alv.Lu',
        'MF.226+II+480lo.PC',
        'MF.ICAM+480hi.PC',
        'MF.RP.Sp',
        'MF.Alv.Lu',
        'MF.microglia.CNS',
        'MF.PC',
        'MF.Fem.PC'],
    "DCs_and_Pericytes": ['DC.4+.Sp', 'DC.8+.Sp', 'IAP.SLN'],
    "Plasmacytoid_DC": ['DC.pDC.Sp'], #not originally inside of the output but often observed with more PCs
    "Stromal_cells": ['FRC.SLN', 'BEC.SLN', 'LEC.SLN', 'Ep.MEChi.Th']}