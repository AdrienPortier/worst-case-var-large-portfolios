"""Checks for the article on the worst-case Value-at-Risk of large portfolios.   python check_var.py"""
import time, numpy as np
from scipy.stats import gamma
from scipy.special import hyp2f1

# ---------- tail distribution of the example ----------
# 0.1 Exp(mean 1/2) + 0.6 Gamma(mean 3, shape 100) + 0.15 Gamma(mean 8, shape 100) + 0.15 log-logistic(shape 1.5, scale 3)
W, SH, P1, P2, TH, SC = (.1, .6, .15, .15), 100., 3., 8., 1.5, 3.
G = lambda x, m: gamma.sf(x, SH, scale=m/SH)
S = lambda x, m: m*gamma.sf(x, SH+1, scale=m/SH)-x*G(x, m)           # E(X-x)_+ for the gamma distribution
def heavy(x):                                                         # E(X-x)_+ for the log-logistic distribution
    x = np.maximum(np.asarray(x, float), 1e-12); z = (SC/x)**TH; return x*z/(TH-1)*hyp2f1(1, 1-1/TH, 2-1/TH, -z)
sf = lambda x: W[0]*np.exp(-2*x)+W[1]*G(x, P1)+W[2]*G(x, P2)+W[3]/(1+(x/SC)**TH)
stop = lambda x: W[0]*np.exp(-2*x)/2+W[1]*S(x, P1)+W[2]*S(x, P2)+W[3]*heavy(x)
MEAN = W[0]/2+W[1]*P1+W[2]*P2+W[3]*SC*np.pi/TH/np.sin(np.pi/TH)
GX = np.concatenate([np.linspace(0, 30, 600001), np.geomspace(30, 1e13, 300001)[1:]]); GS = sf(GX)
QS = lambda u: np.exp(np.interp(-np.log(u), -np.log(GS[1:]), np.log(GX[1:])))      # quantile as a function of u = 1-v
def Q(v): return np.where(np.asarray(v) <= 0, 0., QS(np.clip(1-np.asarray(v, float), 1e-17, 1)))
def top(u): x = QS(u); return x*u+stop(x)          # integral of Q over (1-u, 1)
def I(v): return MEAN-top(np.clip(1-np.asarray(v, float), 1e-17, 1))
def bound(n):
    """convolution bound for n identical risks, minimized over beta"""
    b = np.geomspace(1e-9, .999/n, 40001); f = n*(MEAN-top(b)-I((n-1)*b))/(1-n*b); k = f.argmin(); return f[k], b[k]

def rearrange(n, N=20000, it=40, seed=0, limit=20.):
    """rearrangement algorithm: lower estimate of the largest essential infimum of the sum (values at the lower ends of the cells)"""
    rng = np.random.default_rng(seed); q = Q(np.arange(N)/N); X = np.array([rng.permutation(q) for _ in range(n)]).T; old = -1; t0 = time.time()
    for _ in range(it):
        T = X.sum(1)
        for j in range(n): o = T-X[:, j]; r = np.empty(N, int); r[np.argsort(o)] = np.arange(N); X[:, j] = q[N-1-r]; T = o+X[:, j]
        m = X.sum(1).min()
        if m-old < 1e-5*n or time.time()-t0 > limit: break
        old = m
    return m

# ---------- the two lemmas ----------
def coupling_range(k, rng):
    """antithetic coupling of k random discrete distributions on [0,1]: length of the range of the sum"""
    S = np.zeros(1); N = 4000; S = np.sort(np.zeros(N))
    for _ in range(k):
        a = rng.beta(*np.exp(rng.normal(size=2)*1.2), size=N); a = np.where(rng.random(N) < rng.random()/2, rng.random(), a)
        S = np.sort(S)[::-1]+np.sort(a)
    return S.max()-S.min()

if __name__ == '__main__':
    rng = np.random.default_rng(1)
    print('Lemma 2.1: largest range of the sum for 300 random couplings: %.4f (bound 1)' % max(coupling_range(rng.integers(2, 12), rng) for _ in range(300)))
    H = 1.; x = np.linspace(0, H, 100001)
    for t in (-H/12, 0, H/12):
        d = (1.5-x/H)/H+t*12/H**3*(x-H/2); tr = lambda y: ((y[1:]+y[:-1])/2*np.diff(x)).sum()
        print('density with parameter %+.4f: mass %.6f, mean %.6f (expected %.6f), minimum %.4f, nonincreasing %s' % (t, tr(d), tr(x*d), 5*H/12+t, d.min(), bool((np.diff(d) <= 1e-12).all())))
    print('mean of the tail distribution (expected shortfall):', MEAN)
    for n in (2, 3, 4, 5, 6, 8, 10, 15, 20, 30, 50):
        f, b = bound(n); r, r2 = rearrange(n, 20000), rearrange(n, 100000); print('n = %2d: bound/n %.4f, rearrangement/n %.4f and %.4f (grids of 20000 and 100000 points), n*beta %.2e' % (n, f/n, r/n, r2/n, n*b), flush=True)
