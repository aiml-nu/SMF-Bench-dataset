---
type: Model
title: rigid-plastic finite element method
description: A finite element approach that models sheet metal as a rigid-plastic membrane, applied to bulging, punch stretching, deep drawing and spinning simulations.
tags:
- rigid-plastic
- finite element
- sheet forming
- membrane
- simulation
- deep drawing
sources:
- id: R0455
  resource: /references/R0455.md
  title: Friction and Lubrication in Sheet Metal Forming
- id: R0456
  resource: /references/R0456.md
  title: Drawbead Forces in Sheet Metal Forming
- id: R0496
  resource: /references/R0496.md
  title: A review of process advancement of novel metal spinning
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The rigid plastic finite element method is a numerical approach that treats the sheet as a rigid-plastic membrane with a plane stress idealization. It was applied to hydrostatic bulging, punch stretching, deep drawing and spinning. Its variational formulation is solved incrementally, for example via punch head movement.[^R0456]

# Key facts

### Formulation
- The variational formulation used in earlier rigid-plastic analyses is inadequate for sheet forming because of non-uniqueness of deformation mode and large geometry changes.[^R0456]
- Classical variational formulations for rigid-plastic solids are not appropriate for sheet forming because the deformation mode can be nonunique; including work hardening resolves this nonuniqueness.[^R0456]
- In the rigid-plastic formulation the stress increment is not needed: strains are obtained from the variational principle and stresses are then computed, so the calculation can start from a zero stress state.[^R0456]
- Rigid-plastic analysis permits much larger step sizes than elastic-plastic constitutive formulations, but each step is a nonlinear problem solved iteratively, so numerical efficiency is a trade-off.[^R0456]

### Applications and validation
- Solutions for punch stretching agree with finite-difference results for punch load versus travel and thickness strain distributions.[^R0456][^R0455]
- For hydrostatic bulging of a 0.3 mm sheet, the rigid-plastic FEM agrees closely with elasto-plastic FEM after the first pressure step, and is computationally economical with large pressure increments.[^R0455]
- In punch stretching of copper, the rigid-plastic FEM predicted punch load and thickness strain in good agreement with finite-difference results.[^R0455]
- In deep drawing with a hemispherical punch the rigid-plastic FEM agreed well with experiment over the flange but predicted more straining over the punch head than measured when a friction coefficient of 0.04 was used.[^R0456]
- Rigid-plastic finite element analysis was used to simulate rib height, grain size distribution and orientation in ball spun inner-rib tubes.[^R0496]

### Boundary conditions and friction
- The blank holding problem is treated in the plane stress state; the blank holding force is applied as a tangential friction force on the last node at the sheet rim.[^R0456]
- Friction in punch stretching was treated as sticking once an element touches the punch head, and the moving contact boundary requires trial-and-error iteration.[^R0455]

### Numerical settings
- A punch-head increment giving about 0.04 increment of effective strain per step was found optimal, converging in 10 to 15 iterations.[^R0456]

# Equations
- $\bar{\sigma}=\sqrt{\frac{3}{2}\sigma_{ij}'\sigma_{ij}'}$, where $\bar{\sigma}$ is the effective stress and $\sigma_{ij}'$ the deviatoric stress components; used in the rigid-plastic constitutive relations.[^R0455]
- $\delta W = p\,\delta V$, where $\delta W$ is the external work increment, $p$ the pressure and $\delta V$ the increase in enclosed volume; used in hydrostatic bulging.[^R0455]
- $\bar{\sigma}=\sqrt{\frac{1}{2}\left[\ldots\right]}$, the effective stress in the Hill anisotropic membrane formulation, where $R$ is the normal anisotropy parameter (ratio of width to thickness strain in uniaxial tension).[^R0456]

# Practical guidance
- Use a punch-head increment giving about 0.04 effective strain per step, which was found optimal and converged in 10 to 15 iterations.[^R0456]
- Use large pressure increments in hydrostatic bulging to keep the computation economical.[^R0455]

# Related concepts

- [punch stretching](/formability_failure/punch-stretching.md)
- [deep drawing](/process_design_simulation/deep-drawing.md)
- [hydrostatic bulging](/testing_characterisation/hydrostatic-bulging.md)
- [friction coefficient](/tribology/friction-coefficient.md)
- [blank holder force](/tooling_equipment/blank-holder-force.md)
- [strain distribution](/formability_failure/strain-distribution.md)
- [backward ball spinning](/process_design_simulation/backward-ball-spinning.md)

[^R0455]: Friction and Lubrication in Sheet Metal Forming (1978), p. 343, 345, 346, 347, 351, 352, 353
[^R0456]: Drawbead Forces in Sheet Metal Forming (1978), p. 341, 342, 352, 353, 355, 358, 359, 360, 361, 362
[^R0496]: A review of process advancement of novel metal spinning (2014), p. 33
