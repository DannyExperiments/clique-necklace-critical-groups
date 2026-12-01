# #147 · Q4710 · Critical groups of clique necklaces

**Verdict and confidence.** High confidence in the exact source match and in the prior triangular case. Moderate confidence that the full invariant-factor computation remains distinct from the primary literature checked on 1 December 2026.

## Exact statement

Baha Tamimi, *The Sandpile & Smith Groups of Certain Classes of Graphs*, University of Essex dissertation, deposited 2022, Conjecture 4.4.2, printed p. 115, PDF p. 119. For $r,n\ge3$, edge-tile one copy of $K_n$ onto each edge of $C_r$. Definition 1.3.1, printed p. 11, retains one shared edge. The conjectured critical group is $(\mathbb Z/n)^{r(n-2)-2}\oplus\mathbb Z/(2rn)$, with the stated finite thesis checks $3\le r,n\le6$. The packet addresses the full stated range. [Essex record](https://repository.essex.ac.uk/33230/) · [Conjecture 4.4.2](https://repository.essex.ac.uk/33230/1/baha_tamimi_phd_thesis_05_08_2022.pdf#page=119)

```text
       w_i1 … w_i,n−2         Each w is adjacent to both ends and all other w's.
        /         \
… — v_i ——————— v_i+1 — …     The cycle edge occurs once. Indices i are modulo r.
```

## Closest prior work

- Chen–Mohar, *The sandpile group of a polygon flower*, Corollary 4.2 and Theorem 4.3, give the order and invariant factors when the petals are polygon chains. Equal cycle petals $P_i=C_n$ give $\tau(P_i)=n$ and $\tau(P_i/e_i)=n-1$. Their determinantal divisors are $d_k=n^k$ and the order is $rn^{r-1}(n-1)$, so the group is $(\mathbb Z/n)^{r-2}\oplus\mathbb Z/(rn(n-1))$. This directly implies Tamimi’s adjacent **Conjecture 4.4.3 for all $r,n$** and the clique conjecture for **$n=3$**. A polygon chain is outerplanar and cannot contain $K_4$. [Chen–Mohar, §4](https://arxiv.org/html/1907.08450#S4)
- The exact graph under another name is the **edge corona** $C_r\diamond K_{n-2}$. Hou–Shiu, *The Spectrum of the Edge Corona of Two Graphs*, Electron. J. Linear Algebra 20 (2010), pp. 586–594, define this operation and use the regular base graph in Proposition 2.5, printed p. 593, to give its spanning-tree count. Their formula specializes to $2r n^{r(n-2)-1}$, the order of the target group. The real spectrum determines that order. The proof packet separately identifies the integral invariant factors. [Hou–Shiu, definition](https://emis.de/ft/15423#page=1) · [Proposition 2.5](https://emis.de/ft/15423#page=8)
- Tan–Zeng compute the critical group for an edge corona of a **tree and a star**, and proceedings work on the **vertex corona** of a cycle and complete graph attaches copies at individual vertices. The first family has a different base and the second has different adjacencies. Alar et al., *The Sandpile Group of a Thick Cycle Graph*, Theorem 1.1, treat a cycle in which edges acquire parallel multiplicities between the original vertices. That operation lacks the private clique vertices. [Tan–Zeng (2011)](https://zkxb.jsu.edu.cn/EN/abstract/abstract3.shtml) · [Vertex-corona paper](https://www.scientific.net/AMM.357-360.2802) · [Alar et al.](https://arxiv.org/html/1710.06006v1)

The packet keeps the edge-tiled graph over the integers and identifies one shared relation variable $t$, with $ny_j=t$ for all $r(n-2)$ private coordinates and $\sum_jy_j=rt$. This yields the cyclic factors including their dependence at primes dividing $n$. The comparison covered the author's name and conjecture number, necklace and edge-tiling terminology, critical or Jacobian groups, and edge-corona or clique-insertion formulations. The strongest exact overlap located is $n=3$. The stronger graph-family spectrum result supplies the order for all $n$. The general clique Smith form can be described as a candidate answer distinct from those prior results. Priority remains uncertain.
