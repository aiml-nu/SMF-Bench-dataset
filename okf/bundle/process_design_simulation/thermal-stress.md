---
type: Phenomenon
title: thermal stress
description: Stress that develops in a structure when temperature changes cause thermal expansion or contraction that is restrained, typically computed by coupling heat transfer with solid mechanics.
tags:
- thermal stress
- thermoelasticity
- heat transfer
- coupled analysis
- thermal expansion
- solid mechanics
sources:
- id: R0077
  resource: /references/R0077.md
  title: Structural Mechanics Module User's Guide
- id: R0124
  resource: /references/R0124.md
  title: 'Plane Stress vs Plane Strain: What They Are & When to Use'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Thermal stress is stress induced in a structure by temperature-driven thermal expansion or contraction, arising when a constrained material changes temperature and is prevented from freely deforming. It is commonly computed by coupling heat transfer analysis to solid mechanics, with the temperature field acting as a thermal load. [^R0077][^R0124]

# Key facts

### Coupling and loading
- Temperature from the heat transfer solution acts as a thermal load on the solid mechanics model, causing thermal expansion. [^R0077]
- Stress arises when a material undergoes a temperature change and expansion or contraction is restricted. [^R0124]

### Transient analysis assumptions
- In a transient thermal stress study, mass effects are neglected, under the assumption that the structural time scale is much smaller than the thermal time scale. [^R0077]
- Thermoelastic damping is included only when structural transient behavior is set to include inertial terms. [^R0077]

### Example
- For a constrained steel rod, the thermal stress depends on the modulus of elasticity, the coefficient of thermal expansion, and the temperature change. [^R0124]

# Equations
- $\sigma_{th} = E\,\alpha\,\Delta T$ — thermal stress for a case with no free deformation [^R0124]; $\sigma_{th}$ is thermal stress, $E$ is modulus of elasticity, $\alpha$ is coefficient of thermal expansion, and $\Delta T$ is temperature change.

# Practical guidance
- In transient thermal stress studies, mass effects may be neglected when the structural time scale is much smaller than the thermal time scale. [^R0077]

# Related concepts

- [thermal expansion](/rate_temperature/thermal-expansion.md)
- [thermoelastic damping](/rate_temperature/thermoelastic-damping.md)
- [stress](/plasticity/stress.md)
- [young's modulus](/plasticity/young-s-modulus.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 20, 820, 823
[^R0124]: Plane Stress vs Plane Strain: What They Are & When to Use (2025), p. 12
