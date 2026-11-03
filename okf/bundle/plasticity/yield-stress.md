---
type: Property
title: yield stress
description: Stress at which a metal begins to deform plastically; the boundary between elastic and plastic behaviour, measured mainly from uniaxial tension and strongly influencing springback, forming force and wrinkling.
tags:
- yield stress
- plasticity
- springback
- tensile test
- material strength
- sheet metal
sources:
- id: R0008
  resource: /references/R0008.md
  title: Microstructure in plasticity without nonconvexity
- id: R0031
  resource: /references/R0031.md
  title: 'Manufacturing Science-I, Unit-3: Metal Forming Process'
- id: R0036
  resource: /references/R0036.md
  title: Lecture 4 - Yield Criteria
- id: R0051
  resource: /references/R0051.md
  title: 'Limit state analysis: Adaptive finite element upper and lower bound approach to the evaluation of the limit load of a Von Mises rigid-plastic material body in plane stress'
- id: R0068
  resource: /references/R0068.md
  title: Springback
- id: R0147
  resource: /references/R0147.md
  title: Topology Optimization of a Stamping Die
- id: R0151
  resource: /references/R0151.md
  title: Sheet Metal Forming (2.810 lecture 6)
- id: R0347
  resource: /references/R0347.md
  title: 'Mechanical and microstructural single-crystal Bauschinger effects: Observation of reversible plasticity in copper during bending'
- id: R0364
  resource: /references/R0364.md
  title: Tensile and Fatigue Testing and Material Hardening Model Development for 508 LAS Base Metal and 316 SS Similar Metal Weld under In-air and PWR Primary Loop Water Conditions
- id: R0385
  resource: /references/R0385.md
  title: Analysis of Side-Wall Wrinkling in Deep Drawing Processes
- id: R0387
  resource: /references/R0387.md
  title: Investigation of wrinkling failure mechanics in metal spinning by Box-Behnken design of experiments using finite element method
- id: R0392
  resource: /references/R0392.md
  title: Analytical Method for Elastic Recovery Prediction of Air Bending Sheet
- id: R0398
  resource: /references/R0398.md
  title: Springback in High Strength Anisotropic Steel
- id: R0399
  resource: /references/R0399.md
  title: Springback Analysis in Sheet Metal Forming Using Modified Ludwik Stress-Strain Relation
- id: R0403
  resource: /references/R0403.md
  title: 'Metal Forming Processes: Fundamentals (Z. Huda)'
- id: R0451
  resource: /references/R0451.md
  title: Springback prediction and validation in hot forming of a double-curved component in alloy 718
- id: R0459
  resource: /references/R0459.md
  title: Tribology of flat contacts and its application in deep drawing
- id: R0502
  resource: /references/R0502.md
  title: 'Thermo-mechanical sheet metal forming of aero engine components in Ti-6Al-4V, Part 1: Material characterisation'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Yield stress is the stress at which plastic flow begins in a material, marking the transition from elastic to plastic deformation. It is commonly denoted $Y$ or $\sigma_y$ and is determined from the uniaxial tensile test. Stresses above yield cause permanent deformation. Reported values depend on direction, temperature, batch and offset definition.

# Key facts

### Definition and measurement
- Yield strength is defined in the tensile test by the 0.2% offset method and is denoted sigma_y = Y [^R0151]
- Yield stress is the stress in simple uniaxial tension at which yielding begins [^R0036]
- Material properties such as the tensile yield stress sigma_y are determined from the uniaxial tensile test [^R0031]
- Yield strength is taken as the upper yield point load divided by the original cross-sectional area of the specimen [^R0403]
- Offset yield stresses (0.05%, 0.1%, 0.2%) from tensile curves of 508 LAS were used to define the yield point for kinematic hardening fits [^R0364]
- For 508 LAS base metal at 22 C the 0.2% offset yield stress was about 422 MPa, and the 0.05% offset yield stress about 427 MPa [^R0364]
- At 300 C the 0.2% offset yield stress for 508 LAS base metal was about 440 MPa, slightly above the room temperature value [^R0364]
- In one study the yield stress was determined from the intersection of the elastic regime with back-extrapolated stage I hardening [^R0151]

### Ideal and model behaviour
- For an ideal rigid-plastic material the uniaxial stress is constant at plus or minus the yield stress regardless of strain rate, which produces a discontinuity at zero strain rate [^R0051]
- The yield stress is an input material property for the limit analysis code, together with thickness, Young's modulus and Poisson ratio used for the elastic start solution [^R0051]
- In the nondimensional model, the yield stress is the stress scale; the initial plastic strain profile remains almost unchanged until the applied stress reaches about 2.0 times it because of back stress [^R0008]

### Springback and bending
- Springback is proportional to strength over stiffness, s0/E, so materials strong relative to their elastic modulus are more susceptible to large springback [^R0068]
- Aluminum sheet with strength comparable to a steel alloy shows springback about three times greater because its elastic modulus is about one third that of steel [^R0068]
- Extent of the elastic core in bending is proportional to yield stress and inversely proportional to elastic modulus, so elastic effects matter more for gentle bending of high specific-strength materials [^R0068]
- Yield stress relative to Young's modulus (sigma_o/E) is the main material group parameter for springback in this analysis [^R0399]
- Increasing the transverse yield stress of the sheet increases springback; a smaller transverse yield stress gives more springback [^R0398]
- Springback angle and bend radius of the studied U-section both vary with yield stress: the radius of curvature increases with the inverse of yield stress [^R0398]
- The yield stress determines the critical fiber height where yielding begins in bending [^R0392]
- Yield stress of Weldox 1100 in the cited data was about 1079 MPa [^R0392]

### Forming and wrinkling
- Increasing yield stress caused slightly higher stresses in the forming area but the blank resisted wrinkling for longer [^R0387]
- Lower yield stress means the blank supports less bending stress and the plastic hinge forms more quickly [^R0387]
- The die material has a yield stress of 210 MPa, used to judge the lifting case stresses as acceptable [^R0147]

### Temperature and material variation
- Alloy 718 yield stress in the L direction is 502 MPa at 20 °C, about 352 MPa at 800 °C and about 134 MPa at 950 °C [^R0451]
- The yield stress of alloy 718 decreases by about 28% from 20 to 700 °C, compared with about 70% for Ti-6Al-4V [^R0451]
- The sudden increase in longitudinal yield stress at 700 °C is attributed to precipitation of gamma prime and gamma double prime phases, which deplete solutes [^R0451]
- Room temperature tensile initial yield stress of alloy 2 is about 972 to 1025 MPa depending on direction, and falls to about 545 MPa (0°) at 560°C [^R0502]
- Yield stress differences between the two batches are attributed to chemical composition, impurities, grain size and thermo-mechanical loading history [^R0502]
- The normalized uniaxial yield stress depends on the angle between the uniaxial loading direction and the rolling direction, so it must be measured at several angles [^R0385]
- Yield stress of the 0.80 mm steel sheets ranged from 150 to 200 MPa for low carbon steel and 230 to 260 MPa for rephosphorised steel, increasing with skin pass reduction [^R0459]

### Micro-scale measurements
- In the copper micro-beam the forward yield began at about 170 MPa, rising to about 185 MPa and 265 MPa in the second and third bending steps, while reverse yield stayed near 45 MPa [^R0347]
- Experimental scatter in stress from moment arm variation was about 5%, and precision of onset yield determination was about 10 MPa [^R0347]

# Equations
- Critical distance from the neutral axis where yielding starts: $y_c = \frac{R\sigma_y}{E}$, where $y_c$ is the distance, $R$ the bend radius, $\sigma_y$ the yield stress and $E$ Young's modulus [^R0392]
- Yield strength from the upper yield point: $\sigma_{ys} = F_{UYP}/A_o$, where $\sigma_{ys}$ is yield strength, $F_{UYP}$ the load at the upper yield point and $A_o$ the original cross-sectional area [^R0403]
- Bending stress from force: $\sigma = \frac{4 F y}{w t^2}$, where $F$ is force, $y$ moment arm, $w$ specimen width and $t$ thickness [^R0347]

# Practical guidance
- Measure the normalized uniaxial yield stress at several angles to the rolling direction, since it varies with orientation [^R0385]
- Use a higher yield stress blank where resistance to wrinkling is needed, accepting slightly higher forming stresses [^R0387]
- Account for yield stress relative to Young's modulus when predicting springback, since strong materials with low stiffness spring back more [^R0068][^R0399]

# Related concepts

- [springback](/springback_residual/springback.md)
- [tresca yield criterion](/plasticity/tresca-yield-criterion.md)
- [von mises yield criterion](/plasticity/von-mises-yield-criterion.md)
- [tensile test](/testing_characterisation/tensile-test.md)
- [anisotropy](/plasticity/anisotropy.md)
- [saturation stress](/hardening_microstructure/saturation-stress.md)
- [strain rate sensitivity](/rate_temperature/strain-rate-sensitivity.md)
- [shear yield stress](/plasticity/shear-yield-stress.md)
- [strain-rate offset](/rate_temperature/strain-rate-offset.md)
- [upper bound theorem](/process_design_simulation/upper-bound-theorem.md)
- [elastic modulus](/plasticity/elastic-modulus.md)
- [elastic core](/springback_residual/elastic-core.md)

[^R0008]: Microstructure in plasticity without nonconvexity (2016), p. 5, 13
[^R0031]: Manufacturing Science-I, Unit-3: Metal Forming Process (2020), p. 2
[^R0036]: Lecture 4 - Yield Criteria (), p. 3, 4
[^R0051]: Limit state analysis: Adaptive finite element upper and lower bound approach to the evaluation of the limit load of a Von Mises rigid-plastic material body in plane stress (2005), p. 109, 111, 137, 138
[^R0068]: Springback (2006), p. 3
[^R0147]: Topology Optimization of a Stamping Die (2006), p. 78
[^R0151]: Sheet Metal Forming (2.810 lecture 6) (2015), p. 20, 22
[^R0347]: Mechanical and microstructural single-crystal Bauschinger effects: Observation of reversible plasticity in copper during bending (2010), p. 3, 4, 6
[^R0364]: Tensile and Fatigue Testing and Material Hardening Model Development for 508 LAS Base Metal and 316 SS Similar Metal Weld under In-air and PWR Primary Loop Water Conditions (2015), p. 45, 46
[^R0385]: Analysis of Side-Wall Wrinkling in Deep Drawing Processes (2022), p. 3
[^R0387]: Investigation of wrinkling failure mechanics in metal spinning by Box-Behnken design of experiments using finite element method (2015), p. 15, 16
[^R0392]: Analytical Method for Elastic Recovery Prediction of Air Bending Sheet (2023), p. 1, 5, 8
[^R0398]: Springback in High Strength Anisotropic Steel (2000), p. 6, 7
[^R0399]: Springback Analysis in Sheet Metal Forming Using Modified Ludwik Stress-Strain Relation (2013), p. 8
[^R0403]: Metal Forming Processes: Fundamentals (Z. Huda) (2024), p. 185
[^R0451]: Springback prediction and validation in hot forming of a double-curved component in alloy 718 (2021), p. 4, 11, 14, 17
[^R0459]: Tribology of flat contacts and its application in deep drawing (1997), p. 23
[^R0502]: Thermo-mechanical sheet metal forming of aero engine components in Ti-6Al-4V, Part 1: Material characterisation (2013), p. 8
