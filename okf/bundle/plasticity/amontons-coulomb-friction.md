---
type: Model
title: amontons law of friction
description: 'Amontons-Coulomb friction law: friction force scales linearly with normal load through a constant coefficient of friction, linked to sticking at real contact spots.'
tags:
- friction
- amontons-coulomb
- contact mechanics
- coefficient of friction
- interfacial shear
- bowden-tabor
aliases:
- amontons-coulomb friction
sources:
- id: R0020
  resource: /references/R0020.md
  title: Empirical relationship between interfacial shear stress and contact pressure in micro- and macro-scale friction
- id: R0365
  resource: /references/R0365.md
  title: The influence of strain hardening and surface flank angles on asperity flattening under subsurface deformation at low normal pressures
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The Amontons-Coulomb law states that friction force is proportional to the applied normal load, with the coefficient of friction as the constant of proportionality. Coulomb's version adds an adhesive term. Bowden and Tabor attributed the law to sticking friction at individual real contact points, which ties friction directly to the real contact area. The classical law is tested in the source paper for whether its shear-stress form holds across scales.

# Key facts

### Law and its form
- Friction force is linear in applied normal load, with the coefficient of friction as the proportionality constant; Coulomb's version adds an adhesive term [^R0020]
- Sticking friction at individual real contact points leads to the Amontons-Coulomb law, so friction is directly linked to the real contact area [^R0365]

### Interfacial shear stress
- Combining Amontons' law with Bowden-Tabor theory gives interfacial shear stress equal to the coefficient of friction times average contact pressure [^R0020]

### Experimental support
- Experiments on stainless steel in vapor phase lubrication and on MoS2 at micro scale support proportionality of kinetic interfacial shear stress to average contact pressure, with a slope close to the coefficient of friction [^R0020]
- This proportionality holds provided wear is absent and adhesion is small [^R0020]

# Equations
- $F_f = \mu \cdot F_N$, where $F_f$ is the friction force, $\mu$ is the coefficient of friction, and $F_N$ is the normal load [^R0020]
- $\tau = \mu \cdot P_{avg}$, where $\tau$ is the interfacial shear stress, $\mu$ is the coefficient of friction, and $P_{avg}$ is the average contact pressure [^R0020]

# Practical guidance
- Proportionality of shear stress to contact pressure is reported as valid only when wear is absent and adhesion is small [^R0020]

# Related concepts

- [coefficient of friction](/tribology/coefficient-of-friction.md)
- [interfacial shear stress](/plasticity/interfacial-shear-stress.md)
- [average contact pressure](/plasticity/average-contact-pressure.md)
- [real contact area](/tribology/real-contact-area.md)
- [adhesion in friction](/plasticity/adhesion-in-friction.md)
- [asperity flattening](/tribology/asperity-flattening.md)
- [friction](/tribology/friction.md)

[^R0020]: Empirical relationship between interfacial shear stress and contact pressure in micro- and macro-scale friction (2021), p. 1, 3, 4, 15, 21, 22
[^R0365]: The influence of strain hardening and surface flank angles on asperity flattening under subsurface deformation at low normal pressures (2022), p. 2
