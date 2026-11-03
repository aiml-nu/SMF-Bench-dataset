---
type: Property
title: poisson's ratio
description: Poisson's ratio is the material ratio of lateral (transverse) strain to axial strain in elastic deformation, governing lateral coupling, thickness change and stiffness in sheet metal forming models.
tags:
- poisson's ratio
- elasticity
- lateral strain
- springback
- plane strain
- material property
aliases:
- Poisson ratio
- Poisson's ratio
- poisson ratio
sources:
- id: R0074
  resource: /references/R0074.md
  title: On the Interface Stiffness in Rough Contacts Using Ultrasonic Waves
- id: R0100
  resource: /references/R0100.md
  title: Yield Surface Identification of Functional Materials and Its Evolution Reflecting Deformation History under Complex Loadings
- id: R0118
  resource: /references/R0118.md
  title: Plane stress and plane strain (Chapter 4)
- id: R0123
  resource: /references/R0123.md
  title: Plane Stress and Strain
- id: R0124
  resource: /references/R0124.md
  title: 'Plane Stress vs Plane Strain: What They Are & When to Use'
- id: R0125
  resource: /references/R0125.md
  title: 'Plasticity and Deformation Process (Week 5: Yielding)'
- id: R0129
  resource: /references/R0129.md
  title: What Is the Difference Between Plane Stress and Plane Strain?
- id: R0376
  resource: /references/R0376.md
  title: 'MMSM 1 - Handout: Plasticity and Hardening'
- id: R0399
  resource: /references/R0399.md
  title: Springback Analysis in Sheet Metal Forming Using Modified Ludwik Stress-Strain Relation
- id: R0505
  resource: /references/R0505.md
  title: ISO 10113:2020 Metallic materials — Sheet and strip — Determination of plastic strain ratio
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Poisson's ratio, denoted $\nu$, is the ratio of lateral (transverse) strain to axial (longitudinal) strain under uniaxial loading in linear elasticity. It enters the isotropic elasticity matrix and the plane stress and plane strain constitutive laws, and it couples out-of-plane and in-plane behaviour. It is a material parameter used together with Young's modulus.[^R0376][^R0124][^R0125]

# Key facts

### Typical values
- Steel used in experiments had a Poisson ratio of 0.27 to 0.30 and Young modulus of 190 to 210 GPa.[^R0074]
- A value of 0.3 was used in the stiffness ratio equation of the experimental comparison.[^R0074]
- A value of about 1/3 is a common value for metals and is used for the worked comparisons in the reference.[^R0123]
- A Poisson ratio of 0.25 was used for all evaluated directions in the yield point calculations.[^R0100]
- Poisson's ratio ranges from 0.0 to 0.49.[^R0376]

### Effects on stiffness and deformation
- For a laterally constrained aluminium sheet with nu about 1/3, the effective stiffness in tension is about 12.5 percent higher than in uniaxial tension due to the factor $1-\nu^2$ in the denominator.[^R0123]
- Hydrostatic pressure on a cube produces a volume change set by Poisson's ratio and modulus.[^R0125]
- For an isotropic material with Poisson's ratio 0.35, the lateral strain under axial tension is 0.35 times the axial strain in magnitude, with a corresponding decrease in diameter.[^R0125]
- In rough contact models, Poisson's ratio alone governs the ratio of shear to normal stiffness.[^R0124]

### Out-of-plane and 2D coupling
- Due to the Poisson's ratio effect, a stressed body changes thickness in the out-of-plane direction; if Poisson's ratio is zero for linear elasticity, all 2D formulations are identical.[^R0129]
- For incompressible or nearly incompressible materials (plasticity, creep, hyperelasticity), in-plane and out-of-plane coupling is strong, so the choice of 2D assumption matters more.[^R0129]
- The plane strain isotropic elasticity matrix breaks down as Poisson's ratio approaches 0.5 because a factor becomes infinite, so values just below 0.5 are used with special formulations.[^R0118]
- The analysis assumes transverse strain is zero, which gives $\sigma_z = \nu\sigma_x$ through Hooke's law relations.[^R0399]

### Springback
- Increasing Poisson's ratio increases the springback ratio in the analysed model.[^R0399]
- Poisson's ratio enters the elastic plane-strain bending relations and the springback ratio.[^R0399]

### Definition variants
- One summary defines it as the ratio of elastic width strain to elastic length strain, distinct from the plastic strain ratio.[^R0505]

# Equations
- $\epsilon_z = -\nu\,\epsilon_x$: lateral strain under uniaxial stress, where $\nu$ is Poisson's ratio and $\epsilon_x$ is the axial strain.[^R0125]
- $\varepsilon_t = -\nu\,\varepsilon_a$: transverse strain equals minus Poisson's ratio times axial strain for a linear elastic material, where $\varepsilon_a$ is the axial strain.[^R0129]

# Practical guidance
- For incompressible or nearly incompressible behaviour, the choice of 2D assumption matters more because in-plane and out-of-plane action are strongly coupled.[^R0129]
- Values just below 0.5 require special formulations in plane strain elasticity matrices.[^R0118]

# Related concepts

- [plane stress](/plasticity/plane-stress.md)
- [plane strain](/plasticity/plane-strain.md)
- [modulus of elasticity](/plasticity/modulus-of-elasticity.md)
- [tangential stiffness ratio](/testing_characterisation/tangential-stiffness-ratio.md)
- [yield surface](/plasticity/yield-surface.md)
- [elastic modulus](/plasticity/elastic-modulus.md)
- [hooke's law](/plasticity/hooke-s-law.md)
- [young's modulus](/plasticity/young-s-modulus.md)
- [generalized plane strain](/process_design_simulation/generalized-plane-strain.md)
- [hookes law](/plasticity/hookes-law.md)
- [springback ratio](/springback_residual/springback-ratio.md)
- [yield criteria in springback analysis](/plasticity/yield-criteria-in-springback-analysis.md)

[^R0074]: On the Interface Stiffness in Rough Contacts Using Ultrasonic Waves (2008), p. 5, 6
[^R0100]: Yield Surface Identification of Functional Materials and Its Evolution Reflecting Deformation History under Complex Loadings (2025), p. 181
[^R0118]: Plane stress and plane strain (Chapter 4) (2000), p. 24
[^R0123]: Plane Stress and Strain (), p. 5, 6, 7
[^R0124]: Plane Stress vs Plane Strain: What They Are & When to Use (2025), p. 3, 4
[^R0125]: Plasticity and Deformation Process (Week 5: Yielding) (), p. 22, 23, 24
[^R0129]: What Is the Difference Between Plane Stress and Plane Strain? (2021), p. 3, 6, 10, 16
[^R0376]: MMSM 1 - Handout: Plasticity and Hardening (), p. 1
[^R0399]: Springback Analysis in Sheet Metal Forming Using Modified Ludwik Stress-Strain Relation (2013), p. 3, 9, 10
[^R0505]: ISO 10113:2020 Metallic materials — Sheet and strip — Determination of plastic strain ratio (2020), p. 3
