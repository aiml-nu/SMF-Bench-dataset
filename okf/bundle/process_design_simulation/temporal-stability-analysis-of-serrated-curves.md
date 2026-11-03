---
type: Model
title: temporal stability analysis of serrated curves
description: Linear stability analysis of the homogeneous ODE system determining when the stress-strain curve becomes serrated, via trace and discriminant of the Jacobian.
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

Linear stability analysis of the homogeneous ODE system determining when the stress-strain curve becomes serrated, via trace and discriminant of the Jacobian.

# Key facts

- The equilibrium point is a stable node if trace<0 and discriminant>0, a stable focus if trace<0 and discriminant<0, an unstable focus if trace>0 and discriminant<0, and an unstable node if trace>0 and discriminant>0.[^R0407]
- Instability (serrations) can only occur if the condition A>e holds; the engineering strain-rate range for jerky flow is bounded by two critical rates that widen as the characteristic time decreases.[^R0407]
- For the chosen parameter set with characteristic strain-rate factor 3.5e-6 s^-1, jerky flow appears for engineering strain-rates between about 2.37e-5 and 3.91e-3 s^-1.[^R0407]

# Equations

- $\mathrm{Tr} = \lambda_1+\lambda_2, \quad \mathrm{Det} = \lambda_1\lambda_2, \quad \Delta = (\lambda_1+\lambda_2)^2-4\lambda_1\lambda_2$ — Trace, determinant and discriminant of the Jacobian at the fixed point, which determine its stability type; lambda are the eigenvalues.[^R0407]

# Related concepts

- [portevin-le chatelier effect](/hardening_microstructure/portevin-le-chatelier-effect.md)
- [bifurcation analysis](/formability_failure/bifurcation-analysis.md)
- [limit cycle](/process_design_simulation/limit-cycle.md)

[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 382, 383, 384, 387, 388
