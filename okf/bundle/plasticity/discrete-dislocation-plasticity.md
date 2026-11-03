---
type: Model
title: discrete dislocation plasticity
description: Discrete dislocation plasticity is a mesoscale simulation method that explicitly represents individual dislocations to compute plastic stress-strain response and dislocation structure evolution.
tags:
- dislocations
- plasticity
- mesoscale
- simulation
- micro-scale sliding
- indentation
sources:
- id: R0004
  resource: /references/R0004.md
  title: Modeling Near-Crack-Tip Plasticity From Nano- to Micro-Scales
- id: R0005
  resource: /references/R0005.md
  title: On the Origin of Plasticity-Induced Microstructure Change under Sliding Contacts
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Discrete dislocation plasticity (DDP) is a mesoscale simulation approach that explicitly models individual dislocations in a crystal. It predicts the plastic stress-strain response and the evolution of dislocation structure as part of solving the boundary value problem [^R0004][^R0005]. It is used to study micro-scale sliding and indentation of single crystals, including contacts too small for conventional continuum plasticity [^R0005].

# Key facts

### Representation of dislocations
- Dislocations are discrete entities with a displacement discontinuity equal to the Burgers vector magnitude; fields outside the core are given by elasticity solutions [^R0004].
- In two-dimensional DDP, dislocations are point defects constrained to move on prescribed slip planes, which gives qualitative results [^R0004].
- The planar isotropic isothermal DDP formulation used edge dislocations nucleated from randomly distributed Frank-Read sources in an initially dislocation-free FCC crystal under plane strain [^R0005].

### Boundary conditions
- Finite geometry is handled by superposing the infinite-domain dislocation field with a finite element corrective field that enforces free surface conditions [^R0004].
- Boundary conditions are satisfied by superposing the analytical dislocation field in an infinite elastic medium with a finite element correction field [^R0005].

# Practical guidance
- Use two-dimensional DDP only when qualitative results are acceptable, since dislocations are restricted to prescribed slip planes [^R0004].

# Related concepts

- [peach-koehler force](/plasticity/peach-koehler-force.md)
- [superposition method for dislocation simulation](/process_design_simulation/superposition-method-for-dislocation-simulation.md)
- [subcell dislocation structure](/hardening_microstructure/subcell-dislocation-structure.md)
- [dislocation source density](/hardening_microstructure/dislocation-source-density.md)
- [plane strain](/plasticity/plane-strain.md)
- [sliding contact](/tribology/sliding-contact.md)

[^R0004]: Modeling Near-Crack-Tip Plasticity From Nano- to Micro-Scales (2010), p. 9, 10, 11
[^R0005]: On the Origin of Plasticity-Induced Microstructure Change under Sliding Contacts (2022), p. 2, 5
