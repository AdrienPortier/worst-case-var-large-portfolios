# Sharpness of the Worst-Case Value-at-Risk Bound for Large Portfolios without Monotone Densities

**Adrien Portier** · Master's student in Actuarial Science, UCLouvain, Belgium

[![Paper PDF](https://img.shields.io/badge/Paper-PDF-b31b1b.svg)](paper/worst-case-var-large-portfolios.pdf)
[![Hexagon](https://img.shields.io/badge/Hexagon-2701.00750v1-0d7a72.svg)](https://hexagonmath.org/2701.00750v1)
[![Zenodo](https://zenodo.org/badge/DOI/10.5281/zenodo.25870576.svg)](https://doi.org/10.5281/zenodo.25870576)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0008--5975--0419-A6CE39.svg)](https://orcid.org/0009-0008-5975-0419)
[![Code license: Apache-2.0](https://img.shields.io/badge/Code-Apache--2.0-blue.svg)](LICENSE)
[![Paper license: CC BY 4.0](https://img.shields.io/badge/Paper_license-CC_BY_4.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)

The distributions of the single risks of a portfolio can often be estimated, but their dependence much less. The largest Value-at-Risk of the sum over all dependence structures is then a standard measure of model uncertainty. Blanchet, Lam, Liu, and Wang (2025) gave an explicit upper bound for it, the convolution bound, and proved that it is attained when the densities in the tails are decreasing. Tails of real portfolios need not be decreasing: a catastrophe risk with a typical claim size has a peak. The [manuscript](paper/worst-case-var-large-portfolios.pdf) shows that for large portfolios the bound is attained without any condition on the shape of the densities. This repository contains the [LaTeX source](paper/worst-case-var-large-portfolios.tex) and the scripts that check the construction and compute the figure.

## The question in one picture

An insurer or a bank holds $n$ risks $X_1,\dots,X_n$, for instance the yearly losses of $n$ lines of business. The Value-at-Risk at level $\alpha$, written $\mathrm{VaR}_\alpha$, is the loss that is exceeded with probability at most $1-\alpha$; the European insurance rules (Solvency II) use $\alpha=0.995$. The distribution of each risk can be estimated from its own loss history. How the risks move together in bad years can hardly be estimated, because such years are rare. A prudent capital requirement therefore takes the largest Value-at-Risk of the total $X_1+\dots+X_n$ over all joint distributions that have the given individual distributions.

Panels (a) and (b) below show this for two risks, each uniformly distributed on $[0,1]$, at $\alpha=0.9$. If the two risks move together, the total is $2X_1$ and its Value-at-Risk is $1.8$. A different dependence pairs the bad scenarios of one risk with moderately bad scenarios of the other, so that in the worst $10\\%$ of scenarios the total is always $1.9$. The Value-at-Risk of the total is then $1.9$, the largest value possible. The general recipe follows the same idea: make the sum of the risks as constant as possible in the tail.

Blanchet, Lam, Liu, and Wang (2025) proved an explicit upper bound for the worst Value-at-Risk, valid for any individual distributions. It is the sum of the individual Values-at-Risk plus the minimum of an explicit function $f$ of the tail quantile functions (definition (1.1) of the manuscript). It was known to be attained for monotone tail densities, for two risks, and in some structured cases. Panel (c) shows the shapes covered here.

![Worst-case dependence for two uniform risks, and the shapes of tail densities covered by the theorem](assets/worst-case-dependence.png)

> Made for this page. (a) Two risks uniform on $[0,1]$ that are equal: the Value-at-Risk at level $0.9$ of their sum is $1.8$. (b) The same two risks coupled so that their sum is $1.9$ on the worst $10\\%$ of scenarios (thick segment) and $0.9$ otherwise (thin segment): the Value-at-Risk of the sum is $1.9$. (c) Three illustrative densities of the excess of a risk over its own Value-at-Risk, not taken from data. The bound was known to be attained for the decreasing one. The theorem below covers the one with a peak for every large portfolio. The one with a gap just above the Value-at-Risk violates the main assumption, and for such tails the bound can fail.

## Results

**Large portfolios (Theorem 1.1).** Suppose that the density of each risk is bounded below directly above its Value-at-Risk, that the tails have a uniformly small mean far out, and that their densities decay faster than $x^{-2}$ in a uniform way. Between these two regions the distributions are arbitrary: several modes, gaps, and atoms are allowed. The risks may all have different distributions, without any further condition, and their variances may be infinite. This covers, for instance, every portfolio of Pareto risks whose scale parameters and tail indices stay in compact subsets of $`]0,+\infty[`$ and $`]1,+\infty[`$. Then there is a number $N$, which depends only on the constants of these conditions, such that for $n\ge N$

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

the worst Value-at-Risk is the sum of the Expected Shortfalls, the largest value that is possible at all. That such a linear threshold exists is not new: Shmalo (2026) proved one for identical distributions, and Kulhia (2026) one for different distributions, both with a smaller threshold. The manuscript derives the statement from a lemma that the proof of Theorem 1.1 needs.

The number $N$ of Theorem 1.1 is far larger than real portfolios: for identical Pareto risks with tail index $2$, the proof needs about $3\cdot10^{12}$ risks. The theorem is therefore a result of existence. In the numerical examples below, equality already holds for every $n$ tested, up to the discretization error.

The lower bound on the density just above the Value-at-Risk cannot be dropped: with a gap there, the manuscript shows that the bound is not attained for large $n$.

**An example with three risks (Example 1.1).** For three exponential risks with mean $1$, the worst case is explicit. With the conditional probability $0.284$, one excess is larger than $2.36$ and the two others are smaller than $0.21$. Otherwise the three excesses have the constant sum $2.778$. The sum of the three expected excesses, $3$, is not reached.

![The worst dependence of three exponential risks](assets/three-exponential-risks.png)

> Figure 2 of the manuscript. Each row shows the levels of the excess of one risk. The orange part of one row is coupled with the light gray parts of the two other rows, and the white parts are coupled together.

![Structure of the proofs (Figure 3 of the manuscript)](assets/proof-structure.png)

The proof constructs a dependence that attains the bound. On one part of the tail a single risk is very large and the others stay close to their Values-at-Risk. On the rest of the tail the excesses must have a constant sum, although one of them can be of the order $n$. If one excess exceeds $\delta n$, the others compensate the difference. The remaining distributions are concentrated on an interval of length $\delta n$, and a lemma on joint mixability, linear in this length, gives the constant sum.

## Illustration

This figure complements the manuscript. It shows computed values and is not used in the proofs.

![Worst Value-at-Risk per risk as a function of the number of risks](assets/worst-var-per-risk.png)

> Figure 4 of the manuscript, for identical risks and $a_i=0$. The tail excess is a mixture of an exponential distribution, two sharply peaked gamma distributions with means $3$ and $8$, and a Pareto-type distribution with infinite variance. The curve is the worst Value-at-Risk per risk given by Theorem 1.1, and the dots are the best dependence found by the rearrangement algorithm of Embrechts, Puccetti, and Rüschendorf. The dots are lower bounds for the worst case. Their distance to the curve is at most $0.06\\%$ from $2$ to $100$ risks, and it shrinks with a finer grid. The numerical results are therefore compatible with equality for every number of risks shown, but they do not prove it. For up to $6$ risks and for $10$ risks, whole blocks of risks are rearranged, because the plain algorithm can stop at a local optimum. The sum of the Expected Shortfalls (dashed) is a poor approximation for a few risks: it is $9\\%$ too large for $6$ risks and still $2\\%$ too large for $100$.

**A heterogeneous example (Table 2 of the manuscript).** Half of the risks have the distribution of the figure, and the other half have a different one, with several modes and the tail index $9/5$. The rearrangement algorithm finds a dependence that reaches the bound up to the discretization error.

| *n* | Bound per risk | Best dependence found | Relative gap | Mean Expected Shortfall |
| ---: | ---: | ---: | ---: | ---: |
| 4 | 4.2076 | 4.2075 | 2.9 · 10<sup>−5</sup> | 4.5530 |
| 6 | 4.2864 | 4.2862 | 3.3 · 10<sup>−5</sup> | 4.5530 |
| 10 | 4.3603 | 4.3601 | 5.1 · 10<sup>−5</sup> | 4.5530 |
| 20 | 4.4277 | 4.4273 | 1.0 · 10<sup>−4</sup> | 4.5530 |
| 50 | 4.4808 | 4.4797 | 2.5 · 10<sup>−4</sup> | 4.5530 |

## Reproduce the results

| Script | What it does |
| :--- | :--- |
| [`check_var.py`](verification/check_var.py) | Checks the densities and the coupling used in the proof for random distributions, and compares the bound with the rearrangement algorithm. |
| [`make_figure.py`](verification/make_figure.py) | Computes the values of Figure 4 and prints their TikZ code. |
| [`make_figure_density.py`](verification/make_figure_density.py) | Computes the density in the left panel of Figure 4. |
| [`block_rearrange.py`](verification/block_rearrange.py) | Rearranges blocks of risks and computes the dots of Figure 4 for up to 6 risks and for 10 risks. |
| [`heterogeneous.py`](verification/heterogeneous.py) | Computes the table of the heterogeneous portfolio. |
| [`concept_figure.py`](verification/concept_figure.py) | Draws the figure of this page with Matplotlib and LaTeX. |

```sh
cd verification
python -m pip install -r requirements.txt
python check_var.py
python make_figure.py
python make_figure_density.py
python block_rearrange.py
python heterogeneous.py
python concept_figure.py
```

The checks run in about fifteen seconds; the block rearrangement takes a few minutes.

## Build the paper

```sh
cd paper
latexmk -pdf worst-case-var-large-portfolios.tex
```

## Use of AI

This paper was written with extensive help from Claude Opus (Anthropic), an AI tool. It assisted with the proofs, the programs and the text. The author directed the work and is responsible for its content. The author has checked and understood all parts of the paper. The paper has not been peer reviewed, and corrections are welcome as issues in this repository.

## Citation

```bibtex
@misc{portier2027worstvar,
  title  = {Sharpness of the Worst-Case {V}alue-at-{R}isk Bound for Large Portfolios without Monotone Densities},
  author = {Portier, Adrien},
  year   = {2027},
  note   = {Preprint, Hexagon 2701.00750v1},
  doi    = {10.5281/zenodo.25870576},
  url    = {https://hexagonmath.org/2701.00750v1}
}
```

## License

The paper is available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) and the code under the [Apache License 2.0](LICENSE).
