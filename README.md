# Splitting K_n into k graphs with small choice numbers

Let f_k(n) be the least value of ch(G_1) + … + ch(G_k) over all ways to split the edges of K_n into k graphs, where ch is the choice number (list chromatic number). Erdős Problem 753 is about k = 2 and was answered by Alon in 1992; the order √n for k = 2 is due to another submitter (26 December 2026).

Result (PROOF.md, by hand, not peer reviewed):

* f_k(n) has order k²·n^{1/k} for √(ln n) ≤ k ≤ ln n, and order k + ln² n for k ≥ ln n. The first statement also holds for k ≥ ε√(ln n), for every fixed ε > 0, with a lower constant that depends on ε.
* For any number of graphs that cover K_n, the sum of ch(G_j) − 1 is at least 0.26·log₂² n when n is large, and some decomposition has at most about (1/2)·log₂² n.

We found no earlier statement of the lower bounds. Nothing here is new for k = 2. The upper bound for √(ln n) ≤ k ≤ ln n is the theorem of the other submitter.

Files: `PROOF.md` (statement, sources, proof, limits), `check_steps.py` (exact tests of the finite steps), `check_bounds.py` (numerical tests of the inequalities), `run_all.sh` (runs both, about 3 seconds, Python 3 without packages), `logs/`.

Run: `sh run_all.sh`. It exits with a non-zero status on any failure. The programs test some of the steps (Section 6 of PROOF.md says which); the proof does not depend on them, except for two comparisons of integers used for the constant 0.26.

**Use of AI.** Claude Opus 5.6 in Claude Code wrote the proof, the code and the text at the request of Daniel Seijo. No human mathematician has checked it.
