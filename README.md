# Sharpness of the Worst-Case Value-at-Risk Bound for Large Portfolios without Monotone Densities

**Adrien Portier**

[![Paper PDF](https://img.shields.io/badge/Paper-PDF-b31b1b.svg)](paper/worst-case-var-large-portfolios.pdf)
[![License: Apache-2.0](https://img.shields.io/badge/License-Apache--2.0-blue.svg)](LICENSE)

The distributions of the single risks of a portfolio can often be estimated, but their dependence much less. The largest Value-at-Risk of the sum over all dependence structures is then a standard measure of model uncertainty. Blanchet, Lam, Liu, and Wang (2025) gave an explicit upper bound for it, the convolution bound, and proved that it is attained when the densities in the tails are decreasing. Tails of real portfolios need not be decreasing: a catastrophe risk with a typical claim size has a peak. The [manuscript](paper/worst-case-var-large-portfolios.pdf) shows that for large portfolios the bound is attained without any condition on the shape of the densities. This repository contains the [LaTeX source](paper/worst-case-var-large-portfolios.tex) and the scripts that check the construction and compute the figure.

## Results

**Large portfolios (Theorem 1.1).** Suppose that the density of each risk is bounded below directly above its Value-at-Risk, that the tails have a uniformly small mean far out, and that their densities decay faster than $x^{-2}$ in a uniform way. If the risks have different distributions, their hazard rates must also be bounded far out. Between these two regions the distributions are arbitrary: several modes, gaps, and atoms are allowed. Then there is a number $N$, which depends only on the constants of these conditions, such that for $n\ge N$

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/eq-worst-var-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/eq-worst-var-light.svg">
    <img alt="Worst-case Value-at-Risk formula for large portfolios" src="assets/eq-worst-var-light.svg">
  </picture>
</p>

where $f$ is the explicit function of the convolution bound and the maximum runs over all dependence structures with the given marginal distributions. For identical distributions this is the formula of Wang, Peng, and Yang (2013), which they proved for decreasing densities.

**Bounded risks (Theorem 1.2).** Suppose that the excess of each risk over its Value-at-Risk lies in $[0,R]$ and has at least the density $q/H$ on some interval of length $H$. Then for

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/eq-bounded-n-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/eq-bounded-n-light.svg">
    <img alt="Explicit threshold on the portfolio size for bounded risks" src="assets/eq-bounded-n-light.svg">
  </picture>
</p>

the worst Value-at-Risk is the sum of the Expected Shortfalls, the largest value that is possible at all.

The lower bound on the density just above the Value-at-Risk cannot be dropped: with a gap there, the manuscript shows that the bound is not attained for large $n$.

![Structure of the proofs (Figure 2 of the manuscript)](assets/proof-structure.png)

The proof constructs a dependence that attains the bound. On one part of the tail a single risk is very large and the others stay close to their Values-at-Risk. On the rest of the tail the excesses must have a constant sum, although one of them can be of the order $n$. If one excess exceeds $\delta n$, the others compensate the difference. The remaining distributions are concentrated on an interval of length $\delta n$, and a lemma on joint mixability, linear in this length, gives the constant sum.

## Illustration

This figure complements the manuscript. It shows computed values and is not used in the proofs.

![Worst Value-at-Risk per risk as a function of the number of risks](assets/worst-var-per-risk.png)

> Figure 1 of the manuscript, for identical risks and $a_i=0$. The tail excess is a mixture of an exponential distribution, two sharply peaked gamma distributions with means $3$ and $8$, and a Pareto-type distribution with infinite variance. The curve is the worst Value-at-Risk per risk given by Theorem 1.1, and the dots are the best dependence found by the rearrangement algorithm of Embrechts, Puccetti, and Rüschendorf. For $4$ and $5$ risks the dots stay below the curve, by $0.5\%$ and $1.2\%$. From $6$ to $100$ risks the gap is at most $0.06\%$, and it shrinks with a finer grid. The sum of the Expected Shortfalls (dashed) is a poor approximation for a few risks: it is $9\%$ too large for $6$ risks and still $2\%$ too large for $100$.

## Reproduce the checks

| Script | What it does |
| :--- | :--- |
| [`check_var.py`](verification/check_var.py) | Checks the densities and the coupling used in the proof for random distributions, and compares the bound with the rearrangement algorithm. |
| [`make_figure.py`](verification/make_figure.py) | Computes the values of Figure 1 and prints their TikZ code. |

```sh
cd verification
python -m pip install -r requirements.txt
python check_var.py
python make_figure.py
```

The checks run in about fifteen seconds.

## Build the manuscript

```sh
cd paper
latexmk -pdf worst-case-var-large-portfolios.tex
```

## Citation

```bibtex
@misc{portier2026worstvar,
  title  = {Sharpness of the Worst-Case Value-at-Risk Bound for Large Portfolios without Monotone Densities},
  author = {Portier, Adrien},
  year   = {2026},
  note   = {Preprint}
}
```
