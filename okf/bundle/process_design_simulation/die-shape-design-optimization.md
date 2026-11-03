---
type: Operation
title: die shape design optimization
description: Adjusting the rigid die surface geometry, via gradient-based optimization with design sensitivities, so the stamped and springed-back workpiece matches a desired shape.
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

Adjusting the rigid die surface geometry, via gradient-based optimization with design sensitivities, so the stamped and springed-back workpiece matches a desired shape.

# Key facts

- The die shape is the design variable because the workpiece geometry is fixed; the workpiece shape after spring-back is matched by changing the rigid die shape.[^R0153]
- In the example, the die surface was described by cubic spline curves whose control point locations (18 parameters, each bounded between -2 and 2) were the design variables.[^R0153]
- The objective was to minimize the sum of squared normal distances between the springed-back workpiece bottom surface and the desired shape; the optimum reduced this cost by up to about 10 per cent while effective plastic strain constraints stayed at their initial levels.[^R0153]
- Sequential quadratic programming converged in eight iterations, with the optimum increasing die curvature around the concave regions to compensate spring-back.[^R0153]

# Equations

- $\min G \quad \text{s.t.} \quad \bar{\epsilon}^p_i \le 0.13,\ -2 \le u_j \le 2$ — Optimization problem: minimize shape error G subject to effective plastic strain limits at selected particles and bounds on the 18 die design parameters u_j.[^R0153]

# Related concepts

- [design sensitivity analysis](/process_design_simulation/design-sensitivity-analysis.md)
- [spring-back](/springback_residual/spring-back.md)
- [effective plastic strain](/hardening_microstructure/effective-plastic-strain.md)
- [meshfree method](/process_design_simulation/meshfree-method.md)

[^R0153]: Die shape design optimization of sheet metal stamping process using meshfree method (2001), p. 2, 15, 16, 18, 19
