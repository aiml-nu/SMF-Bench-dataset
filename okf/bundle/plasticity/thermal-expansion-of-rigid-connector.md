---
type: Property
title: thermal expansion of rigid connector
description: Thermal strain prescribed in a rigid connector from temperature, expansion coefficient and reference temperature in the structural mechanics module.
tags: []
sources:
- id: R0077
  resource: /references/R0077.md
  title: Structural Mechanics Module User's Guide
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Thermal strain prescribed in a rigid connector from temperature, expansion coefficient and reference temperature in the structural mechanics module.

# Key facts

- The thermal strain of a rigid connector is computed from the coefficient of thermal expansion, the temperature and a strain-free reference temperature, as strain = alpha times (T minus Tref).[^R0077]
- Inherit from boundary should only be used when temperature and expansion coefficient have no spatial variation and the virtual material has the same expansion as the domain.[^R0077]
- Temperature used for a rigid connector cannot be a computed temperature distribution; any spatial variation must be an explicit function of material frame coordinates.[^R0077]

# Equations

- $\varepsilon_{th} = \alpha (T - T_{ref})$ — Thermal strain; alpha is coefficient of thermal expansion, T temperature, Tref strain-free reference temperature[^R0077]

# Related concepts

- [thermal strain](/rate_temperature/thermal-strain.md)
- [coefficient of thermal expansion](/rate_temperature/coefficient-of-thermal-expansion.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 665, 666
