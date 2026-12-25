"""Block rearrangement algorithm for the figure of the article: markers for a small number of identical risks.

The plain algorithm rearranges one column against the sum of the others and can stop at a local optimum.
Here a random block of columns is moved as a whole, so that its sum and the sum of the other columns are oppositely ordered.
Run: python block_rearrange.py [n] [number of grid points]     (prints the bound, the value found, and the relative gap)"""
import sys
import numpy as np
from check_var import Q, bound


def blocks(n, N=80000, steps=3000, seed=0):
    rng = np.random.default_rng(seed)
    q = Q(np.arange(N) / N)
    X = np.array([rng.permutation(q) for _ in range(n)]).T
    best, idle = -np.inf, 0
    for _ in range(steps):
        s = rng.random(n) < .5
        if s.all() or not s.any():
            continue
        a, b = X[:, s].sum(1), X[:, ~s].sum(1)
        i, j = np.argsort(a), np.argsort(-b)
        X = np.concatenate([X[i][:, s], X[j][:, ~s]], 1)
        m = X.sum(1).min()
        idle = idle + 1 if m - best < 1e-7 * n else 0
        best = max(best, m)
        if idle > 60:
            break
    return best


if __name__ == '__main__':
    sizes = [int(sys.argv[1])] if len(sys.argv) > 1 else [2, 3, 4, 5, 6, 10]
    N = int(sys.argv[2]) if len(sys.argv) > 2 else 80000
    for n in sizes:
        B, R = bound(n)[0] / n, max(blocks(n, N, seed=s) for s in range(2)) / n
        print('n = %d   bound %.4f   found %.4f   relative gap %.1e' % (n, B, R, 1 - R / B), flush=True)
