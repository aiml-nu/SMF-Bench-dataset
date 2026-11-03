---
type: Model
title: instability condition for tension
description: Condition under which the load in a tensile test reaches a maximum and necking starts, classically derived assuming incompressible plastic flow.
tags: []
sources:
- id: R0335
  resource: /references/R0335.md
  title: Condition for transition to an unstable state (necking) of a specimen in tension
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Condition under which the load in a tensile test reaches a maximum and necking starts, classically derived assuming incompressible plastic flow.

# Key facts

- Under the incompressibility assumption, the maximum load condition reduces to the slope of true stress versus logarithmic strain equal to the true stress.[^R0335]
- The classical incompressible condition is not justified in the neck region because pores and micro-cracks make the material compressible.[^R0335]
- For a compressible material the maximum point on the stress-strain curve shifts within the instability region, while for an incompressible material the maximum point is fixed.[^R0335]

# Equations

- $\frac{d\sigma}{d\varepsilon} = \sigma$ — Incompressible necking condition: sigma is true stress and epsilon is logarithmic strain; the hardening rate equals the true stress.[^R0335]
- $\frac{d\sigma}{d\varepsilon} = 2\nu\sigma$ — Necking condition for a compressible material with constant lateral deformation coefficient nu (nu = 0.5 gives the incompressible case).[^R0335]

# Related concepts

- [necking](/formability_failure/necking.md)
- [lateral deformation coefficient](/plasticity/lateral-deformation-coefficient.md)
- [work hardening](/hardening_microstructure/work-hardening.md)

[^R0335]: Condition for transition to an unstable state (necking) of a specimen in tension (2018), p. 1, 2, 3, 4, 5
