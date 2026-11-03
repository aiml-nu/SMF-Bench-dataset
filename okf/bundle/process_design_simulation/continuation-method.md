---
type: Operation
title: continuation method
description: Riks arc-length based solution technique that traces post-bifurcation (secondary) equilibrium paths in finite element analysis of buckling and wrinkling.
tags: []
sources:
- id: R0382
  resource: /references/R0382.md
  title: Finite Element Analysis of the Wrinkling Behavior in the Elliptical Cup Deep Drawing Process
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Riks arc-length based solution technique that traces post-bifurcation (secondary) equilibrium paths in finite element analysis of buckling and wrinkling.

# Key facts

- The continuation method proposed by Riks allows post-bifurcation analysis along the secondary solution path and was applied to wrinkling by Kim et al. using modified Yoshida buckling tests.[^R0382]
- In the present approach the solution steps proceed with displacement increments rather than arc length control, and the secondary path is made orthogonal to the primary path.[^R0382]

# Equations

- $\Delta u^s = a\, v + b\, \Delta u^p$ — Secondary path increment, combining eigenvector v (scaled by a) and primary path increment (scaled by b); b enforces orthogonality of the secondary and primary paths.[^R0382]
- $\Delta u^s \cdot \Delta u^p = 0$ — Orthogonality condition between secondary and primary path increments.[^R0382]

# Related concepts

- [bifurcation theory](/formability_failure/bifurcation-theory.md)
- [wrinkling](/quality_defects/wrinkling.md)
- [finite element method](/process_design_simulation/finite-element-method.md)

[^R0382]: Finite Element Analysis of the Wrinkling Behavior in the Elliptical Cup Deep Drawing Process (2000), p. 2, 6, 7
