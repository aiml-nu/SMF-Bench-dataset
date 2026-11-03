---
type: Model
title: tresca friction
description: Tresca friction is a friction model in which the interface shear stress is a fixed fraction m of the shear flow stress, independent of sliding velocity.
tags:
- friction
- tresca
- sheet metal forming
- friction factor
- shear stress
- regularization
aliases:
- Tresca friction
sources:
- id: R0317
  resource: /references/R0317.md
  title: 'Applied Metal Forming: Including FEM Analysis'
- id: R0551
  resource: /references/R0551.md
  title: 'Chapter 6: auxiliary equations contact friction and incompressibility - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Tresca friction is a friction model in which the shear stress at the tool-workpiece interface is a fraction m of the shear flow stress. The friction factor m lies between 0 and 1. It is the limit case p = 0 of the viscoplastic (Norton-type) friction law, with constant shear stress magnitude independent of velocity. Because of this limit, it can cause numerical problems and is usually regularized [^R0317][^R0551].

# Key facts

### Definition and range
- The shear friction stress equals a fraction m of the shear flow stress at the interface [^R0317][^R0551].
- The friction factor m is between 0 and 1 [^R0317].

### Special cases
- Against a dead zone the friction stress equals the maximum shear stress of the billet, i.e. m = 1 [^R0317].

### Application in extrusion
- In extrusion at a conical die, the Tresca shear friction stress is given by the same relation with m as the Tresca friction factor [^R0317].

### Numerical behaviour
- Tresca friction is the limit case p = 0 of the viscoplastic friction law [^R0551].
- This limit can produce numerical problems, so the law is regularized [^R0551].

# Equations
- $\tau = \frac{m\bar{\sigma}}{\sqrt{3}}$, where $\tau$ is the Tresca friction shear stress, $m$ is the friction factor (0 to 1), and $\bar{\sigma}$ is the effective (flow) stress [^R0317].

# Practical guidance
- Where the billet sticks to a dead zone, use m = 1 [^R0317].
- Because the p = 0 limit can cause numerical problems, regularize the Tresca law in numerical simulations [^R0551].

# Related concepts

- [sticking friction](/tribology/sticking-friction.md)
- [friction hill](/tribology/friction-hill.md)
- [coulomb friction](/tribology/coulomb-friction.md)
- [flow stress](/plasticity/flow-stress.md)
- [rolling force](/plasticity/rolling-force.md)
- [friction law](/tribology/friction-law.md)

[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 220, 353, 370, 380
[^R0551]: Chapter 6: auxiliary equations contact friction and incompressibility - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 9
