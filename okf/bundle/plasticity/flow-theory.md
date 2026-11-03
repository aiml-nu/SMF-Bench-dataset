---
type: Model
title: flow theory
description: Incremental plasticity theory in which plastic strain increments follow from the stress state and a smooth yield surface, used as the alternative to deformation theory in sheet forming analysis.
tags:
- plasticity
- flow theory
- yield surface
- incremental
- necking
- formability
sources:
- id: R0455
  resource: /references/R0455.md
  title: Friction and Lubrication in Sheet Metal Forming
- id: R0456
  resource: /references/R0456.md
  title: Drawbead Forces in Sheet Metal Forming
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Flow theory is an incremental plasticity theory in which plastic strain increments follow from the stress state and the yield surface, with the increments taken along the normal to the yield surface. It is the basis of the incremental finite element methods discussed and is the alternative to deformation theory in sheet forming analysis. [^R0456][^R0455]

# Key facts

### Limit strains and bifurcation
- With a smooth yield surface, flow theory predicts far too high limit strains in biaxial tension, and this was considered unlikely to describe localized necking for proportional strain ratio p > 0. [^R0456]
- Flow theory bifurcation predictions greatly exceed deformation theory predictions for biaxial tension, which the author attributes to straining being far into the plastic range. [^R0456]

### Numerical formulation
- The incremental rigid-plastic and elastic-plastic formulations discussed follow flow theory, which handles unloading and reloading naturally in each increment. [^R0455]

### Status relative to deformation theory
- Flow theory and deformation theory give different results, and the choice between them remains unresolved for sheet forming. [^R0456]

# Practical guidance
- Flow theory is noted to overpredict formability in biaxial tension and to show strong imperfection sensitivity. [^R0456]

# Related concepts

- [deformation theory](/plasticity/deformation-theory.md)
- [elastic-viscoplastic analysis](/process_design_simulation/elastic-viscoplastic-analysis.md)
- [forming limit curve](/formability_failure/forming-limit-curve.md)
- [imperfection sensitivity](/formability_failure/imperfection-sensitivity.md)
- [yield surface](/plasticity/yield-surface.md)

[^R0455]: Friction and Lubrication in Sheet Metal Forming (1978), p. 401, 402
[^R0456]: Drawbead Forces in Sheet Metal Forming (1978), p. 156, 158, 159, 405
