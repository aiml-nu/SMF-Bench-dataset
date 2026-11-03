---
type: Phenomenon
title: sticking friction
description: Friction condition in which the material surface sticks to the tool surface so no relative sliding occurs, and friction stress is a fraction of the material shear strength.
tags:
- friction
- tribology
- extrusion
- rolling
- tresca friction
- sticking
sources:
- id: R0317
  resource: /references/R0317.md
  title: 'Applied Metal Forming: Including FEM Analysis'
- id: R0555
  resource: /references/R0555.md
  title: 'Chapter 1: mathematical background - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Sticking friction is a friction condition in which the material surface moves with the tool surface, so there is no relative sliding at the interface. The friction is strong enough that the surface layer is retained against the die, container or roll. It is also described as Tresca-type friction, where the friction stress is a fraction of the material shear strength. [^R0317][^R0555]

# Key facts

### Extrusion
- In unlubricated hot aluminium billet extrusion, sticking friction between billet and container wall causes the surface layers to be retained against the wall. [^R0317]
- Sticking friction keeps the peripheral layer in place, where it is scraped off by the advancing ram. [^R0317]
- Grid pattern experiments showed sticking along the container cylinder face, with a small sliding zone near the periphery of the ram head. [^R0317]
- The billet surface does not slide over the tool, so the peripheral layer is retained and sheared in the billet. [^R0317]

### Rolling
- With sticking friction, a material particle entering the roll gap accelerates immediately to roll surface speed and holds that speed through the gap. [^R0317]

### Friction model
- Sticking or Tresca friction sets the friction stress to a friction factor m times the material shear strength. [^R0555]
- For a Tresca yield function, the shear strength is half the yield stress. [^R0555]

# Equations
- $\tau_F=-m\tau_{max}\frac{\Delta v}{\|\Delta v\|}$, Tresca friction, where $\tau_F$ is the friction stress, $m$ is the friction factor, $\tau_{max}$ is the material shear strength, and $\Delta v$ is the sliding velocity. [^R0555]

# Related concepts

- [tresca friction](/tribology/tresca-friction.md)
- [shear zone in extrusion](/plasticity/shear-zone-in-extrusion.md)
- [surface ring pattern friction test](/testing_characterisation/surface-ring-pattern-friction-test.md)
- [friction factor](/tribology/friction-factor.md)
- [metal flow in extrusion](/process_design_simulation/metal-flow-in-extrusion.md)
- [flat rolling](/plasticity/flat-rolling.md)
- [coulomb friction](/tribology/coulomb-friction.md)
- [friction coefficient](/tribology/friction-coefficient.md)

[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 202, 340, 351, 377
[^R0555]: Chapter 1: mathematical background - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 16
