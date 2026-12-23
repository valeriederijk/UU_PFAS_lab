# -*- coding: utf-8 -*-
"""
Created on Mon Aug 18 10:58:05 2025

@author: 6346650
"""

# Original dictionary (unchanged): targets without their own labeled standard
target_EIS_analogs = {
    "PFTrDA": "13C2-PFTeDA",
    "PFPeS": "13C3-PFHxS",
    "PFHpS": "13C8-PFOS",
    "PFNS": "13C8-PFOS",
    "PFDS": "13C8-PFOS",
    "PFDoS": "13C8-PFOS",
    "ADONA": "13C3-HFPO-DA",
    "PFMPA": "13C5-PFPeA",
    "PFMBA": "13C5-PFPeA",
    "NFDHA": "13C5-PFHxA",
    "9Cl-PF3ONS": "13C3-HFPO-DA",
    "11Cl-PF3OUdS": "13C3-HFPO-DA",
    "PFEESA": "13C5-PFHxA",
    "3:3FTCA": "13C5-PFPeA",
    "5:3FTCA": "13C5-PFHxA",
    "7:3FTCA": "13C5-PFHxA"
}

# New dictionary: the analogs above plus the linear (L-) and branched (Br-)
target_EIS_analogs_isomers = {
    "PFTrDA": "13C2-PFTeDA",
    "PFPeS": "13C3-PFHxS",
    "PFHpS": "13C8-PFOS",
    "PFNS": "13C8-PFOS",
    "PFDS": "13C8-PFOS",
    "PFDoS": "13C8-PFOS",
    "ADONA": "13C3-HFPO-DA",
    "PFMPA": "13C5-PFPeA",
    "PFMBA": "13C5-PFPeA",
    "NFDHA": "13C5-PFHxA",
    "9Cl-PF3ONS": "13C3-HFPO-DA",
    "11Cl-PF3OUdS": "13C3-HFPO-DA",
    "PFEESA": "13C5-PFHxA",
    "3:3FTCA": "13C5-PFPeA",
    "5:3FTCA": "13C5-PFHxA",
    "7:3FTCA": "13C5-PFHxA",
    # Linear / branched isomers
    "L-PFOA": "13C8-PFOA",
    "Br-PFOA": "13C8-PFOA",
    "L-PFNA": "13C9-PFNA",
    "Br-PFNA": "13C9-PFNA",
    "L-PFHxS": "13C3-PFHxS",
    "Br-PFHxS": "13C3-PFHxS",
    "L-PFOS": "13C8-PFOS",
    "Br-PFOS": "13C8-PFOS",
    "L-PFOSA": "13C8-PFOSA",
    "Br-PFOSA": "13C8-PFOSA",
    "L-NEtFOSA": "D5-NEtFOSA",
    "Br-NEtFOSA": "D5-NEtFOSA",
    "L-NMeFOSA": "D3-NMeFOSA",
    "Br-NMeFOSA": "D3-NMeFOSA",
    "L-NEtFOSE": "D9-NEtFOSE",
    "Br-NEtFOSE": "D9-NEtFOSE",
    "L-NMeFOSE": "D7-NMeFOSE",
    "Br-NMeFOSE": "D7-NMeFOSE",
    "L-NEtFOSAA": "D5-NEtFOSAA",
    "Br-NEtFOSAA": "D5-NEtFOSAA",
    "L-NMeFOSAA": "D3-NMeFOSAA",
    "Br-NMeFOSAA": "D3-NMeFOSAA"
}

NIS_PFBA = "13C3-PFBA"
NIS_PFHxA = "13C2-PFHxA"
NIS_PFOA = "13C4-PFOA"
NIS_PFNA = "13C5-PFNA"
NIS_PFDA = "13C2-PFDA"
NIS_PFHxS ="18O2-PFHxS"
NIS_PFOS = "13C4-PFOS"

EIS_NIS_analogs = {
    'D7-NMeFOSE': NIS_PFOS, 'D9-NEtFOSE': NIS_PFOS, '13C4-PFBA': NIS_PFBA, '13C3-HFPO-DA': NIS_PFHxA,
    '13C5-PFPeA': NIS_PFHxA, '13C2-4:2FTS': NIS_PFHxS, '13C2-6:2FTS': NIS_PFHxS, '13C2-8:2FTS': NIS_PFHxS,
    'D3-NMeFOSAA': NIS_PFOS, 'D5-NEtFOSAA': NIS_PFOS, '13C5-PFHxA': NIS_PFHxA, '13C4-PFHpA': NIS_PFHxA,
    '13C8-PFOA': NIS_PFOA, '13C3-PFBS': NIS_PFHxS, '13C3-PFHxS': NIS_PFHxS, '13C8-PFOS': NIS_PFOS,
    '13C8-PFOSA': NIS_PFOS, 'D3-NMeFOSA': NIS_PFOS, 'D5-NEtFOSA': NIS_PFOS, '13C9-PFNA': NIS_PFNA,
    '13C6-PFDA': NIS_PFDA,'13C7-PFUnA': NIS_PFDA, '13C2-PFDoA': NIS_PFDA, '13C2-PFTeDA': NIS_PFDA
}