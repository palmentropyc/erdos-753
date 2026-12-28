# Notes on 753

## How the result was found
* First idea (k = 2): the minimum of ch(G)+ch(Gᶜ) is Θ(√n), by alternating joins and disjoint unions. Already public: submission xfkwhn (ToskElCalcetin, 26 Dec 2026, Lean). Dropped.
* That submission also has the version for k graphs, upper bound 128k²n^{1/k}, lower bound k n^{1/k}. This note closes the gap for k ≥ √(ln n) with a new lower bound.

## Tried without success
* k < √(ln n): the loss is e^{h}·Σ·ln n in the union bound, that is n^{1/k²} after the k-th root. A second round inside U does not help, because ch(G_j[U]) is not known to be smaller than ch(G_j).
* Constant 1/2 in Theorem 2: would need lists that are shared by blocks at every scale. For digit decompositions this works; for a general cover I found no common blocks. The Main Lemma alone stops at 1/4 (Section 7 of PROOF.md). With the average degree of the graphs of small choice number the constant becomes 0.26; more weights would give about 0.272 (numerical).
* Constant for k = 2: a dynamic programme over joins of two unequal pieces, with exact binomial tails, gives values between 5 and 6 for ch up to 160 and still growing. Numerical evidence only, not used and not claimed.

## Searches (28 Dec 2026, 01:25–01:55)
* mm.py 753: open for partials, 1 counted. status.py: solved (Alon 1992). ztitle.py 753: 20 records read, none printed as relevant. ghtree.py 753: only Lean copies of Alon's theorem and an editorial note.
* ghprior.sh 753, also with "sum of the choice numbers", "Nordhaus-Gaddum", "choice number decomposition": Lean versions of Alon's theorem (Jayyhk, plby, dumbjack, lefttosolve2), nothing on k graphs. ToskElCalcetin/erdos-lean has only the branch main; problems/Erdos753 has only ExactOrder.
* prior.py (DataCite): "Erdős Problem 753", "choice number of a graph and its complement", "Nordhaus-Gaddum list chromatic number", "decomposition of complete graph choice number sum", "covering complete graph list chromatic number", "choosability decomposition K_n" and others: nothing related. The OpenAlex half of prior.py failed every time (429, daily budget used up until 14:32 UTC).
* arXiv API: eleven queries with choice number / list chromatic number and complement, decomposition, covering, containers, Nordhaus-Gaddum, union: nothing related.
* Crossref: four queries, titles only.
* Web: four searches. Hit: S. Ferneyhough, Choice numbers for unions of graphs, M.Sc. thesis, Victoria 1996 (abstract: unions with a 2-choosable graph). Full text not read (the submission xfkwhn says the site is closed until 3 January 2027; not tried).
* research.luminaryoddities.org, graph theory listing: nothing on choice numbers of decompositions.

## Doubts
* The printed question is k = 2; this is a generalisation (minimum defined by Füredi et al. 2005).
* Gain over what follows quickly from known theorems: the full factor k for √(ln n) ≤ k ≤ ln n / ln ln n; the factor ln ln n for k from about ln n up to about ln² n / ln ln n; then it shrinks, and there is none for k ≥ ln² n, where Σ ≥ k is enough.
* It is a short argument by known methods. For one graph, Step 2 is essentially in Saxton and Thomason.
* Alon, Degrees and choice numbers (2000), was not opened; what is said about it comes from Saxton and Thomason, Section 2.1.

## Review before publication (28 Dec 2026)
An internal review by another AI agent rederived every step: verdict "correct", no earlier statement of the lower bounds found. Changes made after it:
* Theorem 1 (a) now covers k ≥ ε√(ln n) for every fixed ε, with constants that depend on ε. The proof is the same.
* Theorem 2 has the constant 0.26 (before: 1/4). The idea (graphs with small choice number have small average degree inside U; combine two thresholds) is the reviewer's. The proof in Section 4 was written again here with β = 0.46 and 0.8 and weights 0.46 and 0.061: for x ≥ 0.8 the inequality needs only the value at x = 0.8, because the difference is increasing, and that value is compared in integers.
* Section 7 said that it was not known whether a cover by (log₂ n)/2 graphs of choice number (log₂ n)/2 exists. It does not; corrected.
* Remark added in Section 1: chromatic number and average degree alone cannot give more than log² n / log log n.
* Wording of what Füredi et al. prove for the choice number checked at the source (their Theorem 4 bounds the maximum of the sum) and corrected; Step 2 credited to Saxton and Thomason, Section 8 (checked at the source).
* check_bounds.py: new checks for Theorem 2 (ii) with a rejected control, and a time limit.
* The reviewer did not read the changed parts (Theorem 2 (ii) and Theorem 1 (a) for general ε). They were rederived once by the AI agent that coordinates this work.
* Limit found by the reviewer's mutation test: the factor 20·k²·Σ·ln(n+1) of the Main Lemma is not tested by the programs.
