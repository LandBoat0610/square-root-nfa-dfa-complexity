# The exact NFA-to-DFA trade-off for square root

**Zhou Xinyi**  
Nanjing University

[![Preprint](https://img.shields.io/badge/Status-Preprint-blue)](https://zenodo.org/)

## Overview

This repository contains the manuscript and supplementary verification code for the study of the worst-case deterministic state complexity of the square-root operation on regular languages.

Given an \(n\)-state nondeterministic finite automaton (NFA) recognizing a language \(L\), the square root is defined as

\[
\sqrt{L}=\{w\in\Sigma^*:ww\in L\}.
\]

We determine the maximum number of states required by a minimal complete DFA recognizing \(\sqrt L\), assuming that the input NFA has a single initial state and that the alphabet may grow with \(n\).

## Main Results

The paper establishes an exact finite-sum formula for the worst-case NFA-to-DFA state complexity of the square-root operation.

The main contributions include:

1. **Canonical representation of transition relations.** We classify prefix relations according to their behavior under all continuations and show that suffix relations with at most two transitions suffice to distinguish distinct canonical representatives.

2. **Exact state complexity.** We derive an exact formula for the maximum number of distinguishable relations for every choice of the final-state set.

3. **Improvement over the previous lower bound.** The lower bound of Hospodár, Jirásek, Jirásková and Šebej is exact for \(n\leq 5\), but is strictly suboptimal for every \(n\geq 6\).

4. **The first counterexample.** At \(n=6\), the maximum is
   \[
   36\,749\,775\,706,
   \]
   exceeding the previous lower bound by
   \[
   546\,687\,875.
   \]

5. **Asymptotic analysis.** We characterize the optimal number of final states for all sufficiently large \(n\) and determine the leading term of the relative gap from \(2^{n^2}\).

6. **Alphabet-size restrictions.** We further investigate the state complexity when the alphabet is restricted.

## Repository Contents

| File | Description |
|---|---|
| `Square_Root_Tradeoff_v1.pdf` | Complete manuscript |
| `Square_Root_Tradeoff_v1.tex` | LaTeX source |
| `Verify_Square_Root.py` | Supplementary exact-integer and finite exhaustive checks |

## Verification

The verification script requires Python 3.10 or newer and uses only the Python standard library.

Run:

```bash
python Verify_Square_Root.py
```

The script performs finite exhaustive checks and exact-integer comparisons over the ranges documented in the source code.

These computations are supplementary checks only. They do not replace the mathematical proofs and do not verify the asymptotic arguments or the external prime-density theorem used in the alphabet-size section.

## References

- M. Hospodár, J. Jirásek, G. Jirásková and J. Šebej, *Operational complexity: NFA-to-DFA trade-off*, Information and Computation, 307 (2025), 105369.
- P. Caron, E. Hamel-De Le Court, J.-G. Luque and B. Patrou, *New tools for state complexity*, Discrete Mathematics & Theoretical Computer Science, 22(1), 2020.
- S. Onishchenko, *Nondeterministic state complexity of square root*, 2026.

## Manuscript Status

This work is a research preprint and has not been peer reviewed or accepted for publication.

## Citation

A persistent DOI and the recommended citation will be added after the Zenodo record is published.
