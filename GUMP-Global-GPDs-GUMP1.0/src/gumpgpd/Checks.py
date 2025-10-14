#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Oct 14 11:53:12 2025

@author: fpaslan
"""

# Step 1: Import the observable class and create an instance
from GUMPGPD.Observables import GPDobserv

# Create an observable object with fixed kinematics
# (You can change these numbers later)
init_x  = 0.3      # momentum fraction
init_xi = 0.001    # small skewness
init_t  = -0.2     # momentum transfer squared (GeV^2)
init_Q  = 4.0      # photon virtuality (GeV)
p       = 1        # parity: +1 for vector GPDs (H,E), -1 for axial (Ht,Et)

# Instantiate the observable
obs = GPDobserv(init_x, init_xi, init_t, init_Q, p)

# Step 2 (fixed): import and build the correct number of parameters
from GUMPGPD.Parameters import ParaManager_Unp
import numpy as np

# The ParaManager_Unp expects exactly 51 parameters
Paralst = np.ones(51) * 0.5   # 51 dummy values

# Create the parameter array
ParaAll = ParaManager_Unp(Paralst)
# build the narrow array again
ParaAll_H = ParaAll[0:1, :, :, 0:1, :]     # (1, 1, 5, 1, n_params)
# make sure it is contiguous
ParaAll_H = np.ascontiguousarray(ParaAll_H)

TFF_val = obs.TFFNLO(ParaAll_H, muf=4.0, meson=1)
TFF_scalar = np.trapz(TFF_val, dx=1)  # rough integral assuming uniform spacing
print("TFF (approx integrated) =", TFF_scalar)










