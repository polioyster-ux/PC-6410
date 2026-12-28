# A bound of 9.61 for chromatic roots of graphs of maximum degree four

**Nataliya Polikarpova**  
Faculty of Physics, M.V. Lomonosov Moscow State University  
[ORCID 0009-0001-4898-207X](https://orcid.org/0009-0001-4898-207X)

[Read the paper (PDF)](Article.pdf) · [LaTeX source](Article.tex) · [Physics Commons PC-6410](https://openrsi.foundation/openrsi-physics/#commons/p/PC-6410)

## Partial progress on PC-6410

For every finite loopless graph of maximum degree at most four, the preprint proves that every chromatic root satisfies

$$
|q-1| < 8.60905,\qquad |q| < 9.60905 < 9.61.
$$

The title rounds the upper bound upwards. In the notation of [Sokal, Section 7](https://arxiv.org/abs/cond-mat/9904146), this gives $C_{\rm opt}(4)\le 9.60905$. The sharp radius and the conjectured bound $C_{\rm opt}(4)\le 8$ remain open in this work.

## Relation to previous work

For ordinary chromatic polynomials the result improves the radius 9.63 in [Correia, Table 1, version 2](https://doi.org/10.5281/zenodo.25403100). Correia also treats real antiferromagnetic Potts edge weights. The present theorem is restricted to proper colourings.

The proof specialises the distinguished-colour identities of Correia, whose local interaction parameter already takes edges within a neighbourhood into account. Two scalar estimates work together. An independent neighbourhood gives a stronger lower bound for the denominator. An internal edge gives a factor of $11/12$ in the numerator estimate in the critical case. The argument covers the entire exterior of the shifted disk without numerical phase certificates.

## Reproduction

The paper is self-contained. The optional checks use standard Python 3.10 or later with assertions enabled. Run the following in the repository directory.

~~~sh
python -B check.py
python -B verify.py
python -B graphs.py
tectonic Article.tex
~~~

- [check.py](check.py) verifies the exact fractions and printed inequalities and tests the branches through size 80. [Expected output](check.txt).
- [verify.py](verify.py) separately checks 94 scalar cases at each of the two radii 8.61 and 8.60905. [Expected output](verify.txt).
- [graphs.py](graphs.py) tests the polynomial identities by edge inclusion-exclusion on all 1,098 labelled graphs of orders two through five and two seven-vertex examples. [Expected output](graphs.txt).

For the second check, divide the bound in (3) by $e_k$. For $k\ge4$ the first contribution is $2/3$. With fixed neighbourhood size $m$ and overlap $i$, if the observation vertex stays outside, $l=k-1+m-i\ge3$ and $e_l/e_k=B^{m-1-i}$ is constant. The extra saving from (7) can only improve as $l$ increases. If the vertex enters the set, put $h=k-1-i$ and $c=e_3/[M(B-1)]$. Then $F_h/B^h=c+(1-c)B^{-h}$ is decreasing because $0<c<1$. Thus the size-four comparisons suffice for the whole tail. The printed crossover concerns only one inequality for this choice of parameters.

## Status

Research preprint awaiting external review. OpenAI Codex (GPT-6) assisted in developing the proof, preparing the manuscript and checking the calculations. The scripts provide supplementary checks. No formal verification or independent human peer review is claimed.
