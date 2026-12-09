# %% Practicum 5: lijm op verschillende ondergronden  (TW2 Differentiaalvergelijkingen)
# Eindige volumes: de laag als RC-netwerk, ondergrond + lijm, ongelijke cellen.
import numpy as np
import matplotlib.pyplot as plt
from scipy.linalg import lu_factor, lu_solve
from scipy.optimize import least_squares

DATA = "../data/"
T_omg, T_lijm = 20.0, 140.0
k_l, rc_l = 0.30, 1.9e6      # lijm: k (W/(m K)) en rho*c (J/(m3 K)), uit P1-P3
h_boven, h_onder = 10.0, 5.0 # W/(m2 K)
dl, ds = 0.008, 0.010        # m: dikte lijm en ondergrond (TODO meten)
rc_s = 600 * 1600.0          # ondergrond: rho (wegen + meten) * c (tabel). TODO

# %% Opdracht 1: het netwerk C dT/dt = A T + b (per m2)
def netwerk(k_s, Ns=10, Nl=16):
    dz = np.r_[np.full(Ns, ds / Ns), np.full(Nl, dl / Nl)]
    k = np.r_[np.full(Ns, k_s), np.full(Nl, k_l)]
    C = None                 # TODO: warmtecapaciteit per cel (J/(m2 K))
    N = Ns + Nl
    A = np.zeros((N, N)); b = np.zeros(N)
    for i in range(N - 1):
        G = None             # TODO: geleiding tussen cel i en i+1 (twee halve cellen in serie)
        A[i, i] -= G; A[i + 1, i + 1] -= G; A[i, i + 1] += G; A[i + 1, i] += G
    # TODO: randen onder en boven (Robin): G = 1/(1/h + dz/(2k)), bijdrage aan A en b
    T0 = np.r_[np.full(Ns, T_omg), np.full(Nl, T_lijm)]
    return A, b, C, T0, Ns, Nl

# %% Opdracht 2: Euler impliciet: (C - dt A) T_nieuw = C T + dt b
def simuleer(k_s, t):
    A, b, C, T, Ns, Nl = netwerk(k_s)
    dt = t[1] - t[0]
    lu = lu_factor(np.diag(C) - dt * A)      # één keer ontbinden, daarna snel oplossen
    uit = np.empty((len(t), 2))
    for j in range(len(t)):
        uit[j] = (0.5 * (T[Ns - 1] + T[Ns]), T[Ns + Nl // 2])   # grens, midden lijm
        T = lu_solve(lu, C * T + dt * b)
    return uit

d = np.genfromtxt(DATA + "p5_ondergrond_hout.csv", delimiter=",", names=True)
t = d["t_s"]; meet = np.column_stack([d["T_grens_C"], d["T_lijm_C"]])
# TODO: teken meting en simuleer(0.1, t)

# %% Opdracht 3: k van de ondergrond met kleinste kwadraten
sel = t > 20
def residu(p):
    return (simuleer(p[0], t)[sel] - meet[sel]).ravel()
# TODO: fit = least_squares(residu, x0=[0.1], bounds=([0.005], [5])); k_s = fit.x[0]
# TODO: herhaal met twee keer zoveel cellen (Ns=20, Nl=32 in netwerk). Verandert k?
# TODO: vergelijk met tabelwaarden (hout ca. 0,12-0,17; kurk ca. 0,04 W/(m K))

# %% Opdracht 4: energiebehoud
# TODO: houd bij hoeveel energie sum C (T - T_omg) er in de laag zit, en hoeveel er via de
#       randen is weggegaan. Klopt de som? Waarom is dat bij eindige volumes vanzelf zo?

# %% Opdracht 5: welke tijdstap mag Euler expliciet hier hebben? dt < min C_i / sum_j G_ij
# TODO
