"""Values for the figure of the article.   python figure.py  (prints the TikZ code)"""
import sys
from check_var import bound, rearrange, MEAN
nb = [2, 3, 4, 5, 6, 7, 8, 10, 12, 15, 20, 30, 40, 50, 70, 100, 150, 200, 300, 500, 700, 1000]; nr = [2, 3, 4, 5, 6, 7, 8, 10, 15, 20, 30, 50, 100]
B = {n: bound(n)[0]/n for n in nb}; R = {n: rearrange(n, 100000)/n for n in nr}
print([(n, round(B[n], 4), round(R[n], 4), round(1-R[n]/B[n], 5)) for n in nr], 'ES', MEAN, 'n=1000', B[1000], file=sys.stderr)
P = lambda d: ' '.join('(%d,%.4f)' % z for z in d.items())
print(r"""\begin{tikzpicture}
\begin{axis}[illustration, width=12.5cm, height=7cm, xlabel={number $n$ of risks}, ylabel={value per risk}, xmode=log, xmin=1.8, xmax=1100, ymin=2.9, ymax=4.25, legend style={at={(0.98,0.05)}, anchor=south east, fill=white}]
\addplot[reference] coordinates {(1.8,%.4f) (1100,%.4f)};
\addplot[seriesone, series] coordinates {%s};
\addplot[seriestwo, only marks, mark=*, mark size=1.9pt] coordinates {%s};
\legend{Expected Shortfall, right-hand side of~\eqref{eq:main}, best dependence found numerically}
\end{axis}
\end{tikzpicture}""" % (MEAN, MEAN, P(B), P(R)))
