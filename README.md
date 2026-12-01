# Critical groups of necklaces of complete graphs

[![Repository verification](https://github.com/DannyExperiments/clique-necklace-critical-groups/actions/workflows/verify.yml/badge.svg)](https://github.com/DannyExperiments/clique-necklace-critical-groups/actions/workflows/verify.yml) [![Exact diagnostic](https://github.com/DannyExperiments/clique-necklace-critical-groups/actions/workflows/diagnostics.yml/badge.svg)](https://github.com/DannyExperiments/clique-necklace-critical-groups/actions/workflows/diagnostics.yml) [![Partial Lean verification](https://github.com/DannyExperiments/clique-necklace-critical-groups/actions/workflows/lean.yml/badge.svg)](https://github.com/DannyExperiments/clique-necklace-critical-groups/actions/workflows/lean.yml) [![PDF build](https://github.com/DannyExperiments/clique-necklace-critical-groups/actions/workflows/pdf.yml/badge.svg)](https://github.com/DannyExperiments/clique-necklace-critical-groups/actions/workflows/pdf.yml) [![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24719282-blue)](https://doi.org/10.5281/zenodo.24719282)

Attach a complete graph of order n to each edge of a cycle of length r. An integral Laplacian presentation gives the complete critical group and proves Tamimi's Conjecture 4.4.2 for all r and n at least three.

[Paper (PDF)](paper/main.pdf) · [Proof](proof/PROOF.md) · [Original question](https://repository.essex.ac.uk/33230/) · [Literature audit](audits/LITERATURE.md)

## Explore the proof in 3D

![Illustrated mathematical example](figures/guide.gif)

[Download the interactive guide](figures/guide.html) and open it locally to rotate the example.

Each raised point belongs to one triangle. The lower edges form a single cycle. For this graph the integral factors are 3, 3 and 24, whose product is 216.

## Verification

The partial Lean check covers the integer coefficient obtained on eliminating the last private vertex. [Replay instructions](REPRODUCIBILITY.md) · [Mathematical review](audits/REFEREE.md) · [AI disclosure](AI_DISCLOSURE.md)
