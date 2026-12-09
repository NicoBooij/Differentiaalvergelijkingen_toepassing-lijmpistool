# %% Practicum 2: een lijmstift met één eind in warm water  (TW2 Differentiaalvergelijkingen)
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit
from scipy.integrate import solve_bvp

DATA = "../data/"
T_omg = 20.0                 # C: TODO gemeten
d, L = 0.011, 0.060          # m: diameter van de stift, lengte boven het water (TODO meten)
k = 0.30                     # W/(m K): warmtegeleidingscoefficient lijm (tabel)

prof = np.genfromtxt(DATA + "p2_profiel.csv", delimiter=",", names=True)
x = prof["x_mm"] / 1000      # m
theta = prof["T_C"] - T_omg  # K
theta0 = theta[0]

# %% Opdracht 1: lange stift: theta = theta0 exp(-m x)  ->  rechte lijn in ln(theta)
sel = theta > 2              # waarom laten we kleine theta weg?
# TODO: a, b = np.polyfit(...);  m = ...
# TODO: h volgt uit m^2 = 4h/(k d)

# %% Opdracht 2: eindige stift met warmteverlies aan het topje (Robin)
# theta(x) = theta0 * [cosh(m(L-x)) + s sinh(m(L-x))] / [cosh(mL) + s sinh(mL)],  s = h/(m k)
def theta_eindig(x, m):
    h = m**2 * k * d / 4
    s = h / (m * k)
    return None              # TODO: de formule hierboven

# TODO: (m,), cov = curve_fit(theta_eindig, x, theta, p0=(100,))
# TODO: teken meting, lange-stift-model en eindige-stift-model in één figuur

# %% Opdracht 3: hetzelfde randwaardeprobleem numeriek met solve_bvp
# theta'' = m^2 theta,  theta(0) = theta0,  -k theta'(L) = h theta(L)
def f(x, y):                 # y[0] = theta, y[1] = theta'
    return np.vstack([y[1], None])        # TODO
def rv(ya, yb):              # randvoorwaarden: beide uitdrukkingen moeten 0 worden
    return np.array([None, None])         # TODO
# xs = np.linspace(0, L, 50); sol = solve_bvp(f, rv, xs, np.zeros((2, xs.size)) + 1)
# TODO: vergelijk sol.sol(xs)[0] met theta_eindig

# %% Opdracht 4: wanneer is het profiel stationair?
d2 = np.genfromtxt(DATA + "p2_opwarmen_x10.csv", delimiter=",", names=True)
t, T = d2["t_s"], d2["T_C"]
def nadering(t, Tinf, A, tau):
    return Tinf - A * np.exp(-t / tau)
# TODO: fit alleen het laatste deel (t > 600 s). Hoe lang moet je minstens wachten?
