---
type: Model
title: void growth rate
description: Rate of enlargement of voids in a ductile metal under plastic straining, described by Rice-Tracey, Gurson and related porous plasticity models, strongly dependent on stress triaxiality.
tags: []
sources:
- id: R0050
  resource: /references/R0050.md
  title: 'Failure of Metals I: Brittle and Ductile Fracture'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Rate of enlargement of voids in a ductile metal under plastic straining, described by Rice-Tracey, Gurson and related porous plasticity models, strongly dependent on stress triaxiality.

# Key facts

- For a dilute porosity and proportional stressing with constant triaxiality T, the void volume fraction grows exponentially with stress triaxiality, following f = f0 exp(3/(2q) sinh(3T/2) εeq).[^R0050]
- The Tvergaard parameter q is near 1.7 when matching Huang's correction at zero porosity, and lower values (about 1.5 or 1.25) match finite-element cell model results at finite porosity.[^R0050]
- Plastic anisotropy affects void growth through the anisotropy factor h inside the exponential term; materials with h greater than 2 are predicted to resist void enlargement more than isotropic materials.[^R0050]
- The Rice-Tracey equation predicts zero void growth in pure shear and finite growth in tension for a spherical void, but correct low-triaxiality behaviour requires relaxing the spherical void assumption.[^R0050]

# Equations

- $f = f_0 \exp\left(\frac{3}{2q}\sinh\left(\frac{3}{2}T\right)\varepsilon_{eq}\right)$ — Porosity f after equivalent strain, f0 initial porosity, q Tvergaard parameter, T stress triaxiality, epsilon_eq equivalent plastic strain[^R0050]
- $\frac{\dot R}{R} = \frac{q}{2}\sinh\left(\frac{3}{2}\frac{\sigma_m}{\bar\sigma}\right)\dot\varepsilon_{eq}$ — Void radius growth rate, q Tvergaard parameter, sigma_m mean stress, bar sigma flow stress, epsilon_eq equivalent strain rate[^R0050]

# Related concepts

- [stress triaxiality](/formability_failure/stress-triaxiality.md)
- [gurson model](/formability_failure/gurson-model.md)
- [plastic anisotropy](/plasticity/plastic-anisotropy.md)
- [void coalescence](/formability_failure/void-coalescence.md)

[^R0050]: Failure of Metals I: Brittle and Ductile Fracture (2016), p. 51, 52, 56
