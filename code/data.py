import numpy as np
from scipy.interpolate import interp1d  # type: ignore
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

SEED = 561840
rng = np.random.default_rng(SEED)

mu0 = 4 * np.pi * 1e-7

U1 = 220.0
f = 50.0
omega = 2 * np.pi * f
U2 = 48.0
N1 = 1380
N2 = 301
I2 = 3.0

a = 0.030
b = 0.020
l_fe = 0.120
d = 0.00035

rho_cu = 1.72e-8
rho_fe = 2.5e-7
w_h = 0.020

alpha = 0.07
beta = 0.04
gamma = 0.09

nx, ny = 55, 40
nr, nphi, nz = 35, 32, 18
nfe = 28

l_turn = 0.140
L = N1 * l_turn
j0 = 2.5e6
mu_eff = 1450 * mu0


H_tab = np.array(
    [50, 100, 200, 300, 500, 700, 1000, 1500, 2000, 3000, 5000, 8000], dtype=float
)
B_tab = np.array(
    [0.20, 0.50, 0.85, 1.05, 1.25, 1.35, 1.42, 1.48, 1.52, 1.55, 1.57, 1.58],
    dtype=float,
)
B_from_H = interp1d(H_tab, B_tab, kind="linear", fill_value="extrapolate")
H_from_B = interp1d(B_tab, H_tab, kind="linear", fill_value="extrapolate")
