import numpy as np
from matplotlib import pyplot as plt
from matplotlib.ticker import ScalarFormatter
from scipy.optimize import fsolve

excitation_level_db = np.linspace(0.0, 110.0, 100)
excitation_level = 10 ** (excitation_level_db / 10.0)
E_THRQ_dbs = [3.6, 6.3, 14.5, 20.2, 26.2]
E_THRQs = 10 ** (np.array(E_THRQ_dbs) / 10.0)
C = 0.047

alpha = A = 0.0
initial_guess = (0.2, 4.62)

fig, ax = plt.subplots()
ax.set_box_aspect(1)

for e_thrq in E_THRQs:
    specific_loudness = []
    g = 2.31 / e_thrq

    def equations(p):
        alpha, A = p
        return (
            C * ((2.31 + A)**alpha - A**alpha) - 0.00537,
            C * ((g * 10**10 + A)**alpha - A**alpha) - 4.62
        )
    alpha, A = fsolve(equations, initial_guess)
    for e in excitation_level:
        g = 2.31 / e_thrq
        if e < e_thrq:
            n_prime = C * np.power(2.0 * e / (e + e_thrq), 1.5) * \
                (np.power(g * e + A, alpha) - np.power(A, alpha))
        elif e < 10**10:
            n_prime = C * (np.power(g * e + A, alpha) - np.power(A, alpha))
        else:
            n_prime = C * np.power(e / (1.04e6), 0.5)
        specific_loudness.append(n_prime)
    ax.plot(excitation_level_db, specific_loudness,
            label=f'$E_\\mathrm{{THRQ}}={10.0 * np.log10(e_thrq):.1f} \\, \\mathrm{{dB}}$')

ax.set_xlabel('Excitation Level / dB')
ax.set_ylabel(r"Specific Loudness $N'$")
ax.set_xlim(0, 110)
ax.set_yscale('log')
ax.set_ylim(0.004, 50)
ax.yaxis.set_major_formatter(ScalarFormatter())
plt.tight_layout()
plt.legend()
plt.savefig('specific_loudness.pdf')
