---
type: Property
title: instantaneous cohesive length
description: Length scale borrowed from fracture mechanics that characterises the extent of slip at a corner and decides whether slip is small-scale or large-scale.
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

Length scale borrowed from fracture mechanics that characterises the extent of slip at a corner and decides whether slip is small-scale or large-scale.

# Key facts

- When the ratio of instantaneous cohesive length to geometric length is small, a portion of the elastic field keeps the corner singularity; when large, stresses are nearly uniform over much of the interface.[^R0021]
- The instantaneous cohesive length grows as the extent of slip increases, and large-scale slip occurs when no singular region remains.[^R0021]
- Larger cohesive-length scales reduce the sensitivity of slip predictions to the local corner geometry.[^R0021]

# Equations

- $\xi_{II} = \frac{\bar{E}^{*}}{\hat{\tau}} \delta_s$ — Instantaneous cohesive length for slip with critical shear stress; E-bar-star is effective modulus, tau-hat is shear strength, delta_s is slip distance at crack tip[^R0021]

# Related concepts

- [cohesive zone model](/formability_failure/cohesive-zone-model.md)
- [interfacial shear strength](/tribology/interfacial-shear-strength.md)
- [partial slip](/tribology/partial-slip.md)
- [stress singularity at corner](/plasticity/stress-singularity-at-corner.md)

[^R0021]: Slip and wear at a corner with Coulomb friction and an interfacial strength (2015), p. 1, 4, 7, 8, 9
