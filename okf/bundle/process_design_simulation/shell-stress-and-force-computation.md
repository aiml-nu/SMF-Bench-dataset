---
type: Model
title: shell stress and force computation
description: How membrane, bending and transverse shear stresses and section forces are derived from the shell strains and initial values.
tags: []
sources:
- id: R0077
  resource: /references/R0077.md
  title: Structural Mechanics Module User's Guide
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

How membrane, bending and transverse shear stresses and section forces are derived from the shell strains and initial values.

# Key facts

- The membrane stress equals the plane stress constitutive matrix times elastic strain (minus initial strain and thermal and moisture terms), plus initial membrane forces divided by thickness.[^R0077]
- The bending stress is proportional to d/2 times the elastic curvature with thermal and moisture bending corrections; the bending stress is the top surface stress when no membrane stress is present.[^R0077]
- Section membrane force, bending moment and shear force are obtained as thickness integrals of stress, giving N = d times membrane stress, M = d^2/6 times bending stress, Q = d times shear stress.[^R0077]

# Equations

- $\sigma_m = D(\gamma-\gamma_i) - \alpha(T_m-T_{ref}) - \beta_h(c_m-c_{mo,ref}) + N_i/d$ — Membrane stress; D plane stress matrix, gamma strain, gamma_i initial strain, alpha CTE, T_m midsurface temperature, beta_h hygroscopic coefficient, c_m moisture, N_i initial membrane forces, d thickness.[^R0077]
- $\sigma_b = \frac{Dd}{2}(\chi-\chi_i) - \alpha\Delta T\frac{d}{d}\cdot\frac{d}{2}\ldots + \frac{6M_i}{d^2}$ — Bending stress from curvature chi, initial curvature chi_i, temperature difference through thickness Delta T, moisture difference, and initial moments M_i; d is thickness.[^R0077]
- $\sigma = \sigma_m + z\sigma_b$ — In-plane stress at normalized thickness coordinate z from -1 (bottom) to +1 (top).[^R0077]

# Related concepts

- [plane stress assumption](/process_design_simulation/plane-stress-assumption.md)
- [thermal expansion](/rate_temperature/thermal-expansion.md)
- [hygroscopic swelling](/process_design_simulation/hygroscopic-swelling.md)
- [mitc shell formulation](/process_design_simulation/mitc-shell-formulation.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 598, 599
