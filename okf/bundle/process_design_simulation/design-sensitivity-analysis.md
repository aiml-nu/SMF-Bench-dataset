---
type: Model
title: design sensitivity analysis
description: Computation of derivatives of the simulated response (displacements, stresses, plastic strains, contact forces) with respect to die shape parameters, used to drive optimization.
tags: []
sources:
- id: R0153
  resource: /references/R0153.md
  title: Die shape design optimization of sheet metal stamping process using meshfree method
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Computation of derivatives of the simulated response (displacements, stresses, plastic strains, contact forces) with respect to die shape parameters, used to drive optimization.

# Key facts

- The sensitivity equation can use the same tangent stiffness matrix as the response analysis when linearization is done consistently, so it is solved at each converged load step without iteration.[^R0153]
- For 18 design parameters the sensitivity analysis took 2350 s, under 5 per cent of the response analysis time (2843 s) per design parameter, because it reuses the decomposed stiffness matrix.[^R0153]
- Sensitivities from the proposed method agreed with forward finite difference results to within about 0.1 per cent for most performance measures.[^R0153]
- The die shape sensitivity is a sizing-type problem in the strict sense because the integration domain of the workpiece is fixed and the die shape change enters through the contact variational form.[^R0153]

# Related concepts

- [die shape design optimization](/process_design_simulation/die-shape-design-optimization.md)
- [tangent stiffness matrix](/process_design_simulation/tangent-stiffness-matrix.md)
- [finite element method](/process_design_simulation/finite-element-method.md)

[^R0153]: Die shape design optimization of sheet metal stamping process using meshfree method (2001), p. 2, 3, 6, 9, 16, 17
