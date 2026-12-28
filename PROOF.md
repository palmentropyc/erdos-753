# Splitting K_n into k graphs with small choice numbers: the order of the least sum for every k ≥ √(log n)

Related to Erdős Problem 753 (Erdős, Rubin, Taylor). The printed question (k = 2, "is ch(G) + ch(Gᶜ) > n^{1/2+c}?") was answered in the negative by Alon in 1992, and the order √n of the least sum for k = 2 was found on 26 December 2026 by another submitter. This note is about the same least sum when K_n is split into k graphs, k growing with n. It says nothing new for k = 2.

## 1. Definitions and what was known

ch(G) is the choice number (list chromatic number) of G: the least s such that G has a proper colouring from every assignment of lists of s colours to its vertices. An edgeless graph has ch = 1. All logarithms written ln are natural.

A *k-decomposition* of K_n is a list of k graphs on the n vertices such that every pair is an edge of exactly one of them; graphs without edges are allowed. A *cover* only asks for at least one instead of exactly one. Let

  f_k(n) = the least value of ch(G_1) + … + ch(G_k) over all k-decompositions of K_n.

This minimum, for a general graph parameter p, is defined in Section 2 of Füredi, Kostochka, Škrekovski, Stiebitz, West, *Nordhaus–Gaddum-type theorems for decompositions into many parts*, J. Graph Theory 50 (2005) [F]. For the chromatic number they prove the lower bound k·n^{1/k}, attained for n = p^k. For the choice number that paper bounds only the maximum of the sum (Theorem 4); its Section 2 says nothing about the minimum for ch.

Known for the choice number:

* f_k(n) ≥ k·n^{1/k}, because ch ≥ χ and Πχ(G_j) ≥ n.
* f_2(n) = O(√(n log n)): Alon, *Choice numbers of graphs: a probabilistic approach* (1992) [A], Corollary 1.2.
* f_k(n) ≤ 128·k²·n^{1/k} for all k, n ≥ 1: Theorem 2 of the submission https://www.erdosproblemaday.com/submission/xfkwhn by ToskElCalcetin, 26 December 2026 [T], with a proof in Lean. That submission says: "In Theorem 2 a factor of order k remains between the two bounds."
* What follows quickly from the bound of ch by the average degree d, ch(G) ≥ (1 + o(1)) log₂ d (Saxton, Thomason, *Hypergraph containers*, arXiv 1204.6595, Theorem 2.1 for graphs [S]; Alon had it with the constant 1/2): take the densest of the graphs, pass to its largest colour class, and repeat. Each graph is used at most once, because it has no edges inside its own colour class. If the sum is at most ln² n, there are at most ln² n graphs with edges; then, while at least √n vertices are left, every step costs at least a constant times ln n and divides the number of vertices by at most ln² n. So the sum is at least a constant times ln² n / ln ln n, for every k. This gives neither the order in (b) nor, for k near √(ln n), the factor k in (a). No argument that uses only ch ≥ χ and this bound can give more: split K_n by the digits in base b = ⌈log₂ n⌉ (as in Section 5). Then at most log₂ n / log₂ log₂ n + 1 graphs have edges, each has chromatic number at most b, and every subgraph has average degree less than n. So the sum of max(χ, log₂ of the largest average degree of a subgraph) is only (1 + o(1))·log₂² n / log₂ log₂ n.

## 2. Results

**Theorem 1.** There are absolute constants c, C > 0, and for every ε in (0, 1] a constant c_ε > 0, such that for all integers n ≥ 3 and k ≥ 1:

* (a) if ε√(ln n) ≤ k ≤ ln n, then c_ε·k²·n^{1/k} ≤ f_k(n) ≤ C·k²·n^{1/k};
* (b) if k ≥ ln n, then c·(k + ln² n) ≤ f_k(n) ≤ C·(k + ln² n).

So in the range (a) the upper bound k²·n^{1/k} has the right order and the lower bound k·n^{1/k} does not. For k = o(√(ln n)) the dependence on k stays open, between k·n^{1/k} and k²·n^{1/k}.

**Theorem 2.** Let S(n) be the least value of Σ(ch(G_j) − 1) over all covers of K_n by any number of graphs.

* (i) S(n) ≥ (1/4)·log₂² n − O(log n · log log n).
* (ii) S(n) ≥ 0.26·log₂² n for all n ≥ n₀ (n₀ is not computed).
* (iii) S(n) ≤ (1/2)·t(t + 1) with t = ⌈log₂ n⌉, for every n ≥ 2, already for decompositions.

Part (i) has an explicit error term and uses only the Main Lemma below; it is what Theorem 1 needs. Part (ii) also uses the theorem of Saxton and Thomason on the average degree.

For comparison, with χ in place of ch the least value is exactly ⌈log₂ n⌉ (from Πχ(G_j) ≥ n and x ≤ 2^{x−1}; the binary decomposition of Section 5 attains it).

The lower bounds in both theorems hold for covers. We found no earlier statement of them. The upper bound in (a) is the theorem of [T]; the upper bounds in (b) and in Theorem 2 are the standard digit decomposition with Alon's random split of the colours.

All the lower bounds come from one inequality and its proof.

**Main Lemma.** Let n ≥ 2, let K_n be covered by k graphs G_1, …, G_k, let s_j = ch(G_j) and Σ = s_1 + … + s_k. Then for every real h > 0

  Π_j 1/(1 − e^{−h/s_j}) ≥ n·e^{−h} / (20·k²·Σ·ln(n + 1)).

## 3. Proof of the Main Lemma

**Step 1 (containers; the Kleitman–Winston algorithm).** Let G be a graph on a set V of n vertices and D ≥ 1 an integer. *There is a family 𝒞 of subsets of V with ln|𝒞| ≤ ⌊n/(D+1)⌋·ln(n+1) such that every independent set of G lies in a member of 𝒞 and G[C] has maximum degree less than D for every C ∈ 𝒞.*

Fix an order of V. Given an independent set I, start with A = V and T = ∅. While G[A] has a vertex of degree at least D, let v be the first vertex of maximum degree in G[A]. If v ∉ I, delete v from A. If v ∈ I, put v in T and delete v and all its neighbours from A. At the end let C = A ∪ T.

* I ⊆ C, because a vertex of I is deleted only when it is put in T (no neighbour of a vertex of I is in I).
* G[C] has maximum degree less than D: G[A] has, no vertex of T has a neighbour in the final A, and T ⊆ I is independent.
* Each vertex put in T deletes at least D + 1 vertices, so |T| ≤ q = ⌊n/(D+1)⌋.
* C depends only on T: running the algorithm with T in place of I takes the same decisions, since each vertex v that is examined is in I if and only if it ends in T.

There are at most (n+1)^q sets T with at most q elements. ∎

**Step 2 (random lists; for one graph this is essentially the argument of Saxton and Thomason, Section 8 of [S]).** Let G be a graph on n vertices with ch(G) = s, let k ≥ 1 be an integer, P = 2ks, h > 0, τ = 1 − e^{−h/s}, and let 𝒞 be as in Step 1. For a map c ↦ C_c from the P colours to 𝒞 let t(v) be the number of colours c with v ∈ C_c, and call v *good* if t(v) > τ(P − s + 1), *bad* otherwise. *There is a map with at most e^h·P·ln|𝒞| bad vertices.*

Give each vertex v a uniformly random set L(v) of s of the P colours, independently. As ch(G) = s, there is always a proper colouring from these lists. Its colour classes are independent sets; let C_c ∈ 𝒞 contain the class of c. Then for this map every v has a colour c ∈ L(v) with v ∈ C_c; say that the map *serves* v.

Now fix a map. The events "the map serves v" are independent, and for a bad vertex

  P(v is not served) = Π_{i=0}^{s−1} (P − t(v) − i)/(P − i) ≥ (1 − t(v)/(P − s + 1))^s ≥ (1 − τ)^s = e^{−h}.

(Each factor is 1 − t(v)/(P − i) ≥ 1 − t(v)/(P − s + 1) ≥ 1 − τ > 0.) So a map with B bad vertices serves all vertices with probability at most (1 − e^{−h})^B ≤ exp(−B e^{−h}). If every map had B > e^h P ln|𝒞|, the sum of these probabilities over the |𝒞|^P maps would be less than 1. But some map always serves all vertices. ∎

**Step 3 (intersection).** Let X = 4kΣe^h ln(n+1) and D = ⌈X⌉. For each j apply Steps 1 and 2 to G_j with s = s_j and P_j = 2ks_j, and keep the map found; write t_j(v), τ_j and C^{(j)}_c for its data. The number of vertices that are bad for some j is at most

  Σ_j e^h·2ks_j·(n/(D+1))·ln(n+1) ≤ 2kΣe^h ln(n+1)·n/X = n/2.

Choose for each j a uniformly random colour c_j among the P_j, independently, and let U = ∩_j C^{(j)}_{c_j}. A vertex v that is good for all j is in U with probability

  Π_j t_j(v)/P_j ≥ Π_j τ_j(1 − (s_j − 1)/(2ks_j)) ≥ (1 − 1/(2k))^k·Π_jτ_j ≥ (1/2)·Π_jτ_j.

So some choice gives |U| ≥ (n/4)·Π_jτ_j > 0. Take a vertex u of U. Each of the other |U| − 1 vertices of U is joined to u in some G_j, and u has at most D − 1 neighbours in each G_j[U] ⊆ G_j[C^{(j)}_{c_j}]. Hence |U| ≤ k(D − 1) + 1 < kX + 1 ≤ (5/4)kX = 5k²Σe^h ln(n+1), where we used kX ≥ 4·ln 3 > 4. Therefore

  (n/4)·Π_jτ_j ≤ 5k²Σe^h ln(n+1). ∎

## 4. Proof of the lower bounds

Write T = ln n and φ(a) = −ln(1 − e^{−a}) for a > 0.

**An inequality.** a·φ(a) ≤ ln² 2 for all a > 0. With p = e^{−a} this says u(p) = ln(1/p)·ln(1/(1−p)) ≤ ln² 2 on (0,1). By symmetry let p ≤ 1/2. The sign of u′(p) is that of w(p) = p ln(1/p) − (1−p) ln(1/(1−p)). Here w(0+) = w(1/2) = 0 and w″(p) = −1/p + 1/(1−p) < 0 on (0,1/2), so w ≥ 0 there, u increases on (0,1/2], and u(1/2) = ln² 2.

**Theorem 2 (i).** Take a cover of K_n and discard the graphs without edges. Let k be the number of graphs left, now with s_j ≥ 2, and S′ = Σ(s_j − 1). We may assume S′ ≤ T², since T² = (ln² 2)·log₂² n > (1/4)·log₂² n. Then k ≤ S′ ≤ T² and Σ = S′ + k ≤ 2T². The Main Lemma with h = T/2, with ln(n+1) ≤ 2T, gives

  Σ_j φ(T/(2s_j)) ≥ T/2 − 7 ln T − ln 80.

Call j small if s_j ≤ T/(6 ln T). For small j, φ(T/(2s_j)) ≤ φ(3 ln T) = −ln(1 − T^{−3}) ≤ 2T^{−3} for T ≥ 2, so all of them together contribute at most 2/T. For the other j the inequality above gives φ(T/(2s_j)) ≤ 2 ln² 2·s_j/T. So the sum of s_j over the j that are not small is at least (T/(2 ln² 2))·(T/2 − O(ln T)) = T²/(4 ln² 2) − O(T ln T), and for them s_j − 1 ≥ s_j(1 − 6 ln T/T). Hence S′ ≥ T²/(4 ln² 2) − O(T ln T) = (1/4)·log₂² n − O(log n·log log n). ∎

As S(n) ≥ 1 for n ≥ 2, it follows that S(n) ≥ c₂·ln² n for all n ≥ 2, with an absolute constant c₂ > 0.

**Theorem 2 (ii).** Write L = log₂ n and ψ(y) = −log₂(1 − 2^{−y}) for y > 0. As in (i), discard the graphs without edges; we may assume S′ ≤ L², so k ≤ L² and Σ ≤ 2L².

*Claim. Let 0 < β < 1 and 0 < ε < 1 − β. If n is large enough (in terms of β and ε), then for every such cover the sum of ψ(βL/s_j) over the j with s_j ≥ βL is at least (1 − β − ε)·L.*

Let J be the set of the j with s_j ≥ βL. For j ∉ J every subgraph H of G_j has ch(H) < βL. By ch(H) ≥ (1 + o(1))·log₂ d, where d is the average degree of H ([S], Theorem 2.1 for graphs), every such H has average degree at most n^{β+ε/2} if n is large. Now run Step 3 with the graphs of J only and with h = β ln n. (If J is empty, take U = V.) This gives a set U with |U| ≥ (n/4)·Π_{j∈J} τ_j, where τ_j = 1 − e^{−h/s_j} = 1 − 2^{−βL/s_j}, such that every vertex of U has fewer than X neighbours in G_j[U] for each j ∈ J, where X ≤ 4·L²·2L²·n^β·ln(n+1). All pairs in U are covered, so counting edges gives

  |U| − 1 ≤ |J|·X + k·n^{β+ε/2} ≤ L²·(X + n^{β+ε/2}).

For large n this is less than n^{β+ε}/4 − 1. So J is not empty (else |U| = n), and Π_{j∈J} τ_j ≤ n^{−(1−β−ε)}. Take −log₂ of both sides. ∎

*Two weights.* Let β₁ = ν₁ = 0.46, β₂ = 0.8, ν₂ = 0.061. For every x > 0,

  (∗) the sum of ν_i·ψ(β_i/x) over the i with β_i ≤ x is at most x.

For x < 0.46 the sum is empty. The inequality a·φ(a) ≤ ln² 2 says that y·ψ(y) ≤ 1 for all y > 0 (put a = y ln 2). With y = 0.46/x this is (∗) for 0.46 ≤ x < 0.8. For x ≥ 0.8 let g(x) = x − 0.46·ψ(0.46/x) − 0.061·ψ(0.8/x). As ψ′(y) = −1/(2^y − 1) and 2^y − 1 ≥ y ln 2, the derivative of ψ(β/x) in x is (β/x²)/(2^{β/x} − 1) ≤ 1/(x ln 2). So g′(x) ≥ 1 − 0.521/(0.8·ln 2) > 0, and g(x) ≥ g(0.8) = 0.8 − 0.46·ψ(0.575) − 0.061. Here ψ(1) = 1, and ψ(0.575) ≤ 1.606, because 2^{−0.575} ≤ 0.6714 and 1 − 0.6714 ≥ 2^{−1.606} (both checked in integers by the program). So g(0.8) ≥ 0.8 − 0.73876 − 0.061 > 0.

Apply (∗) to x = s_j/L and add over the j with s_j ≥ 0.46L, then use the claim for β₁ and for β₂:

  Σ_{s_j ≥ 0.46L} s_j ≥ L·Σ_i ν_i·Σ_{s_j ≥ β_iL} ψ(β_iL/s_j) ≥ L²·(0.46·0.54 + 0.061·0.2 − 0.521·ε) = L²·(0.2606 − 0.521·ε).

For these j we have s_j − 1 ≥ s_j·(1 − 1/(0.46L)). With ε = 0.001 this gives S′ ≥ 0.26·L² for all large n. ∎

**Theorem 1 (a), lower bound.** Let 0 < ε ≤ 1 and ε√T ≤ k ≤ T, and let Σ be the sum for some cover by k graphs, edgeless ones included. If Σ > k²n^{1/k} there is nothing to prove; assume Σ ≤ k²n^{1/k}. Take h = k in the Main Lemma. As e^x ≥ 1 + x, we have 1/(1 − e^{−x}) ≤ 1 + 1/x, so by the inequality of the means

  (1 + Σ/k²)^k ≥ Π_j (1 + s_j/k) ≥ n·e^{−k} / (20·k⁴·n^{1/k}·ln(n+1)).

Take k-th roots. Here n^{1/k²} = e^{T/k²} ≤ e^{1/ε²}, and ln(n+1) ≤ 2T ≤ 2k²/ε², and (40k⁶/ε²)^{1/k} ≤ 51/ε² for every integer k ≥ 1 (the values of (40k⁶)^{1/k} are 40; 50.6; 30.8 for k = 1, 2, 3, and it decreases from k = 2 on). Put K = 102·e^{1+1/ε²}/ε². Then

  1 + Σ/k² ≥ 2n^{1/k}/K.

If n^{1/k} ≥ K this gives Σ ≥ k²·n^{1/k}/K. If n^{1/k} < K, then Σ ≥ S(n) ≥ c₂T² ≥ c₂k² > (c₂/K)·k²·n^{1/k}. ∎

**Theorem 1 (b), lower bound.** Σ ≥ k, and Σ ≥ S(n) ≥ c₂ ln² n. ∎

## 5. Upper bounds

(a) is Theorem 2 of [T], with C = 128. In short: put two copies of a decomposition side by side and give all pairs between the copies to one of the k graphs, in turn. For the other k − 1 graphs this is a disjoint union, which does not change the choice number; for the chosen one a random split of the colours between the two copies shows that lists of size 2x + O(√(x ln m) + ln m) suffice if x sufficed before and there are m vertices. The errors add up to a factor of order k.

For (b) and Theorem 2 use digits. Let r ∈ {2, 3}, n ≤ r^t, and let the vertices be distinct words of length t over r letters. Put a pair of words in G_j if j is the first position where they differ (1 ≤ j ≤ t). This is a decomposition of K_n, and G_j is an induced subgraph of a disjoint union of copies of the complete r-partite graph with parts of m = r^{t−j} vertices. If rm(1 − 1/r)^s < 1, this graph is s-choosable: assign every colour at random to one of the r parts; a given vertex finds no colour of its list assigned to its part with probability (1 − 1/r)^s, so some assignment serves all rm vertices.

* r = 2, t = ⌈log₂ n⌉: s = t − j + 2 suffices, so Σ_j (ch(G_j) − 1) ≤ Σ_j (t − j + 1) = t(t+1)/2. This is the upper bound of Theorem 2.
* Theorem 1 (b): let k ≥ ln n. As k is an integer and 3 > e, t = ⌈log₃ n⌉ ≤ k. With r = 3, s = ⌊(t−j+1)·ln 3/ln 1.5⌋ + 1 suffices, so these t graphs have a sum O(t²) = O(ln² n). Add k − t graphs without edges. The sum is at most k + O(ln² n). ∎

## 6. What is computational

The proof uses two comparisons of integers made by the program: 2^{−0.575} ≤ 0.6714 and 0.3286 ≥ 2^{−1.606} (for (∗)). Everything else is by hand. The programs also test steps: the container algorithm on all graphs with at most 5 vertices and on random ones, the estimate of Step 2 in exact arithmetic, the numerical inequalities, the digit decompositions, the numbers used for (∗), and the Main Lemma against the digit decompositions and those of [T] for very large n (three impossible inputs must be rejected). The union bound of Step 2, Step 3 and the deductions in Section 4 are not tested by program; nor is the factor 20·k²·Σ·ln(n+1) of the Main Lemma, which these inputs do not reach.

## 7. Limits

* The constants c, c_ε, c₂ and n₀ are not computed. In Theorem 2 the constants 0.26 and 1/2 do not meet.
* For k = o(√(ln n)) no order is claimed. For fixed k the order in n is n^{1/k}. The Main Lemma with h = k still gives f_k(n) ≥ c′·k²·n^{1/k − 1/k²} for √(ln n / ln ln n) ≤ k ≤ √(ln n) and large n, with an absolute c′ > 0. For fixed δ > 0 and k ≥ (1 + δ)·√(2 ln n / ln ln n) this exceeds k·n^{1/k} by a factor that tends to infinity.
* The Main Lemma alone cannot give more than the constant 1/4: with about (log₂ n)/2 graphs, each of choice number about (log₂ n)/2, its inequality is satisfied for every h, up to lower order terms. Such a cover does not exist, because graphs with ch ≈ ½·log₂ n have average degree at most n^{1/2+o(1)}; so 1/4 is not the true constant. This is the idea behind part (ii).
* Part (ii) uses two values of β. With more values and the best weights, a linear programme on a grid gives about 0.272 for this method (check_bounds.py tries weights that would give 0.2718). That is numerical evidence and is not proved here.

## Sources opened

[A] https://web.math.princeton.edu/~nalon/PDFS/choice.pdf · [F] https://kostochk.web.illinois.edu/docs/2008/jgt05fssw.pdf · [S] https://arxiv.org/abs/1204.6595 · [T] https://www.erdosproblemaday.com/submission/xfkwhn · W. Samotij, Counting independent sets in graphs, https://arxiv.org/abs/1412.0940 (for the Kleitman–Winston algorithm).
The improvement from 1/4 to 0.26 in Theorem 2 was suggested in an internal review of a first version, which was also done by an AI model.
Not opened: Erdős, Rubin, Taylor, Choosability in graphs (1979); S. Ferneyhough, Choice numbers for unions of graphs (M.Sc. thesis, University of Victoria, 1996; only its abstract was seen in a search result).
