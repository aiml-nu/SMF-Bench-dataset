---
type: Phenomenon
title: stress singularity at corner
description: Elastic contact stresses near a corner of a contact grow without limit as the corner is approached, with strength set by geometry and shared by shear and normal stress.
tags: []
sources:
- id: R0021
  resource: /references/R0021.md
  title: Slip and wear at a corner with Coulomb friction and an interfacial strength
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Elastic contact stresses near a corner of a contact grow without limit as the corner is approached, with strength set by geometry and shared by shear and normal stress.

# Key facts

- Along the interface at a right-angled corner in elastic contact, the stresses are singular with exponent about 0.5445 for no slip.[^R0021]
- The ratio of shear to normal stress is constant near a corner with no slip, so either Coulomb slip occurs throughout the singular region or the region sticks completely.[^R0021]

# Equations

- $p(r,\theta) \propto K_I\, r^{-\lambda_I}$ — Normal stress singular component near corner: K_I is mode-I stress-intensity factor, r distance from corner, lambda_I singularity strength[^R0021]

# Related concepts

- [coulomb friction](/tribology/coulomb-friction.md)
- [cohesive zone model](/formability_failure/cohesive-zone-model.md)
- [partial slip](/tribology/partial-slip.md)

[^R0021]: Slip and wear at a corner with Coulomb friction and an interfacial strength (2015), p. 2, 3, 5, 7
