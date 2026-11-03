---
type: Operation
title: penalty method contact
description: Enforcement of the workpiece-die contact constraint by adding penalty energy proportional to gap violation and slip, avoiding explicit Lagrange multipliers.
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

Enforcement of the workpiece-die contact constraint by adding penalty energy proportional to gap violation and slip, avoiding explicit Lagrange multipliers.

# Key facts

- The normal contact condition is imposed by penalizing the gap between workpiece boundary and rigid die surface, and tangential slip is penalized using slip between consecutive time steps.[^R0153]
- The contact problem was formulated as a variational inequality approximated by the penalty method.[^R0153]

# Related concepts

- [coulomb friction](/tribology/coulomb-friction.md)
- [design sensitivity analysis](/process_design_simulation/design-sensitivity-analysis.md)

[^R0153]: Die shape design optimization of sheet metal stamping process using meshfree method (2001), p. 3, 10
