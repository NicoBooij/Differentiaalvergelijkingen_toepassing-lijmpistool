# %% Practicum 1: een lijmdruppel koelt af  (TW2 Differentiaalvergelijkingen)
# Werk de opdrachten van boven naar beneden uit. Waar 'TODO' staat, vul je zelf iets in.
# Elk blok (# %%) kun je los uitvoeren, in VS Code, Spyder, Jupyter of Google Colab.
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

DATA = "../data/"            # map met jullie csv-bestanden (of de voorbeeldbestanden)
T_omg = 20.0                 # C: TODO jullie gemeten omgevingstemperatuur
rho, c = 950.0, 2000.0       # kg/m3, J/(kg K): dichtheid en soortelijke warmte lijm (tabel)

# Eén regel per druppel: bestandsnaam, gewogen massa (g)
druppels = [
    ("p1_druppel_r3_T150.csv", 0.058),
    ("p1_druppel_r5_T150.csv", 0.244),
    ("p1_druppel_r7_T150.csv", 0.689),
    ("p1_druppel_r5_T120.csv", 0.251),
]

# %% Opdracht 1: bekijk de metingen
for naam, massa in druppels:
    d = np.genfromtxt(DATA + naam, delimiter=",", names=True)
    plt.plot(d["t_s"], d["T_C"], ".", ms=2, label=naam)
plt.xlabel("t (s)"); plt.ylabel("T (°C)"); plt.legend(); plt.show()
# Waarom stijgt de temperatuur in de eerste seconden eerst?

# %% Opdracht 2: tau met de kleinste-kwadratenmethode via een rechte lijn
# Model: T(t) = T_omg + theta0 * exp(-t/tau)  ->  ln(T - T_omg) = ln(theta0) - t/tau
naam, massa = druppels[1]
d = np.genfromtxt(DATA + naam, delimiter=",", names=True)
t, T = d["t_s"], d["T_C"]
ip = np.argmax(T)
sel = (t > t[ip] + 10) & (T - T_omg > 3)       # alleen na de piek en duidelijk boven T_omg
a, b = np.polyfit(t[sel], np.log(T[sel] - T_omg), 1)
tau_lin = None               # TODO: tau uit de helling a
print("tau (rechte lijn) =", tau_lin)

# %% Opdracht 3: tau met curve_fit (niet-lineaire kleinste kwadraten)
def model(t, theta0, tau):
    return T_omg + theta0 * np.exp(-t / tau)

# TODO: (theta0, tau), cov = curve_fit(model, ..., ..., p0=(..., ...))
# TODO: teken meting en model in één figuur; teken ook de residuen T - model

# %% Opdracht 4: tau voor alle druppels, en h uit tau tegen r
# Halve bol: V = 2/3 pi r^3, warmte weg via A = 2 pi r^2  ->  tau = rho c r / (3 h)
r_lijst, tau_lijst = [], []
for naam, massa in druppels:
    r = None                 # TODO: straal (m) uit de massa
    tau = None               # TODO: tau van deze druppel (hergebruik opdracht 3)
    r_lijst.append(r); tau_lijst.append(tau)
# TODO: kleinste kwadraten voor tau = q * r (rechte door de oorsprong): q = sum(r*tau)/sum(r^2)
# TODO: h = rho c / (3 q).  Bereken ook Bi = h r / k (k = 0,30 W/(m K)). Is 'één blok' redelijk?

# %% Opdracht 5: Euler voorwaarts
# dT/dt = -(T - T_omg)/tau. Reken uit met dt = 20 s, 300 s en 500 s en vergelijk met de exacte oplossing.
# TODO
