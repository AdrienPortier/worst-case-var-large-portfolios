"""Heterogeneous portfolio: half of the risks of type 1 (example of the article, index 3/2), half of type 2 (index 9/5).
Convolution bound against the rearrangement algorithm.   python heterogeneous.py"""
import time, numpy as np
from multiprocessing import Pool
from scipy.optimize import minimize
from scipy.special import hyp2f1
from scipy.stats import gamma
SH = 100.
class Tail:
    """mixture of an exponential distribution (mean 1/2), gamma distributions (shape 100) and a log-logistic distribution"""
    def __init__(s, w0, gammas, w3, th, sc):
        s.p = (w0, gammas, w3, th, sc); s.mean = w0/2+sum(w*m for w, m in gammas)+w3*sc*np.pi/th/np.sin(np.pi/th)
        s.x = np.concatenate([np.linspace(0, 30, 600001), np.geomspace(30, 1e13, 300001)[1:]]); s.g = s.sf(s.x); s.lu = -np.log(s.g[1:]); s.lx = np.log(s.x[1:])
    def sf(s, x): w0, gs, w3, th, sc = s.p; return w0*np.exp(-2*x)+sum(w*gamma.sf(x, SH, scale=m/SH) for w, m in gs)+w3/(1+(x/sc)**th)
    def stop(s, x):
        w0, gs, w3, th, sc = s.p; y = np.maximum(np.asarray(x, float), 1e-12); z = (sc/y)**th
        return w0*np.exp(-2*x)/2+sum(w*(m*gamma.sf(x, SH+1, scale=m/SH)-x*gamma.sf(x, SH, scale=m/SH)) for w, m in gs)+w3*y*z/(th-1)*hyp2f1(1, 1-1/th, 2-1/th, -z)
    def qs(s, u): return np.exp(np.interp(-np.log(u), s.lu, s.lx))
    def q(s, v): return np.where(np.asarray(v) <= 0, 0., s.qs(np.clip(1-np.asarray(v, float), 1e-17, 1)))
    def top(s, u): u = np.clip(u, 1e-17, 1); x = s.qs(u); return x*u+s.stop(x)
A = Tail(.1, [(.6, 3.), (.15, 8.)], .15, 1.5, 3.); B = Tail(.1, [(.7, 5.)], .2, 1.8, 4.)
def bound(k):
    def f(p):
        a, b = np.exp(p); s = k*(a+b)
        if s >= .9: return 1e9
        return k*sum(T.top(1-s+c)-T.top(c) for T, c in ((A, a), (B, b)))/(1-s)
    r = min((minimize(f, np.log([x/k, y/k]), method='Nelder-Mead', options=dict(xatol=1e-9, fatol=1e-12, maxiter=4000)) for x in (1e-3, 1e-2, .1) for y in (1e-3, 1e-2, .1)), key=lambda r: r.fun)
    return r.fun, np.exp(r.x)
def rearrange(a, it=60, limit=45.):
    k, N = a; rng = np.random.default_rng(0); q = [A.q(np.arange(N)/N)]*k+[B.q(np.arange(N)/N)]*k; X = np.array([rng.permutation(z) for z in q]).T; old = -1; t0 = time.time()
    for _ in range(it):
        S = X.sum(1)
        for j in range(2*k): o = S-X[:, j]; r = np.empty(N, int); r[np.argsort(o)] = np.arange(N); X[:, j] = q[j][N-1-r]; S = o+X[:, j]
        m = X.sum(1).min()
        if m-old < 1e-5*k or time.time()-t0 > limit: break
        old = m
    return m
if __name__ == '__main__':
    ks = [1, 2, 3, 4, 5, 10, 15, 25]; es = (A.mean+B.mean)/2; print('expected shortfall per risk %.4f' % es)
    with Pool(8) as p: R = p.map(rearrange, [(k, 100000) for k in ks], chunksize=1)
    for k, r in zip(ks, R):
        f, b = bound(k); print('n=%3d bound/n %.4f  rearrangement/n %.4f  gap %.2e  n*beta1 %.2e n*beta2 %.2e  ratio b1/b2 %.2f' % (2*k, f/2/k, r/2/k, 1-r/f, 2*k*b[0], 2*k*b[1], b[0]/b[1]), flush=True)
    print('bound only', [(2*k, round(bound(k)[0]/2/k, 4)) for k in (50, 100, 250, 500)])
