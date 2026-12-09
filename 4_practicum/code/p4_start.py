# %% Practicum 4: laag op laag  (TW2 Differentiaalvergelijkingen)
# Eindige differenties met de method of lines: knopen z_0 .. z_N over de dikte.
import numpy as np
import matplotlib.pyplot as plt

DATA = "../data/"
T_omg, T_lijm = 20.0, 150.0  # C: TODO jullie waarden (T_lijm = gemeten temperatuur verse lijm)
k, h = 0.30, 10.0            # W/(m K), W/(m2 K)
alpha = 1.58e-7              # m2/s: uit practicum 3
d1 = 0.004                   # m: dikte van één laag (TODO meten)
dz = 0.0005                  # m
n1 = int(round(d1 / dz))     # aantal intervallen per laag

# %% Opdracht 1: het stelsel dT/dt = A T + b voor de onbekenden T_1 .. T_N
def rhs_matrix(N):
    """z_0: aluminium, Dirichlet T_0 = T_omg.  z_N: Robin, met een spiegelpunt T_{N+1}."""
    A = np.zeros((N, N)); b = np.zeros(N)
    r = alpha / dz**2
    for i in range(N):
        A[i, i] = -2 * r
        if i > 0: A[i, i - 1] = r
        if i < N - 1: A[i, i + 1] = r
    b[0] = None              # TODO: bijdrage van de Dirichlet-rand
    # spiegelpunt: -k (T_{N+1} - T_{N-1}) / (2 dz) = h (T_N - T_omg)
    A[N - 1, N - 2] = None   # TODO
    A[N - 1, N - 1] = None   # TODO
    b[N - 1] = None          # TODO
    return A, b

# %% Opdracht 2: Euler expliciet; op t = t1 komt laag 2 erbij
def simuleer(t1, dt, t_eind=400.0):
    T = np.full(n1, T_lijm)
    A, b = rhs_matrix(n1)
    tijd, Tg = [0.0], [T[-1]]
    t, nieuw = 0.0, True
    while t < t_eind - 1e-9:
        if nieuw and t >= t1 - 1e-9:
            T = np.r_[T, np.full(n1, T_lijm)]
            T[n1 - 1] = 0.5 * (T[n1 - 1] + T_lijm)   # grensknoop: gemiddelde (waarom?)
            A, b = rhs_matrix(2 * n1)
            nieuw = False
        T = None             # TODO: één stap Euler expliciet
        t += dt
        tijd.append(t); Tg.append(T[n1 - 1])
    return np.array(tijd), np.array(Tg)

# TODO: vergelijk simuleer(30, 0.5) met p4_laag_op_laag_t30.csv (en t90)

# %% Opdracht 3: stabiliteit
# TODO: bereken dz^2 / (2 alpha). Probeer dt net eronder en net erboven. Wat zie je?

# %% Opdracht 4: Euler impliciet: (I - dt A) T_nieuw = T + dt b
# TODO: pas simuleer aan (np.linalg.solve) en neem dt = 5 s. Klopt het nog?

# %% Opdracht 5: hoe lang mag je wachten met laag 2?
# Neem aan: twee lagen hechten goed als de grens na laag 2 weer boven 100 C komt.
# TODO: zoek de langste wachttijd t1. Wat gebeurt er als het pistool op 180 C staat?

# %% Opdracht 6: het twee-blokkenmodel (eerst met pen en papier oplossen met Laplace)
rc = k / alpha
C = rc * d1; Ga, Gm, Gh = 2 * k / d1, k / d1, h
# TODO: vul jullie Laplace-oplossing in voor theta1(s) en theta2(s), s = t - t1
# TODO: teken T_omg + (theta1 + theta2)/2 samen met de meting en de eindige-differentie-oplossing
