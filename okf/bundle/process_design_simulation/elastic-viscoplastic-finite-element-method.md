---
type: Model
title: elastic-viscoplastic finite element method
description: Finite element formulation for sheet stretching that includes viscoplastic (rate-dependent) strains, using membrane elements and incremental nodal velocities with contact constraints from the punch and die.
tags: []
sources:
- id: R0456
  resource: /references/R0456.md
  title: Drawbead Forces in Sheet Metal Forming
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Finite element formulation for sheet stretching that includes viscoplastic (rate-dependent) strains, using membrane elements and incremental nodal velocities with contact constraints from the punch and die.

# Key facts

- The elastic-viscoplastic finite element procedure starts from the virtual work theorem and yields a global stiffness equation KU = F(vp) + F, where U is the nodal velocity vector and F(vp) is a viscoplastic force-rate vector.[^R0456]
- The stiffness matrix is reformulated completely at every time step, even when no new nodes contact the punch or die, because incremental rotations and stresses are large.[^R0456]
- Time steps are chosen so the peak strain advances by about one percent per step, and an additional criterion limits the incremental effective stress so that max(sigma_e) times the step is at most 0.003 times K.[^R0456]
- Roughly 20 mesh points under the punch and die radii was found sufficient for spatial accuracy; the elastic-viscoplastic calculation costs about 10 to 15 times an elastic-plastic calculation.[^R0456]

# Equations

- $K^e = h_0 \int (H^T D H) dA_0 - 2h_0 \int (H_1^T T_1 H_1) dA_0 + h_0 \int (B_1^T T_1 B_1 - H_2^T T_2 H_2) dA_0$ — Elemental stiffness matrix; H are strain-displacement matrices, D the elastic-type constitutive matrix, T1 and T2 the current stresses, B1 a geometric matrix, h0 the initial thickness, A0 the initial area.[^R0456]
- $KU = F^{(vp)} + F$ — Global stiffness equation; K global stiffness matrix, U global nodal velocity vector, F(vp) viscoplastic force-rate vector, F nodal force-rate vector from surface loads.[^R0456]

# Related concepts

- [viscoplasticity](/rate_temperature/viscoplasticity.md)
- [overstress model](/rate_temperature/overstress-model.md)
- [punch stretching](/formability_failure/punch-stretching.md)
- [coefficient of friction](/tribology/coefficient-of-friction.md)

[^R0456]: Drawbead Forces in Sheet Metal Forming (1978), p. 387, 388, 389, 393, 398, 399
