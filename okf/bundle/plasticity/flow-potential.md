---
type: Model
title: flow potential
description: A scalar potential whose stress derivatives give macroscopic inelastic strain rate components, with a firmer theoretical basis than the creep potential.
tags:
- flow potential
- plasticity
- crystal plasticity
- constitutive model
- convexity
- sheet metal forming
sources:
- id: R0281
  resource: /references/R0281.md
  title: On the Structure of Stress-Strain Relations for Time-Dependent Plastic Deformation in Metals
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The flow potential is a scalar function of stress whose derivatives with respect to stress give the macroscopic inelastic strain rate components at a given slipped state. It unifies time-dependent and time-independent plasticity and is described as having a firm theoretical basis for polycrystalline and crystal plasticity. Its theoretical footing is stronger than that of the stationary creep potential.[^R0281]

# Key facts

### Theoretical basis
- A firm basis, comparable to the one available for the flow potential, is absent for a stationary creep potential, so the flow potential is on stronger theoretical ground.[^R0281]
- Linear viscoelasticity and time-independent plasticity are limiting cases of the flow potential framework.[^R0281]

### Conditions and form
- At a given slipped state, the macroscopic inelastic strain rate components can be derived as derivatives of a scalar flow potential with respect to stress, provided the slip rate on each system depends on stress only through the resolved shear stress.[^R0281]

### Geometry
- Constant flow potential surfaces in stress space are convex, and the strain rate is normal to them. This follows from a plastic work rate inequality that holds when the shear rate is a nondecreasing function of resolved shear stress.[^R0281]

### History dependence
- The flow potential depends on prior deformation history, so its surfaces translate and change with history, consistent with Bauschinger and strain-recovery effects.[^R0281]

# Equations
- $\dot{\epsilon}^{p}_{ij}=\frac{\partial \Omega(\sigma)}{\partial \sigma_{ij}}$, where $\dot{\epsilon}^{p}_{ij}$ is the inelastic (plastic) strain rate component, $\Omega$ is the flow potential at the current slipped state, $\sigma_{ij}$ is the stress component, and $\epsilon^p$ is the macroscopic inelastic strain.[^R0281]

# Related concepts

- [stationary creep potential](/hardening_microstructure/stationary-creep-potential.md)
- [associated flow rule](/plasticity/associated-flow-rule.md)
- [strain rate sensitivity](/rate_temperature/strain-rate-sensitivity.md)
- [bauschinger effect](/hardening_microstructure/bauschinger-effect.md)
- [linear viscoelasticity](/rate_temperature/linear-viscoelasticity.md)
- [resolved shear stress](/plasticity/resolved-shear-stress.md)

[^R0281]: On the Structure of Stress-Strain Relations for Time-Dependent Plastic Deformation in Metals (1970), p. 1, 4, 5, 6, 7, 10
