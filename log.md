# Research log for PC-6410

Retrospective summary prepared for the Physics Commons submission from the working manuscripts and verification records. This is not a session export. The numerical checks below are supplementary.

## Starting point and comparison

Studied the maximum-degree problem in [Sokal, Section 7](https://arxiv.org/abs/cond-mat/9904146) while investigating two-terminal chromatic responses. The initial recursion used a single nonnegative bound for every admissible forbidden set of a given size. It gave a disk of radius 8.779 about 1 for degree four. Its direct conversion to radius 9.779 about zero was weaker than the 9.63 in [Correia, Table 1](https://doi.org/10.5281/zenodo.25403100). The old scalar criterion could not close at 8.778. That obstruction applied to the majorants, not to the underlying identities.

## Refinement

Kept the ratio of avoidance quantities together when the observation vertex enters the forbidden set. For the other branch, separated independent neighbourhoods from those containing an edge. In the first case, a two-step estimate improves the denominator. In the second, the enlarged forbidden set inherits the edge, so selecting one endpoint in the next deletion allows a factor 11/12 in the numerator estimate. This gave 8.61 about 1.

## Rechecking the constants

Re-derived the unnormalised identities by inclusion-exclusion. Checked the induction order and reduced the scalar tests to four initial sizes using monotonicity of the normalised tail. The critical comparison changes sign near 8.609045430826. Recomputed all parameters at 8.60905. The exact positive margin is 450685274416121/78373543043314820000. The resulting radius about zero is 9.60905.

## Reproduction

Run in the repository root with Python 3.10 or later and Tectonic.

    python -B check.py
    python -B verify.py
    python -B graphs.py
    tectonic Article.tex

All three scripts passed. The repository includes their outputs. The graph checks cover 1,098 labelled graphs on two through five vertices and two seven-vertex examples. The proof in Article.tex covers arbitrary finite orders without enumeration. The work was developed with OpenAI Codex (GPT-6) and awaits external review.

