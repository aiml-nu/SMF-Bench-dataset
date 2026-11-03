---
type: Material
title: advanced high strength steel
description: Advanced high strength steels (AHSS) are multiphase automotive sheet steels combining very high strength with usable ductility, enabling lighter and crash-worthy body parts but posing forming challenges.
tags:
- ahss
- sheet metal
- automotive steel
- formability
- springback
- lightweighting
aliases:
- advanced high-strength steel
sources:
- id: R0001
  resource: /references/R0001.md
  title: Plasticity of Metals and Intermetallics (Plasticity Lecture, Introduction)
- id: R0014
  resource: /references/R0014.md
  title: 'Plasticity and Beyond: Microstructures, Crystal-Plasticity and Phase Transitions (CISM course flyer)'
- id: R0053
  resource: /references/R0053.md
  title: Finite Element and Analytical Study of Plane Strain Draw-Bend Failure of Advanced High Strength Steels
- id: R0055
  resource: /references/R0055.md
  title: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings
- id: R0056
  resource: /references/R0056.md
  title: Fracture mechanics based modelling of failure in advanced high strength steels
- id: R0060
  resource: /references/R0060.md
  title: Sheet failure prediction during forming of advanced high strength steels
- id: R0090
  resource: /references/R0090.md
  title: Compensation of Springback Deformation in Sheet Metal Forming Analysis
- id: R0297
  resource: /references/R0297.md
  title: Nonlinear Strain Paths (A/SP 061, Project LM064)
- id: R0448
  resource: /references/R0448.md
  title: Global vs Local Formability (AHSS Application Guidelines)
- id: R0452
  resource: /references/R0452.md
  title: Springback (AHSS Application Guidelines)
- id: R0454
  resource: /references/R0454.md
  title: Tooling and Die Wear (AHSS Application Guidelines)
- id: R0508
  resource: /references/R0508.md
  title: Characterization and Prediction of Plane Strain Bendability in Advanced High-Strength Steels
- id: R0534
  resource: /references/R0534.md
  title: 'Sustainability issues in sheet metal forming processes: an overview'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Advanced high strength steels (AHSS) are a family of steel classes developed in the 1990s for automotive lightweight design, combining very high strength with ductility. Their micro-heterogeneous, multiphase microstructures make material modelling challenging, and their properties change strongly during forming. Compared with conventional steels they are lighter and crash-durable but less formable.[^R0454][^R0014][^R0508][^R0001]

# Key facts

### Classes and strength
- AHSS classes include dual phase, complex phase, ferritic-bainitic, martensitic, hot-formed, and twinning or transformation induced plasticity (TWIP and TRIP) steels.[^R0001]
- Grades with tensile strength of 600 to 2000 MPa include dual phase, martensitic and TRIP steels.[^R0090]
- Some AHSS exceed 500 MPa strength with ductility above 10 % at high work hardening.[^R0001]
- Martensitic grades can exceed 2000 MPa tensile strength, corresponding to Rockwell C above 57, approaching the hardness of tooling.[^R0454]
- AHSS hardness may reach 4 to 5 times that of mild steel, partly due to martensite.[^R0454]
- The strength-ductility trade-off means increasing one usually reduces the other, though some material groups have good values of both.[^R0090]

### Weight, safety and emissions
- Higher strength permits thinner blanks, reducing component weight, fuel consumption and emissions.[^R0056][^R0508]
- AHSS allow downgauging of body structures without compromising manufacturability and safety.[^R0508]
- Vehicle mass may be reduced by about 25% through modern high strength and AHSS.[^R0534]
- Although density is relatively high, the highest strength allows a certain weight reduction.[^R0001]
- Reducing thickness for weight savings increases the tendency to wrinkle.[^R0454]

### Forming behaviour
- Forming loads can be as much as four times those for mild steel due to higher yield strength and work hardening.[^R0454][^R0534]
- Forming forces and dimensional deviations are greater for higher strength steels.[^R0534]
- AHSS have lower ductility than conventional steels and can fracture before necking.[^R0055]
- AHSS are subject to shear fracture at sharp or die corner radii, and such forming failures are not always predictable.[^R0055][^R0053]
- Strain hardening changes significantly with time and location during forming because of large deformation heating.[^R0053]
- Strain localizes at the interface between hard and soft phases, increasing sensitivity to local formability failures.[^R0448]
- Higher strength AHSS have a smaller gap between the necking forming limit curve and the fracture limit curve.[^R0448]
- Rapid hardening is exploited for lighter design, but deformation under nonlinear strain paths is complex.[^R0297][^R0056]

### Formability predictors
- Global formability (uniform elongation, FLC) does not reliably predict local formability for third-generation AHSS.[^R0508]
- Medium-Mn steel showed lower local formability than DP1000 despite higher tensile fracture elongation, because the TRIP effect improved global but not local formability.[^R0508]
- Standard smooth-specimen tensile elongation underestimates post-uniform behaviour and does not reliably classify crash behaviour.[^R0056]
- The transverse direction generally shows the highest strength and lowest ductility and is the limiting fracture direction.[^R0508]

### Springback and tooling
- Higher flow stress and thinner gauges make springback control critical.[^R0452]
- Springback and twist risk rise with these high-strength, high-ductility families.[^R0534]
- Companies historically relied on in-house over-crowning or over-bending compensation because experience was limited.[^R0452]
- Forming loads and hardness demand stronger tooling than mild steel.[^R0454]

# Equations
None given in the source notes.

# Practical guidance
- Use experimental data and predictive models for nonlinear strain paths, and multiscale modelling for micro-heterogeneous grades.[^R0297][^R0014]
- Assess local formability (fracture in tight bending) separately from global formability when selecting third-generation AHSS.[^R0508]
- Plan for higher forming loads, stronger tooling and springback compensation when forming AHSS.[^R0454][^R0452]

# Related concepts

- [dual phase steel](/hardening_microstructure/dual-phase-steel.md)
- [transformation induced plasticity steel](/hardening_microstructure/transformation-induced-plasticity-steel.md)
- [necking](/formability_failure/necking.md)
- [shear fracture](/formability_failure/shear-fracture.md)
- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [springback](/springback_residual/springback.md)
- [strength-ductility trade-off](/hardening_microstructure/strength-ductility-trade-off.md)
- [twinning induced plasticity steel](/hardening_microstructure/twinning-induced-plasticity-steel.md)
- [FE2 method](/process_design_simulation/fe2-method.md)
- [deep drawing of multiphase steel](/formability_failure/deep-drawing-of-multiphase-steel.md)
- [adiabatic flow stress](/rate_temperature/adiabatic-flow-stress.md)
- [fracture toughness](/formability_failure/fracture-toughness.md)

[^R0001]: Plasticity of Metals and Intermetallics (Plasticity Lecture, Introduction) (2024), p. 13
[^R0014]: Plasticity and Beyond: Microstructures, Crystal-Plasticity and Phase Transitions (CISM course flyer) (2011), p. 2
[^R0053]: Finite Element and Analytical Study of Plane Strain Draw-Bend Failure of Advanced High Strength Steels (2010), p. 1
[^R0055]: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings (2012), p. 111, 115
[^R0056]: Fracture mechanics based modelling of failure in advanced high strength steels (2017), p. 1, 2, 4
[^R0090]: Compensation of Springback Deformation in Sheet Metal Forming Analysis (2012), p. 2
[^R0297]: Nonlinear Strain Paths (A/SP 061, Project LM064) (2012), p. 3
[^R0448]: Global vs Local Formability (AHSS Application Guidelines) (2021), p. 3, 4
[^R0452]: Springback (AHSS Application Guidelines) (2021), p. 1
[^R0454]: Tooling and Die Wear (AHSS Application Guidelines) (), p. 1, 2, 7, 10
[^R0508]: Characterization and Prediction of Plane Strain Bendability in Advanced High-Strength Steels (2023), p. 1, 3
[^R0534]: Sustainability issues in sheet metal forming processes: an overview (2011), p. 3, 4, 7
