from matplotlib import pyplot as plt
import numpy as np


def erb_num_to_fc(erb_num):
    return 24.7 * (10 ** (0.00437 * erb_num) - 1) / 0.00437


def fc_to_erb(fc):
    return 24.7 * (4.37 * fc / 1000 + 1)


def delta_func(f_c, level_db):
    ret = np.zeros(N_FREQS)
    freqs = np.linspace(F_MIN, F_MAX, N_FREQS)
    for i, freq in enumerate(freqs):
        if np.isclose(freq, f_c, 1e-2):
            ret[i] = 10.0 ** (level_db / 20.0)
        else:
            ret[i] = 0.0
    return ret


def roex(f_c, level_db):
    f = np.linspace(F_MIN, F_MAX, N_FREQS)
    gs = (f - f_c) / f_c
    w = np.zeros(len(gs))

    p_l_51_1k = 4000.0 / fc_to_erb(1000.0)
    p_u = p_l_51 = 4.0 * f_c / fc_to_erb(f_c)

    for i, g in enumerate(gs):
        if g < 0:
            p = p_l_51 - 0.38 * (p_l_51 / p_l_51_1k) * (level_db - 51)
        else:
            p = p_u
        g = abs(g)
        w[i] = (1 + p * g) * np.exp(-p * g)

    return w


N_FREQS = 1000
F_C = 1000.0
F_MIN = 20.0
F_MAX = 20000.0
level_dbs = np.arange(20, 101, 10)
erb_nums = np.linspace(5, 40, 1000)
f_cs = erb_num_to_fc(erb_nums)

fig, ax = plt.subplots()
ax.set_box_aspect(1)
ax.set_xlabel('Number of ERB')
ax.set_ylabel('Excitation level /dB')
ax.set_xlim(5, 40)
ax.set_ylim(0, 100)

for level_db in level_dbs:
    spec = delta_func(F_C, level_db)
    excitation = np.zeros(len(erb_nums))

    for i, f_c in enumerate(f_cs):
        erb_num = erb_nums[i]
        w = roex(f_c, level_db)
        excitation[i] += np.dot(w, spec)

    ax.plot(erb_nums, 20 * np.log10(excitation + 1e-10), color='k')

plt.tight_layout()
plt.savefig('sin_excitation.pdf')
