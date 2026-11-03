---
type: Phenomenon
title: plastic deformation
description: Permanent shape change of a metal that remains after the applied stress is removed, caused by dislocation motion once the yield condition is exceeded.
tags:
- plastic deformation
- dislocations
- yield
- metal forming
- slip
- residual stress
sources:
- id: R0031
  resource: /references/R0031.md
  title: 'Manufacturing Science-I, Unit-3: Metal Forming Process'
- id: R0036
  resource: /references/R0036.md
  title: Lecture 4 - Yield Criteria
- id: R0304
  resource: /references/R0304.md
  title: A Review on Residual Stresses in Field of Design and Its Role in Failure Criteria
- id: R0317
  resource: /references/R0317.md
  title: 'Applied Metal Forming: Including FEM Analysis'
- id: R0370
  resource: /references/R0370.md
  title: Ductility in Metals
- id: R0403
  resource: /references/R0403.md
  title: 'Metal Forming Processes: Fundamentals (Z. Huda)'
- id: R0485
  resource: /references/R0485.md
  title: '2.008 (S25) Lecture 20: Metal Deforming: Forging, Extrusion, Sheet Metal: Processes and Equipment'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Plastic deformation is the permanent shape change of a material that persists after the external load is removed. In metals it occurs once the yield condition is exceeded and is caused by dislocation motion along densely packed crystal planes. It is the basis of all metal forming processes.

# Key facts

### Occurrence and conditions
- Plastic deformation is permanent and persists after the external load is removed; in crystalline materials it occurs at temperatures above about 0.4 of the absolute melting temperature [^R0031]
- It depends on stress, temperature and rate of straining, and the stress may be tensile, compressive or shear [^R0031]
- Elevated temperature makes a metal easier to deform plastically [^R0485][^R0036]
- Plastic deformation increases with strain [^R0036][^R0317]

### Mechanisms
- Plastic deformation proceeds by slip and twinning, which makes processes such as rolling and forging possible [^R0031]
- On the atomic scale, plastic deformation of metals is caused by dislocations that are generated during deformation and move along densely packed atomic planes [^R0317]
- New dislocations form during cold forming, so dislocation density rises with strain [^R0317]
- Plastic deformation by slip occurs along specified slip planes, which are the crystallographic planes with the closest atomic packing [^R0403]
- Plastic deformation in real materials is never fully homogeneous; it proceeds by movement of dislocations through the crystallites [^R0304]
- In polymers plastic flow occurs mainly by sliding of long chains, and in clays by sliding of flakes separated by thin water films, not by dislocations [^R0317]

### Reversibility and energy
- Plastic deformations are irreversible, so the energy stored in deformation remains after the load is removed, unlike elastic deformation which is fully recovered [^R0403]
- In the elastic region, atomic bonds stretch like springs and the deformation is reversible; in the plastic region, dislocation motion gives irreversible permanent deformation [^R0370]
- Once the yield condition is reached, part of the deformation is permanent and cannot be recovered even after complete stress removal [^R0036]

### Forming and residual stress
- Forming is shaping a part by plastic deformation where the applied stresses exceed the yield strength; it is economical because no material is lost [^R0031]
- Forming requires elastic-to-plastic deformation so that the part keeps its permanent shape [^R0485]
- Non-uniform plastic deformation in a homogeneous body produces residual strains, and it is a main origin of residual stress [^R0304][^R0317]

### Limits
- Cast irons with carbon above about 1.7% can form continuous cementite films at grain boundaries, making them too brittle to deform plastically without fracture [^R0317]

# Equations
- Yield condition: plastic flow begins when the applied stress exceeds the yield strength $\sigma > \sigma_y$, where $\sigma$ is the applied stress and $\sigma_y$ is the yield strength [^R0031]
- Temperature threshold for plastic deformation in crystalline materials: $T > 0.4\,T_m$, where $T$ is the absolute temperature and $T_m$ is the absolute melting temperature [^R0031]

# Practical guidance
- Raise the temperature to make a metal easier to deform plastically [^R0485]
- Keep the applied stress above the yield strength so that the shape change is permanent and the part keeps its formed shape [^R0031][^R0485]

# Related concepts

- [elastic deformation](/plasticity/elastic-deformation.md)
- [dislocation](/hardening_microstructure/dislocation.md)
- [strain hardening](/hardening_microstructure/strain-hardening.md)
- [cold working](/hardening_microstructure/cold-working.md)
- [hot working](/hardening_microstructure/hot-working.md)
- [yield criterion](/plasticity/yield-criterion.md)
- [residual stress](/springback_residual/residual-stress.md)
- [springback](/springback_residual/springback.md)
- [work hardening](/hardening_microstructure/work-hardening.md)
- [continuum mechanics](/plasticity/continuum-mechanics.md)
- [slip system](/plasticity/slip-system.md)
- [yield strength](/plasticity/yield-strength.md)

[^R0031]: Manufacturing Science-I, Unit-3: Metal Forming Process (2020), p. 1
[^R0036]: Lecture 4 - Yield Criteria (), p. 2
[^R0304]: A Review on Residual Stresses in Field of Design and Its Role in Failure Criteria (2018), p. 5
[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 15, 16
[^R0370]: Ductility in Metals (2016), p. 1, 3
[^R0403]: Metal Forming Processes: Fundamentals (Z. Huda) (2024), p. 14, 17, 18, 19
[^R0485]: 2.008 (S25) Lecture 20: Metal Deforming: Forging, Extrusion, Sheet Metal: Processes and Equipment (2025), p. 6, 7
