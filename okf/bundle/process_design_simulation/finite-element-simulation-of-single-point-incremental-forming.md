---
type: Process
title: finite element simulation of single point incremental forming
description: Numerical finite element simulation of single point incremental forming, covering the sources of computational difficulty and the modelling choices that affect force and geometry predictions.
tags:
- spif
- finite element
- incremental forming
- simulation
- hardening law
- contact nonlinearity
sources:
- id: R0497
  resource: /references/R0497.md
  title: 'Single point incremental forming: An assessment of the progress and technology trends from 2005 to 2015'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Finite element simulation of single point incremental forming (SPIF) models the sheet deformation produced by a moving tool. Numerical modelling of SPIF is computationally demanding because of contact nonlinearity and non-monotonic strain paths. Choices of material model, time integration, element type and tool-sheet interaction strongly affect predicted forces and geometry.

# Key facts

### Sources of difficulty
- SPIF simulation is computationally demanding due to high nonlinearity from the small, constantly changing tool-sheet contact area, nonlinear material behaviour and non-monotonic strain paths. [^R0497]
- Accurate prediction of forming forces matters for safe use of machinery, especially when adapted machines not designed for SPIF are used. [^R0497]

### Modelling choices
- In displacement-controlled forming, strains are largely independent of the adopted hardening law, whereas forming force prediction depends more on the hardening law than on the choice of yield criterion. [^R0497]
- Highest force-prediction accuracy was obtained with solid elements, a fine mesh, von Mises yield locus and mixed isotropic-kinematic hardening. [^R0497]
- The material parameter set cannot be chosen independently of element type. [^R0497]

### Computation time
- Simulation has been reported to reduce computation time from days and weeks to a few hours, while regression-based models run in minutes. [^R0497]

# Practical guidance
- For force prediction, select solid elements, a fine mesh, a von Mises yield locus and mixed isotropic-kinematic hardening, and choose the material parameters together with the element type. [^R0497]
- Use displacement-controlled forming when strain predictions must be insensitive to the hardening law. [^R0497]

# Related concepts

- [hardening law](/hardening_microstructure/hardening-law.md)
- [explicit and implicit time integration](/process_design_simulation/explicit-and-implicit-time-integration.md)
- [tool path](/process_design_simulation/tool-path.md)
- [springback](/springback_residual/springback.md)

[^R0497]: Single point incremental forming: An assessment of the progress and technology trends from 2005 to 2015 (2017), p. 19, 20, 22, 29
