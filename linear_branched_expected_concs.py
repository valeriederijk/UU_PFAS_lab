# -*- coding: utf-8 -*-
"""
Created on Fri Aug 15 16:00:32 2025

@author: 6346650

L-/Br- entries: the original total is split using the L/Br ratio
(Br = total / (1 + ratio); L = total * ratio / (1 + ratio)).
"""
expected_concs_EIS = {
    'D7-NMeFOSE': 25, 'D9-NEtFOSE': 25, '13C4-PFBA': 10, '13C3-HFPO-DA': 10,
    '13C5-PFPeA': 5, '13C2-4:2FTS': 5, '13C2-6:2FTS': 5, '13C2-8:2FTS': 5,
    'D3-NMeFOSAA': 5, 'D5-NEtFOSAA': 5, '13C5-PFHxA': 2.5, '13C4-PFHpA': 2.5,
    '13C8-PFOA': 2.5, '13C3-PFBS': 2.5, '13C3-PFHxS': 2.5, '13C8-PFOS': 2.5,
    '13C8-PFOSA': 2.5, 'D3-NMeFOSA': 2.5, 'D5-NEtFOSA': 2.5, '13C9-PFNA': 1.25,
    '13C6-PFDA': 1.25, '13C7-PFUnA': 1.25, '13C2-PFDoA': 1.25, '13C2-PFTeDA': 1.25
}
expected_target_conc_1 = [0.8, 2, 5, 10, 20, 50, 250]
expected_target_conc_2 = [2, 5, 12.5, 25, 50, 125, 625]
expected_target_conc_3 = [0.2, 0.5, 1.25, 2.5, 5, 12.5, 62.5]

# Isomer compounds are split into L-/Br- (see note above)
expected_concs_target_analytes = {
    'PFBA': expected_target_conc_1,
    '4:2FTS': expected_target_conc_1,
    '6:2FTS': expected_target_conc_1,
    '8:2FTS': expected_target_conc_1,
    'HFPO-DA': expected_target_conc_1,
    'ADONA': expected_target_conc_1,
    '11Cl-PF3OUdS': expected_target_conc_1,
    '9Cl-PF3ONS': expected_target_conc_1,
    'PFPeA': [0.4, 1, 2.5, 5, 10, 25, 125],
    'L-NMeFOSE': [1.3506, 3.3766, 8.4416, 16.8831, 33.7662, 84.4156, 422.0779],
    'Br-NMeFOSE': [0.6494, 1.6234, 4.0584, 8.1169, 16.2338, 40.5844, 202.9221],
    'L-NEtFOSE': [1.2908, 3.227, 8.0674, 16.1348, 32.2695, 80.6738, 403.3688],
    'Br-NEtFOSE': [0.7092, 1.773, 4.4326, 8.8652, 17.7305, 44.3262, 221.6312],
    'PFHxA': expected_target_conc_3,
    'PFHpA': expected_target_conc_3,
    'L-PFOA': [0.1327, 0.3316, 0.8291, 1.6582, 3.3165, 8.2912, 41.4562],
    'Br-PFOA': [0.0673, 0.1684, 0.4209, 0.8418, 1.6835, 4.2088, 21.0438],
    'L-PFNA': [0.1306, 0.3264, 0.816, 1.6319, 3.2639, 8.1597, 40.7986],
    'Br-PFNA': [0.0694, 0.1736, 0.434, 0.8681, 1.7361, 4.3403, 21.7014],
    'PFDA': expected_target_conc_3,
    'PFUnA': expected_target_conc_3,
    'PFDoA': expected_target_conc_3,
    'PFTrDA': expected_target_conc_3,
    'PFTeDA': expected_target_conc_3,
    'PFBS': expected_target_conc_3,
    'PFPeS': expected_target_conc_3,
    'L-PFHxS': [0.1622, 0.4055, 1.0137, 2.0274, 4.0548, 10.1371, 50.6853],
    'Br-PFHxS': [0.0378, 0.0945, 0.2363, 0.4726, 0.9452, 2.3629, 11.8147],
    'PFHpS': expected_target_conc_3,
    'L-PFOS': [0.1577, 0.3943, 0.9857, 1.9715, 3.9429, 9.8573, 49.2865],
    'Br-PFOS': [0.0423, 0.1057, 0.2643, 0.5285, 1.0571, 2.6427, 13.2135],
    'L-PFOSA': [0.1331, 0.3328, 0.8319, 1.6639, 3.3278, 8.3194, 41.597],
    'Br-PFOSA': [0.0669, 0.1672, 0.4181, 0.8361, 1.6722, 4.1806, 20.903],
    'L-NMeFOSA': [0.1448, 0.3619, 0.9047, 1.8094, 3.6188, 9.047, 45.2348],
    'Br-NMeFOSA': [0.0552, 0.1381, 0.3453, 0.6906, 1.3812, 3.453, 17.2652],
    'L-NEtFOSA': [0.1476, 0.3691, 0.9228, 1.8455, 3.6911, 9.2277, 46.1387],
    'Br-NEtFOSA': [0.0524, 0.1309, 0.3272, 0.6545, 1.3089, 3.2723, 16.3613],
    'L-NMeFOSAA': [0.152, 0.3801, 0.9502, 1.9005, 3.801, 9.5024, 47.512],
    'Br-NMeFOSAA': [0.048, 0.1199, 0.2998, 0.5995, 1.199, 2.9976, 14.988],
    'L-NEtFOSAA': [0.1551, 0.3876, 0.9691, 1.9382, 3.8764, 9.691, 48.4551],
    'Br-NEtFOSAA': [0.0449, 0.1124, 0.2809, 0.5618, 1.1236, 2.809, 14.0449],
    'PFNS': expected_target_conc_3,
    'PFDS': expected_target_conc_3
}