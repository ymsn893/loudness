from matplotlib import pyplot as plt
from matplotlib import ticker

f_outer = [20, 25, 31.5, 40, 50, 63, 80, 100, 125, 160, 200, 250, 315, 400, 500, 630, 750,
           800, 1000, 1250, 1500, 1600, 2000, 2500, 3000, 3150, 4000, 5000, 6000, 6300, 8000,
           9000, 10000, 11200, 12500, 14000, 15000, 16000, 20000]
tf_outer = [0, 0, 0, 0, 0, 0, 0, 0, 0.1, 0.3, 0.5, 0.9, 1.4, 1.6, 1.7, 2.5, 2.7, 2.6, 2.6, 3.2, 5.2,
            6.6, 12, 16.8, 15.3, 15.2, 14.2, 10.7, 7.1, 6.4, 1.8, -0.9, -1.6, 1.9, 4.9, 2, -2, 2.5, 2.5]

fig, ax = plt.subplots()
ax.set_box_aspect(1)
ax.plot(f_outer, tf_outer, color='k')
ax.set_xscale('log')
ax.xaxis.set_major_formatter(ticker.ScalarFormatter())
ax.xaxis.set_minor_formatter(ticker.NullFormatter())
ax.set_ylim(-5, 20)
ax.set_xlim(20, 20000)
ax.set_xlabel('Frequency /Hz')
ax.set_ylabel('Level at eardrum minus free-field level /dB')
plt.tight_layout()
plt.savefig('ear_char_outer.pdf')

f_middle = [20, 25, 31.5, 40, 50, 63, 80, 100, 125, 160, 200, 250, 315, 400, 500, 630, 750,
            800, 1000, 1250, 1500, 1600, 2000, 2500, 3000, 3150, 4000, 5000, 6000, 6300, 8000,
            9000, 10000, 11200, 12500, 14000, 15000, 16000, 18000, 20000]
tf_middle = [39.6, 32, 25.85, 21.4, 18.5, 15.9, 14.1, 12.4, 11, 9.6, 8.3, 7.4, 6.2, 4.8,
             3.8, 3.3, 2.9, 2.6, 2.6, 3.2, 4.5, 5.5, 8.5, 10.4, 7.3, 7, 6.6, 7, 9.2, 10.2, 12.2,
             10.8, 10.1, 12.7, 15, 18.2, 23.8, 32.3, 45.5, 50]

fig, ax = plt.subplots()
ax.set_box_aspect(1)
ax.plot(f_middle, tf_middle, color='k')
ax.set_xscale('log')
ax.xaxis.set_major_formatter(ticker.ScalarFormatter())
ax.xaxis.set_minor_formatter(ticker.NullFormatter())
ax.set_ylim(0, 40)
ax.set_xlim(20, 20000)
ax.set_xlabel('Frequency /Hz')
ax.set_ylabel('Middle ear effective attenuation /dB')
plt.tight_layout()
plt.savefig('ear_char_middle.pdf')

f_ref = [50, 63, 80, 100, 125, 160, 200,
         250, 315, 400, 500, 630, 750, 800, 1000]
t_q = [28.18, 23.9, 19.2, 15.68, 12.67, 10.09, 8.08,
       6.3, 5.3, 4.5, 3.73, 3.73, 3.73, 3.73, 3.73]

fig, ax = plt.subplots()
ax.set_box_aspect(1)
ax.plot(f_ref, t_q, color='k')
ax.set_xscale('log')
ax.set_xticks([50, 100, 200, 500, 1000])
ax.xaxis.set_major_formatter(ticker.ScalarFormatter())
ax.xaxis.set_minor_formatter(ticker.NullFormatter())
ax.set_xlim(50, 1000)
ax.set_ylim(0, 30)
ax.set_xlabel('Frequency /Hz')
ax.set_ylabel('Excitation level at threshold /dB')
plt.tight_layout()
plt.savefig('ear_char_threshold.pdf')
