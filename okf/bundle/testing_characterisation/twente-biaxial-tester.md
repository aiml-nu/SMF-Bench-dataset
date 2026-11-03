---
type: Equipment
title: twente biaxial tester
description: A biaxial sheet tester that loads a specimen in tension and simple shear, with optical strain measurement and frame-stiffness compensation for strain path experiments.
tags:
- biaxial testing
- sheet metal
- strain path
- simple shear
- optical strain measurement
- machine stiffness
sources:
- id: R0095
  resource: /references/R0095.md
  title: On the distortion of yield surface under complex loading paths in sheet metal forming
- id: R0302
  resource: /references/R0302.md
  title: 'Strain path dependency in sheet metal: Experiments and models'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The Twente biaxial tester is a biaxial sheet test device that loads a sheet specimen in two directions, applying tension and simple shear individually or in combination. It is used for strain path experiments, including complex orthogonal tension-shear and shear-tension paths. Strain is measured optically from surface dots.

# Key facts

### Loading capability
- The tester applies tension and simple shear individually and can impose continuous strain path changes while measuring stresses, plus monotonic and reversed shear tests. [^R0302]
- It was used for simple shear and plane strain tension experiments. [^R0302]
- Specimen thickness is between 0.7 mm and 2.5 mm, with a deformation area of 45 by 3 mm. [^R0302]
- The TBT device uses vertical and horizontal actuators, and a 15.0 by 3.0 mm gauge zone is measured optically. [^R0095]

### Strain measurement
- Strain is measured optically from dots on the surface at up to 40 data sets per second. [^R0302]
- A 16-dot average with 0.6 mm dots gives tensile strain accuracy of about 5e-4. [^R0302]
- Strain measurement error is less than 5e-4. [^R0095]
- Strain measurement by clamp displacement was insufficiently accurate, so optical strain measurement was optimised. [^R0302]

### Machine stiffness and frame deformation
- Machine stiffness is about 18e3 N/mm in shear and about 35e3 N/mm in tension, so elastic stretching of the frame changes the prescribed strain path. [^R0302]
- Strain path changes deform the tester frame, requiring an algorithm to control the frame deformation during experiments. [^R0302]

### Test conditions
- Tests are run at a constant displacement rate of 1.0 mm/min to ensure quasi-static conditions and avoid strain rate effects. [^R0095]

# Equations
- Deformation gradient estimate from dot coordinates: $F_{v}=(A^{T}A)^{-1}A^{T}x$, where $A$ holds reference dot vectors, $x$ holds current dot vectors, and $F_{v}$ holds the deformation gradient components. [^R0302]
- True tensile stress: $\sigma_{y}=\frac{F_{yy}}{\text{width}\cdot\text{thickness}\cdot\exp(\varepsilon^{p}_{z})}$, where $F_{yy}$ is the force, width and thickness are the current dimensions, and $\varepsilon^{p}_{z}$ is the thickness plastic strain, which follows from plastic volume constancy. [^R0302]
- Machine stretch compensation: $\Delta y=\frac{\Delta F}{K_t}$, where $\Delta y$ is the actuator increment, $\Delta F$ is the measured force increment and $K_t$ is the tensile machine stiffness. [^R0302]

# Practical guidance
- Compensate actuator increments for machine stretch using the measured force increment divided by the tensile machine stiffness. [^R0302]
- Control the frame deformation with an algorithm during strain path changes. [^R0302]
- Run tests at a constant displacement rate of 1.0 mm/min to keep conditions quasi-static. [^R0095]

# Related concepts

- [orthogonal loading path](/testing_characterisation/orthogonal-loading-path.md)
- [yield surface distortion](/plasticity/yield-surface-distortion.md)
- [strain path change](/hardening_microstructure/strain-path-change.md)
- [digital image correlation](/testing_characterisation/digital-image-correlation.md)
- [frame stiffness compensation](/tooling_equipment/frame-stiffness-compensation.md)
- [pure shear test](/testing_characterisation/pure-shear-test.md)
- [plane strain tension test](/testing_characterisation/plane-strain-tension-test.md)

[^R0095]: On the distortion of yield surface under complex loading paths in sheet metal forming (2014), p. 4
[^R0302]: Strain path dependency in sheet metal: Experiments and models (2009), p. 9, 21, 39, 40, 43, 44, 45, 49, 53
