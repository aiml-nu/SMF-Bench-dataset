---
type: Operation
title: model order reduction
description: Reduction of FE system size by projecting unknowns onto a smaller subspace; POD builds the subspace from snapshots of a full pre-computation.
tags: []
sources:
- id: R0055
  resource: /references/R0055.md
  title: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Reduction of FE system size by projecting unknowns onto a smaller subspace; POD builds the subspace from snapshots of a full pre-computation.

# Key facts

- In proper orthogonal decomposition the subspace basis is formed from the first m eigenvectors of the correlation matrix of displacement snapshots taken from a full pre-computation.[^R0055]
- Using 99.8 % reduction order on a double shear single crystal specimen reduced CPU time by only 15% at error near 1e-6, because the crystal plasticity model carries 42 internal variables.[^R0055]

# Equations

- $\mathbf{u}_j \approx \Phi_j \mathbf{q}_j$ — Displacement approximated in a reduced subspace, with Phi_j the n x m orthonormal subspace matrix and m much smaller than n.[^R0055]

[^R0055]: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings (2012), p. 55, 56
