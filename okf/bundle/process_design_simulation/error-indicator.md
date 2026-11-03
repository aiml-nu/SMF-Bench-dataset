---
type: Property
title: error indicator
description: Computable quantity approximating the discretisation error, based on the difference between smoothed and raw finite element fields; for viscoplastic materials it uses the deviatoric stress and the strain-rate-dependent viscosity.
tags: []
sources:
- id: R0577
  resource: /references/R0577.md
  title: 'Chapter 12: recent research topics - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Computable quantity approximating the discretisation error, based on the difference between smoothed and raw finite element fields; for viscoplastic materials it uses the deviatoric stress and the strain-rate-dependent viscosity.

# Key facts

- For viscoplastic materials the error indicator is computed from the difference between smoothed and FE deviatoric stresses weighted by 1/(2 mu), where mu is the viscosity depending on equivalent strain rate.[^R0577]
- The Zienkiewicz-Zhu stress-based estimator is not directly recommended for viscoplastic materials because the energy norm choice matters for that behaviour.[^R0577]

# Equations

- $\theta_h = \left[\int_\Omega \frac{1}{2\mu(\dot{\bar\varepsilon})}(\tilde s_h - s_h):(\tilde s_h - s_h)\,dV\right]^{1/2}$ — viscoplastic error indicator; s_h FE deviatoric stress, tilde s_h smoothed, mu viscosity[^R0577]

# Related concepts

- [a posteriori error estimation](/process_design_simulation/posteriori-error-estimation.md)
- [viscoplastic material](/plasticity/viscoplastic-material.md)

[^R0577]: Chapter 12: recent research topics - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 9, 12
