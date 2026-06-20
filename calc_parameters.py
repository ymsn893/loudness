import numpy as np
from scipy.optimize import fsolve
from matplotlib import pyplot as plt


C = 0.047
E_THRQ = 2.31
G_dbs = np.linspace(-25.0, 0.0, 10)
Gs = 10 ** (G_dbs / 10.0)
alphas = []
As = []
current_guess = (0.2, 4.62)

for G in Gs:
    def equations(p):
        alpha, A = p
        return (
            C * ((2.31 + A)**alpha - A**alpha) - 0.00537,
            C * ((G * 10**10 + A)**alpha - A**alpha) - 4.62
        )

    alpha, A = fsolve(equations, current_guess)
    alphas.append(alpha)
    As.append(A)
    current_guess = (alpha, A)

fig, ax = plt.subplots()
ax.set_box_aspect(1)
ax.set_xlabel(r'$G$ /dB')
ax.set_ylabel(r'$\alpha$')
ax.set_xlim(-25, 0)
ax.plot(G_dbs, alphas, color='k')
plt.tight_layout()
plt.savefig('alpha.pdf')

fig, ax = plt.subplots()
ax.set_box_aspect(1)
ax.set_xlabel(r'$G$ /dB')
ax.set_ylabel(r'$A$')
ax.set_xlim(-25, 0)
ax.plot(G_dbs, As, color='k')

plt.tight_layout()
plt.savefig('A.pdf')
