---
type: Model
title: friction law
description: Relation giving the friction shear stress as a function of tangential relative velocity and normal stress, typically of the form tau = -alpha times the unit sliding direction.
tags: []
sources:
- id: R0551
  resource: /references/R0551.md
  title: 'Chapter 6: auxiliary equations contact friction and incompressibility - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Relation giving the friction shear stress as a function of tangential relative velocity and normal stress, typically of the form tau = -alpha times the unit sliding direction.

# Key facts

- The friction shear stress is taken opposite to the tangential relative velocity direction with magnitude alpha that depends on relative velocity and normal stress, and alpha must be positive when contact occurs.[^R0551]
- Friction can be more influential on material flow in forming than a small change in rheology, so its introduction is crucial.[^R0551]
- Normal stress in the friction law requires the global solution; it is taken from the Lagrange multiplier, the previous iteration, or the previous increment.[^R0551]
- For a viscoplastic Norton-like friction law tau = -alpha_f |dv|^p dv/|dv| it derives from a potential; the Tresca law corresponds to p = 0 and is regularized with a small parameter dv0 to avoid numerical problems.[^R0551]

# Equations

- $\tau = -\alpha_f |\Delta v|^p \frac{\Delta v}{|\Delta v|}$ — Viscoplastic (Norton-like) friction law; alpha_f friction coefficient, p exponent, Delta v tangential velocity difference.[^R0551]
- $\tau = -\alpha_f \frac{\Delta v}{(|\Delta v|^2+\Delta v_0^2)^{1/2}}$ — Regularized Tresca friction law; Delta v0 small numerical parameter.[^R0551]

# Related concepts

- [tresca friction](/tribology/tresca-friction.md)
- [penalty method](/process_design_simulation/penalty-method.md)

[^R0551]: Chapter 6: auxiliary equations contact friction and incompressibility - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 1, 7, 8, 9
