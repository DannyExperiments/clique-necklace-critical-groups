# Q4710 — Sandpile groups of necklaces of complete graphs

**Result.** Tamimi’s Conjecture 4.4.2 holds for all integers r,n≥3. With one K_n glued to each edge of C_r, retaining one copy of each shared edge, the critical group is (Z/nZ)^{r(n−2)−2} ⊕ Z/(2rn)Z.

## Exact source

Baha Tamimi, [*The Sandpile & Smith Groups of Certain Classes of Graphs*, University of Essex, 2022](https://repository.essex.ac.uk/33230/), [official dissertation PDF](https://repository.essex.ac.uk/33230/1/baha_tamimi_phd_thesis_05_08_2022.pdf), printed p. 115, Conjecture 4.4.2: “Suppose we have an edge tiling construction of r K_n graphs and a cycle C_r where r ≥ 3, n ≥ 3,” followed by the isomorphism above. Definition 1.3.1, printed p. 11, specifies deletion of the duplicate edge. The thesis already verifies 3≤r,n≤6; the proof below is uniform.

## Proof

Use additive notation. Let v_i (i modulo r) be the cycle vertices and w_{ij} (1≤j≤n−2) the private vertices of the clique on edge v_i v_{i+1}. Write e_z for the unit divisor at z. The degree-zero divisor lattice has generators
`d_i=e_{v_{i+1}}−e_{v_i}` and `y_{ij}=e_{w_{ij}}−e_{v_i}` with sole relation Σ_i d_i=0. Indeed the first r−1 cycle differences are an integral basis on the cycle and each private coordinate then contributes one independent generator.

Put S_i=Σ_j y_{ij} and t_i=d_i+S_i. The Laplacian column at w_{ij} is n y_{ij}−t_i. The contributions from this clique to the columns at its initial and terminal cycle vertices are −t_i and n d_i−t_i respectively. Modulo the private-column relations, n S_i=(n−2)t_i, whence n d_i−t_i=t_i. Therefore, after imposing the private columns, the cycle-vertex columns impose precisely t_{i−1}=t_i, including the closing vertex. These are substitutions in an abelian presentation, not divisions over the rationals.

Replace d_i by t_i−S_i and identify all t_i with one t. If N=r(n−2) and y_1,…,y_N lists the private generators, the resulting presentation is
```
n y_j = t (1≤j≤N),     Σ_j y_j = r t.
```
Eliminate y_N by the second relation. Its former relation becomes 2r t=0, since n(r t−Σ_{j<N}y_j)−t=(nr−N)t once the other private relations are used. Now eliminate t by t=n y_1. For 2≤j≤N−1 replace y_j by z_j=y_j−y_1. The independent remaining relations are 2rn y_1=0 and n z_j=0. This is the claimed direct sum, valid also for r=n=3. No localization or assumption on the parity of r or n was used.

## Source and prior-art check (2026-11-30)

Read the deposited Essex dissertation’s definition, §4.4 and the finite tests in Chapter 6. Searched for a newer author version or publication and for the exact conjecture, edge-tiling, clique necklaces, critical/Jacobian groups, and generic edge gluing. No newer author version or matching formula was found in the sources checked. The preceding thesis theorem compares orderings of *cycle* tiles by planar duality, not cliques. For n≥5 the tiled graph contains K_5; even n=4 is outside outerplanar polygon flowers. [Chen–Mohar, polygon flowers](https://arxiv.org/abs/1907.08450) treats polygon-chain petals and covers the triangular n=3 subfamily, not the conjecture for all n; [Chilelli–Jun, gluing](https://arxiv.org/abs/2008.03761) focuses on cycle gluings and rotor constructions; [Vindas-Meléndez–Martinian, hinges](https://arxiv.org/abs/2210.01793) uses polygons sharing a single common edge. Thick-cycle reductions do not supply the integral internal n-torsion factors here. The matrix-tree theorem would give only group order. The argument uses a standard Laplacian presentation but carries out an integral reduction for this family. No claim of exhaustive priority, external review, or Lean verification.

## Replay

`python replay.py` (SymPy) builds the underlying simple graph directly and compares the complete Smith normal form of a reduced Laplacian with the predicted factors, including units. The proof does not depend on the replay.
