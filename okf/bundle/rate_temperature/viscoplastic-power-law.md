---
type: Model
title: viscoplastic power law
description: Norton-Hoff type rate-dependent flow law used for hot rolling; cold rolling needs regularisation for numerical convergence.
tags: []
sources:
- id: R0580
  resource: /references/R0580.md
  title: 'Chapter 9: steadystate forming problems - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Norton-Hoff type rate-dependent flow law used for hot rolling; cold rolling needs regularisation for numerical convergence.

# Key facts

- The rate sensitivity index m is about 0.1 to 0.2 for usual hot metals and 0.01 to 0.02 for cold rolling when the same power law is used.[^R0580]
- For m less than one the second derivative of the power-law potential becomes infinite at zero strain rate, which harms Newton-Raphson convergence; a regularised potential keeps it finite.[^R0580]

# Equations

- $\sigma = \sigma_0 \dot{\varepsilon}^{m}$ — Flow stress as function of strain rate: sigma0 is consistency, m rate sensitivity index, epsilon-dot equivalent strain rate.[^R0580]
- $\phi_r = \frac{\sigma_0}{m+1}\left(\dot{\varepsilon}^2+\dot{\varepsilon}_0^2\right)^{(m+1)/2}$ — Regularised viscoplastic potential; epsilon-dot0 is a small constant strain rate.[^R0580]

# Related concepts

- [rolling](/process_design_simulation/rolling.md)
- [strain rate sensitivity](/rate_temperature/strain-rate-sensitivity.md)
- [newton-raphson method](/process_design_simulation/newton-raphson-method.md)

[^R0580]: Chapter 9: steadystate forming problems - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 6
