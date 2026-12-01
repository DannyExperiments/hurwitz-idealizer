# The coefficientwise idealizer of Hurwitz-stable polynomials

[![Exact diagnostic](https://github.com/DannyExperiments/hurwitz-idealizer/actions/workflows/diagnostics.yml/badge.svg)](https://github.com/DannyExperiments/hurwitz-idealizer/actions/workflows/diagnostics.yml) [![Partial Lean verification](https://github.com/DannyExperiments/hurwitz-idealizer/actions/workflows/lean.yml/badge.svg)](https://github.com/DannyExperiments/hurwitz-idealizer/actions/workflows/lean.yml) [![PDF build](https://github.com/DannyExperiments/hurwitz-idealizer/actions/workflows/pdf.yml/badge.svg)](https://github.com/DannyExperiments/hurwitz-idealizer/actions/workflows/pdf.yml) [![Repository verification](https://github.com/DannyExperiments/hurwitz-idealizer/actions/workflows/verify.yml/badge.svg)](https://github.com/DannyExperiments/hurwitz-idealizer/actions/workflows/verify.yml) [![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24722048-blue)](https://doi.org/10.5281/zenodo.24722048)

For every degree bound $n$, a positive coefficient vector preserves strict Hurwitz stability in all degrees at most $n$ exactly when it passes Kudra’s shifted quasi-stability tests. Thus $X_n=Y_n$ in Conjecture 1.

[Full manuscript](paper/main.pdf) · [Q4566 proof](proof/Q4566.md) · [The quasi-stable exact-degree question](proof/EXACT-DEGREE.md) · [Original source](https://arxiv.org/abs/2605.07628) · [Literature for Q4566](audits/LITERATURE.md)

The companion’s counterexample concerns the literal exact-degree definition of quasi-stable multipliers in Conjecture 2. The headline theorem establishes Conjecture 1.

## Explore the worked example

![Two shifts meet at each pole](figures/guide.gif)

The rows correspond to three adjacent parity shifts. For an even-part root, the first and third rows form the two pieces of the output even polynomial. The middle row comes from the output odd polynomial.

[Open the offline interactive guide](figures/guide.html)

## Verification

The Lean scope is the polynomial coefficient identity joining the two adjacent shifts. [Replay instructions](REPRODUCIBILITY.md) · [Internal mathematical review](audits/REFEREE.md) · [AI assistance](AI_DISCLOSURE.md)
