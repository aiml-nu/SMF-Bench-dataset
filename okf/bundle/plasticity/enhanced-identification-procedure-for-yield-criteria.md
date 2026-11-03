---
type: Operation
title: enhanced identification procedure for yield criteria
description: Calibration method that minimises a vector-valued error function including yield stresses, r-values, biaxial data and yield locus size and curvature, rather than only uniaxial and biaxial points.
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

Calibration method that minimises a vector-valued error function including yield stresses, r-values, biaxial data and yield locus size and curvature, rather than only uniaxial and biaxial points.

# Key facts

- The basic identification minimises a squared-distance error over uniaxial yield stresses and r-values at several angles plus the balanced biaxial values, and can fit the calibration points while deviating in regions far from those states.[^R0407]
- The enhanced identification adds yield stresses and normals to the yield locus at arbitrary plane stress ratios, which captures both locus size and curvature and gives much higher fidelity of the yield locus approximation.[^R0407]
- A criterion with 16 parameters needs at least 16 data points; over-determined least squares (more data than parameters) reduces the risk of local minima.[^R0407]
- Levenberg-Marquardt and trust region solvers are commonly used for the nonlinear least squares minimisation.[^R0407]

# Equations

- $E(\mathbf{p}) = \{\Delta Y_1(\mathbf{p}),\ldots,\Delta Y_M(\mathbf{p})\}^T = \{v_1-f_1(\mathbf{p}),\ldots,v_M-f_M(\mathbf{p})\}^T$ — Vector error function where p is the N-vector of yield criterion parameters, v_i are M reference data points and f_i(p) the criterion predictions.[^R0407]

# Related concepts

- [yield locus](/plasticity/yield-locus.md)
- [BBC2008 yield criterion](/plasticity/bbc2008-yield-criterion.md)
- [lankford coefficient](/plasticity/lankford-coefficient.md)
- [biaxial yield stress](/plasticity/biaxial-yield-stress.md)
- [digital image correlation](/testing_characterisation/digital-image-correlation.md)

[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 41, 42, 43, 44, 46
