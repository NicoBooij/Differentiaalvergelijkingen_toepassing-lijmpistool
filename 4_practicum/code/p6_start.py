# %% Practicum 6: krimp van een lijmstrip  (TW2 Differentiaalvergelijkingen)
# Eindige elementen over de dikte van de strip, daarna de krimp met kleinste kwadraten.
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import least_squares

DATA = "../data/"
T_omg, T_lijm = 20.0, 150.0
k, rc = 0.30, 1.9e6
h_boven = 10.0
d = 0.004                    # m: dikte van de strip (TODO meten)
ondergrond = "alu"           # of "depron"

dT = np.genfromtxt(DATA + f"p6_strip_{ondergrond}_temperatuur.csv", delimiter=",", names=True)
dL = np.genfromtxt(DATA + f"p6_strip_{ondergrond}_lengte.csv", delimiter=",", names=True)

# %% Opdracht 1 en 2: FEM met lineaire elementen: M dT/dt + K T = f
def fem(h_onder, t, ne=16):
    n = ne + 1; z = np.linspace(0, d, n); he = d / ne
    K = np.zeros((n, n)); M = np.zeros((n, n)); f = np.zeros(n)
    Ke = None                # TODO: elementstijfheidsmatrix  k/he * [[1,-1],[-1,1]]
    Me = None                # TODO: elementmassamatrix  rc*he/6 * [[2,1],[1,2]]
    for e in range(ne):      # assembleren
        idx = [e, e + 1]
        K[np.ix_(idx, idx)] += Ke; M[np.ix_(idx, idx)] += Me
    # Robin-randen zijn natuurlijke randvoorwaarden: ze komen in K en f
    # TODO: K[0,0], f[0] (onder) en K[-1,-1], f[-1] (boven)
    T = np.full(n, T_lijm); dt = t[1] - t[0]
    S = M + dt * K           # Euler impliciet: (M + dt K) T_nieuw = M T + dt f
    uit = np.empty((len(t), n))
    for j in range(len(t)):
        uit[j] = T
        T = np.linalg.solve(S, M @ T + dt * f)
    return z, uit

# %% Opdracht 3: h_onder met kleinste kwadraten (thermokoppel zit in het midden = middelste knoop)
t = dT["t_s"]; sel = t > 20
# TODO: residu(p) = fem(p[0], t)[1][sel][:, middelste knoop] - dT["T_C"][sel]
# TODO: fit = least_squares(...). Teken T onder, midden, boven en gemiddeld tegen t.

# %% Opdracht 4: krimp. L = L20 * (1 + alpha_L (T - 20))
# TODO: Tgem = np.trapezoid(uit, z, axis=1) / d  (gemiddelde temperatuur over de dikte)
# TODO: rechte-lijnfit van L tegen Tgem - 20 -> L20 en alpha_L
# TODO: doe hetzelfde met de thermokoppeltemperatuur. Welke is beter, en waarom vooral op alu?

# %% Opdracht 5: doorkijk kromtrekken
# Een temperatuurverschil dT over de dikte geeft een kromming kappa ~ alpha_L * dT / d.
# TODO: bereken de grootste kromming op hout en op alu. Wat betekent dit voor een 3D-print?
