"""Figure of the README: what the worst case over dependence structures is, and which tail shapes are covered.

Usage: python concept_figure.py [output folder]   (default: ../assets)
"""
import os, sys
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

plt.rcParams.update({'font.family': 'serif', 'font.size': 13, 'text.usetex': True,
                     'text.latex.preamble': r'\usepackage[T1]{fontenc}\usepackage{lmodern,amsmath}'})
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets')
INK, GREY, BLUE, ORANGE = '#1f2328', '#6e7781', '#1f6feb', '#bc4c00'
A = 0.9

fig = plt.figure(figsize=(10.6, 9.4))
axes = [fig.add_axes([0.08, 0.535, 0.36, 0.37]), fig.add_axes([0.58, 0.535, 0.36, 0.37]), fig.add_axes([0.09, 0.07, 0.87, 0.35])]
u = np.linspace(0, 1, 400)
for k, ax in enumerate(axes[:2]):
    ax.add_patch(Rectangle((A, 0), 1 - A, 1, facecolor=BLUE, alpha=0.10, lw=0))
    ax.text(A + 0.05, 0.45, r'tail of $X_1$ ($10\%$)', fontsize=12, color=BLUE, rotation=90, ha='center', va='center')
    if k == 0:
        ax.plot(u, u, color=INK, lw=2.2)
        ax.text(0.58, 0.40, r'$X_2=X_1$', fontsize=13)
        ax.set_title('(a) Comonotone: the risks rise together\n' + r'$\mathrm{VaR}_{0.9}(X_1+X_2)=1.8$', loc='left', fontsize=13.5)
    else:
        b, t = u[u <= A], u[u >= A]
        ax.plot(b, A - b, color=GREY, lw=2.2)
        ax.plot(t, 1 + A - t, color=INK, lw=3.2)
        ax.annotate(r'$X_1+X_2=1.9$', (0.95, 0.95), (0.30, 0.78), fontsize=13, arrowprops=dict(arrowstyle='->', color=INK, lw=0.9))
        ax.text(0.04, 0.38, r'$X_1+X_2=0.9$', fontsize=13, color=GREY)
        ax.set_title('(b) Worst case: the tail scenarios add up\n' + r'to a constant, $\mathrm{VaR}_{0.9}(X_1+X_2)=1.9$', loc='left', fontsize=13.5)
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.set_aspect('equal')
    ax.set_xlabel(r'$X_1$'); ax.set_ylabel(r'$X_2$')
    ax.set_xticks([0, 0.5, A, 1]); ax.set_yticks([0, 0.5, 1])

ax = axes[2]
y = np.linspace(0, 8, 800)
dec = np.exp(-y)
peak = 0.35 * np.exp(-y) + 0.65 * np.exp(-(y - 4) ** 2 / (2 * 0.6 ** 2)) / (0.6 * np.sqrt(2 * np.pi))
gap = np.where(y < 1.2, 0, 0.65 * np.exp(-(y - 4) ** 2 / (2 * 0.6 ** 2)) / (0.6 * np.sqrt(2 * np.pi)) + 0.35 * np.exp(-(y - 1.2)) * (y >= 1.2))
ax.plot(y, dec, color=INK, lw=2.0, label='decreasing: known before (Wang, Peng, and Yang 2013;\nBlanchet, Lam, Liu, and Wang 2025)')
ax.plot(y, peak, color=BLUE, lw=2.0, ls='--', label='with a peak (typical claim size): this paper,\nfor every large portfolio')
ax.plot(y, gap, color=ORANGE, lw=1.6, ls=(0, (1, 1.4)), label='with a gap just above the VaR: excluded,\nthe bound can fail')
ax.set_xlim(0, 8); ax.set_ylim(0, 1.05)
ax.set_xlabel(r'excess of a risk over its $\mathrm{VaR}_\alpha$'); ax.set_ylabel('density of the excess')
ax.spines[['top', 'right']].set_visible(False)
ax.legend(loc='upper right', frameon=False, fontsize=12, handlelength=2.6)
ax.set_title('(c) Shapes of the tail densities', loc='left', fontsize=13.5)
fig.savefig(os.path.join(OUT, 'worst-case-dependence.png'), dpi=150, facecolor='white')
print('wrote', os.path.join(OUT, 'worst-case-dependence.png'))
