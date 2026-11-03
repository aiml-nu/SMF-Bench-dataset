---
type: Operation
title: superposition method for dislocation simulation
description: Approach that adds a finite element corrective solution to the analytical infinite-domain dislocation field to satisfy finite geometry boundary conditions.
tags: []
sources:
- id: R0004
  resource: /references/R0004.md
  title: Modeling Near-Crack-Tip Plasticity From Nano- to Micro-Scales
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Approach that adds a finite element corrective solution to the analytical infinite-domain dislocation field to satisfy finite geometry boundary conditions.

# Key facts

- For complex dislocation distributions the corrective solution is obtained by a finite element boundary value solve, since the material is treated as linear elastic at small strains.[^R0004]

# Equations

- $u = u_{DD} + u_{FE}$ — Total displacement equals the infinite-domain dislocation field plus the finite element corrective field for the actual geometry and boundary conditions.[^R0004]

# Related concepts

- [discrete dislocation plasticity](/plasticity/discrete-dislocation-plasticity.md)
- [finite element method](/process_design_simulation/finite-element-method.md)

[^R0004]: Modeling Near-Crack-Tip Plasticity From Nano- to Micro-Scales (2010), p. 10, 11
