**Statement.** Problem 753 asks whether ch(G) + ch(Gᶜ) > n^{1/2+c} for some c > 0 and every graph G on n vertices (ch = list chromatic number). Alon answered no in 1992, and the order √n of the least sum was settled by ToskElCalcetin (submission xfkwhn, 26 December 2026). This submission does not touch the case of two graphs. It is about the same minimum for k graphs:

f_k(n) = least value of ch(G_1) + … + ch(G_k) when the edges of K_n are split into k graphs (graphs without edges allowed).

What is added: lower bounds that give the order of f_k(n) for every k ≥ √(ln n).

**Known.** Füredi, Kostochka, Škrekovski, Stiebitz and West (J. Graph Theory 50, 2005, Section 2) define this minimum for graph parameters and give the lower bound k·n^{1/k} for the chromatic number, so also for ch. Submission xfkwhn proves f_k(n) ≤ 128k²·n^{1/k} and notes that a factor of order k remains between the two bounds. From ch(G) ≥ (1+o(1))·log₂ d for average degree d (Saxton, Thomason) one gets in a few lines a lower bound of order ln² n / ln ln n for every k; an argument that uses only this and ch ≥ χ cannot give more.

**Result.** (proved by hand; the upper bound in (a) is quoted from xfkwhn)

Theorem 1. For n ≥ 3:
(a) f_k(n) has order k²·n^{1/k} if √(ln n) ≤ k ≤ ln n, with absolute constants. The same holds for ε√(ln n) ≤ k ≤ ln n, for every fixed ε > 0, with a lower constant that depends on ε.
(b) f_k(n) has order k + ln² n if k ≥ ln n.

Theorem 2. If any number of graphs G_j cover K_n and n is large, then Σ(ch(G_j) − 1) ≥ 0.26·log₂² n. Some decomposition has Σ(ch(G_j) − 1) ≤ t(t+1)/2 with t = ⌈log₂ n⌉. (With the chromatic number the least value is ⌈log₂ n⌉.)

So in the range (a) the upper bound of xfkwhn has the right order, and the lower bound k·n^{1/k} does not. The lower bounds hold for covers too.

**Method.** If K_n is covered by k graphs with s_j = ch(G_j) and Σ = Σ s_j, then for every h > 0

Π 1/(1 − e^{−h/s_j}) ≥ n·e^{−h} / (20k²·Σ·ln(n+1)).

Proof idea. (1) By the Kleitman–Winston algorithm the independent sets of G_j lie in few "containers" C, each with maximum degree less than D in G_j[C]. (2) Give each vertex a random list of s_j colours out of 2k·s_j. G_j can always be coloured, and each colour class lies in a container. A union bound over all choices of one container per colour shows that for some choice all but few vertices lie in at least a fraction of about 1 − e^{−h/s_j} of the containers chosen. (3) Pick one of these containers at random for every j and intersect them. The intersection U has at least (n/4)·Π(1 − e^{−h/s_j}) vertices for some choice. But all pairs inside U are covered by k graphs of maximum degree less than D, so |U| ≤ k(D−1) + 1. This is the inequality.

With h = k and the inequality of the means it gives (a) when n^{1/k} is large. With h = (ln n)/2 it gives Theorem 2 with 1/4 − o(1) in place of 0.26, and this gives (b) and the rest of (a). For 0.26, intersect only the containers of the graphs with ch ≥ β·log₂ n; by the theorem of Saxton and Thomason the other graphs have average degree at most n^{β+o(1)} inside U. Then combine β = 0.46 and β = 0.8. For the upper bounds in (b) and Theorem 2, put a pair of words of length t over 3 or 2 letters in the graph of the first position where they differ.

**How to check.** PROOF.md has the full proof (Sections 3 to 5; the upper bound in (a) is only sketched, its proof is in xfkwhn). `sh run_all.sh` (Python 3, about 3 seconds) tests the container algorithm on small graphs, the estimate in step (2) in exact fractions, the numerical inequalities, the digit decompositions, and the inequality above against known decompositions for very large n. Wrong variants are included and must be rejected. Step (3) and the union bound are not tested by program. The proof uses the programs only for two comparisons of integers, needed for the constant 0.26.

**What is not ours.** The question for k graphs and the bound k·n^{1/k} (Füredi and others); the upper bound in (a) (ToskElCalcetin); the random split of colours in the upper bounds (Alon); the Kleitman–Winston algorithm. Step (2) for a single graph is essentially the argument of Saxton and Thomason; before them, Alon used random lists for complete multipartite graphs and proved ch(G) ≥ (1/2+o(1))·log₂ d for minimum degree d. Ours is the intersection of containers of all k graphs, and the resulting bounds.

**Status.** Partial result on a generalisation; nothing new for k = 2. Open: the dependence on k for 3 ≤ k = o(√(ln n)), and the constant in Theorem 2 (between 0.26 and 1/2). We found no earlier statement of these lower bounds in arXiv, DataCite, GitHub or on this site; OpenAlex did not answer because of its request limit. Not read: Erdős, Rubin, Taylor (1979) and a 1996 thesis of S. Ferneyhough on choice numbers of unions of graphs (only its abstract). Proof, code and text were written by Claude Opus 5.6 in Claude Code at the request of Daniel Seijo. No human mathematician has checked them.
