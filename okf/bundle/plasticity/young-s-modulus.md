---
type: Property
title: young's modulus
description: Young's modulus is the elastic stiffness of a material, given by the slope of the linear elastic region of the stress-strain curve, and it influences springback, necking, and residual stresses.
tags:
- young's modulus
- elastic modulus
- stiffness
- springback
- hooke's law
- stress-strain
aliases:
- Young's modulus
sources:
- id: R0124
  resource: /references/R0124.md
  title: 'Plane Stress vs Plane Strain: What They Are & When to Use'
- id: R0336
  resource: /references/R0336.md
  title: Analysis of necking based on a one-dimensional model
- id: R0385
  resource: /references/R0385.md
  title: Analysis of Side-Wall Wrinkling in Deep Drawing Processes
- id: R0387
  resource: /references/R0387.md
  title: Investigation of wrinkling failure mechanics in metal spinning by Box-Behnken design of experiments using finite element method
- id: R0399
  resource: /references/R0399.md
  title: Springback Analysis in Sheet Metal Forming Using Modified Ludwik Stress-Strain Relation
- id: R0403
  resource: /references/R0403.md
  title: 'Metal Forming Processes: Fundamentals (Z. Huda)'
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
- id: R0485
  resource: /references/R0485.md
  title: '2.008 (S25) Lecture 20: Metal Deforming: Forging, Extrusion, Sheet Metal: Processes and Equipment'
- id: R0502
  resource: /references/R0502.md
  title: 'Thermo-mechanical sheet metal forming of aero engine components in Ti-6Al-4V, Part 1: Material characterisation'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Young's modulus E is the elastic modulus relating normal stress to normal strain in the linear elastic range, equivalent to the slope of the elastic part of the stress-strain curve. It is used in the linear elastic constitutive relations for plane stress and plane strain together with Poisson's ratio. It describes the stiffness of a metal and is the quantity through which Hooke's law is expressed. [^R0412][^R0124][^R0485]

# Key facts

### Springback and forming
- A lower Young's modulus generally results in larger springback and more difficulty in controlling part dimensions. [^R0412]
- Springback ratio depends on the ratio of yield stress to Young's modulus; a larger Y/E ratio reduces springback. [^R0399]
- Typical Y/E values used in the study were 5.5e-4, 1.5e-3 and 2.4e-3 for different sheet materials. [^R0399]

### Necking and stability
- Young's modulus itself has little influence on necking response except for very slender blocks and bars. [^R0336]
- The dimensionless parameter sigma*L/(Eh) controls the stability of slender elastic-plastic blocks under prescribed elongation; for L/h = 200 with sigma*/E = 0.003 it equals about 0.6 and the block snaps after only about 0.06h additional end displacement. [^R0336]

### Residual stresses and wrinkling
- Young's modulus had only a small effect on forming stresses but a significant effect on residual stresses between passes. [^R0387]
- Increasing Young's modulus reduced time to failure, and in the study it dramatically increased residual moments. [^R0387]

### Typical values
- Typical Young's moduli at 21 °C are about 200 GPa for mild steel, 70 GPa for aluminum, and 45 GPa for magnesium. [^R0403]
- In a worked tensile example for steel the calculated modulus was about 205 GPa, close to the typical value of 210 GPa. [^R0412]
- For 12L14 steel the Young's modulus is about 190 GPa (27.4 Mpsi). [^R0485]
- AA5042 has a Young's modulus of 68.9 GPa and a Poisson's ratio of 0.33. [^R0385]
- Young's modulus of gray cast iron in compression was determined as about 90.9 GPa from the initial linear slope of its stress-strain curve. [^R0403]
- Young's modulus of alloy 2 decreases from about 119 GPa at room temperature to about 90 to 92.5 GPa at 560°C depending on direction. [^R0502]
- Young's modulus is determined from the known relation between elastic properties and mechanical resonance frequency using impulse excitation (RFDA), with 5 min heating at elevated temperature. [^R0502]
- The tangent modulus in the plastic region of 12L14 steel is about 0.41 GPa (0.06 Mpsi), much smaller than the elastic modulus. [^R0485]

# Equations
- $E = \frac{d\sigma}{d\varepsilon_e} = \frac{\sigma_2-\sigma_1}{\varepsilon_2-\varepsilon_1}$, where $E$ is Young's modulus, $d\sigma$ is the stress increment and $d\varepsilon_e$ is the elastic strain increment. [^R0403]
- $E = \sigma_y/\varepsilon_y$, where $\sigma_y$ is yield stress and $\varepsilon_y$ is yield strain. [^R0412]
- $\sigma = E\varepsilon$ (Hooke's law), where $\sigma$ is stress, $E$ the elastic modulus and $\varepsilon$ strain in the elastic range. [^R0485]

# Practical guidance
- A lower Young's modulus generally increases springback, so springback is harder to control when E is low. [^R0412]

# Related concepts

- [elastic deformation](/plasticity/elastic-deformation.md)
- [yield strength](/plasticity/yield-strength.md)
- [poisson's ratio](/plasticity/poisson-s-ratio.md)
- [plane stress](/plasticity/plane-stress.md)
- [plane strain](/plasticity/plane-strain.md)
- [elastic unloading](/springback_residual/elastic-unloading.md)
- [necking](/formability_failure/necking.md)
- [yield criterion](/plasticity/yield-criterion.md)
- [residual bending moment](/springback_residual/residual-bending-moment.md)
- [wrinkling failure](/formability_failure/wrinkling-failure.md)
- [springback ratio](/springback_residual/springback-ratio.md)
- [yield stress](/plasticity/yield-stress.md)

[^R0124]: Plane Stress vs Plane Strain: What They Are & When to Use (2025), p. 3, 4
[^R0336]: Analysis of necking based on a one-dimensional model (2016), p. 19, 23
[^R0385]: Analysis of Side-Wall Wrinkling in Deep Drawing Processes (2022), p. 6
[^R0387]: Investigation of wrinkling failure mechanics in metal spinning by Box-Behnken design of experiments using finite element method (2015), p. 15, 16
[^R0399]: Springback Analysis in Sheet Metal Forming Using Modified Ludwik Stress-Strain Relation (2013), p. 8, 9, 10
[^R0403]: Metal Forming Processes: Fundamentals (Z. Huda) (2024), p. 28, 29, 37
[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 17, 27, 30, 31
[^R0485]: 2.008 (S25) Lecture 20: Metal Deforming: Forging, Extrusion, Sheet Metal: Processes and Equipment (2025), p. 6, 7
[^R0502]: Thermo-mechanical sheet metal forming of aero engine components in Ti-6Al-4V, Part 1: Material characterisation (2013), p. 3, 6
