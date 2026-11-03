---
type: Property
title: energy dissipation
description: Energy dissipated irreversibly in a material or contact through creep, plasticity, viscoelasticity, viscoplasticity, damping, or sliding hysteresis and asperity deformation.
tags:
- energy dissipation
- plasticity
- wear
- hysteresis
- viscoplasticity
- sheet metal forming
sources:
- id: R0028
  resource: /references/R0028.md
  title: 'Characterization and Modeling of Friction and Wear: An Overview'
- id: R0077
  resource: /references/R0077.md
  title: Structural Mechanics Module User's Guide
- id: R0317
  resource: /references/R0317.md
  title: 'Applied Metal Forming: Including FEM Analysis'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Energy dissipation is the portion of mechanical energy converted irreversibly into other forms during deformation. It arises from creep, plasticity, viscoelasticity, viscoplasticity, and damping, and in sliding contact from hysteresis and asperity deformation. In time-dependent analyses it can be computed and stored by the Solid Mechanics interface.

# Key facts

### Computation in time-dependent analyses
- Selecting Calculate dissipated energy computes the energy dissipated by creep, plasticity, viscoplasticity, viscoelasticity, or damping; doing so adds extra degrees of freedom to the model [^R0077]
- Dissipation variables are reported as energy density in J/m3 and as global totals in J, with the total obtained by integrating the density over the domain [^R0077]

### Plastic work
- Energy dissipation per unit volume in plastic deformation equals the integral of effective stress with respect to effective strain [^R0317]

### Link to wear
- Energy dissipation was correlated with wear evolution [^R0028]
- In tests, wear volume scales quasi-linearly with dissipated energy [^R0028]

# Equations
- Plastic energy dissipation per unit volume: $U=\int_{\varepsilon_a}^{\varepsilon_b}\bar\sigma\,d\bar\varepsilon$, where $U$ is the energy per unit volume, $\bar\sigma$ is the effective stress, $\bar\varepsilon$ is the effective strain, and $\varepsilon_a$, $\varepsilon_b$ are the integration limits in effective strain [^R0317]

# Related concepts

- [wear](/tribology/wear.md)
- [hysteresis](/tribology/hysteresis.md)
- [total plastic dissipation](/testing_characterisation/total-plastic-dissipation.md)
- [creep dissipation density](/rate_temperature/creep-dissipation-density.md)
- [mechanical damping](/rate_temperature/mechanical-damping.md)
- [effective stress](/plasticity/effective-stress.md)
- [effective strain](/plasticity/effective-strain.md)

[^R0028]: Characterization and Modeling of Friction and Wear: An Overview (2011), p. 1, 10
[^R0077]: Structural Mechanics Module User's Guide (2017), p. 412, 413, 436, 437
[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 81, 82
