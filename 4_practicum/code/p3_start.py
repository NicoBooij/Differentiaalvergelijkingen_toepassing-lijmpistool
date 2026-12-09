# %% Practicum 3: een dikke lijmlaag op een aluminium plaat  (TW2 Differentiaalvergelijkingen)
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import brentq

DATA = "../data/"
T_omg = 20.0
Lh = 0.010                   # m: dikte van de laag (TODO meten)
z1, z2 = 0.003, 0.007        # m: hoogte van de thermokoppels boven de plaat (TODO meten)
h, k = 10.0, 0.30            # uit practicum 1 en 2 (TODO: jullie eigen waarden)

d = np.genfromtxt(DATA + "p3_laag_lijmA.csv", delimiter=",", names=True)
t = d["t_s"]

# %% Opdracht 1: bekijk de meting. Welk thermokoppel koelt het snelst af? Waarom?
plt.plot(t, d["T_z3_C"], ".", ms=2, label="z = 3 mm")
plt.plot(t, d["T_z7_C"], ".", ms=2, label="z = 7 mm")
plt.xlabel("t (s)"); plt.ylabel("T (°C)"); plt.legend(); plt.show()

# %% Opdracht 2: na een tijdje blijft alleen de eerste term van de reeks over:
# theta ~ b1 sin(lam1 z) exp(-t/tau1)  met 1/tau1 = alpha lam1^2.
# Onder Dirichlet (aluminium), boven geisoleerd (Neumann): lam1 = pi/(2 Lh).
sel = (t > 300) & (d["T_z7_C"] - T_omg > 3)
# TODO: tau1 met een rechte-lijnfit van ln(theta) tegen t
# TODO: alpha = 1 / (tau1 * lam1^2)

# %% Opdracht 3: de volledige reeksoplossing (Dirichlet onder, Neumann boven)
def exact(z, t, alpha, theta0, n=60):
    s = 0
    for j in range(1, n + 1):
        lam = (2 * j - 1) * np.pi / (2 * Lh)
        bn = 4 * theta0 / ((2 * j - 1) * np.pi)
        s = s + bn * np.sin(lam * z) * np.exp(-alpha * lam**2 * t)
    return s
# TODO: teken T_omg + exact(z1, t, alpha, theta0) en idem voor z2 samen met de meting.
#       Welke theta0 kies je? Waar wijkt het model af, en waarom?

# %% Opdracht 4: bovenkant is niet geisoleerd maar verliest warmte (Robin).
# Dan geldt tan(x) = -x/Bi met x = lam1 Lh en Bi = h Lh / k, met x tussen pi/2 en pi.
Bi = h * Lh / k
# TODO: x1 = brentq(lambda x: np.tan(x) + x / Bi, np.pi/2 + 1e-6, np.pi - 1e-6)
# TODO: alpha opnieuw. Hoeveel procent scheelt het?

# %% Opdracht 5: andere lijmstift (p3_laag_lijmB.csv of jullie eigen meting): verschilt alpha?
# Bereken ook k = alpha * rho * c en vergelijk met de tabelwaarde.
