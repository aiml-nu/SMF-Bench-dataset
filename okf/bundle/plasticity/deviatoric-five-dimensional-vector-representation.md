---
type: Equation
title: deviatoric five-dimensional vector representation
description: Mapping of symmetric traceless second-order tensors to five independent components, preserving the scalar product and automatically enforcing zero trace.
tags: []
sources:
- id: R0407
  resource: /references/R0407.md
  title: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Mapping of symmetric traceless second-order tensors to five independent components, preserving the scalar product and automatically enforcing zero trace.

# Key facts

- The five-dimensional representation preserves the scalar product so the vector length equals the tensor magnitude, and it removes the trace constraint from the search space.[^R0407]

# Equations

- $\hat{x}_1=\frac{1}{\sqrt{2}}(x_{11}-x_{22}),\ \hat{x}_2=-\sqrt{\tfrac{3}{2}}\,x_{33},\ \hat{x}_3=\sqrt{2}\,x_{23},\ \hat{x}_4=\sqrt{2}\,x_{31},\ \hat{x}_5=\sqrt{2}\,x_{12}$ — Components of the 5D vector for a symmetric traceless tensor x with components x_ij; the transformation is that of Van Houtte and Van Bael.[^R0407]

# Related concepts

- [BBC2008 yield criterion](/plasticity/bbc2008-yield-criterion.md)
- [crystal plasticity finite element method](/process_design_simulation/crystal-plasticity-finite-element-method.md)

[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 116
