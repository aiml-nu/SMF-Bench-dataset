---
type: Property
title: elastic modulus
description: Young's modulus, the stiffness of sheet metal in the elastic range, which governs elastic recovery and springback.
tags:
- elastic modulus
- springback
- young's modulus
- stiffness
- plane strain
- aluminium vs steel
sources:
- id: R0068
  resource: /references/R0068.md
  title: Springback
- id: R0070
  resource: /references/R0070.md
  title: Analytical prediction of springback based on residual differential strain during sheet metal bending
- id: R0084
  resource: /references/R0084.md
  title: Springback and compensation in sheet metal forming reconsidered as an ill-posed problem
- id: R0118
  resource: /references/R0118.md
  title: Plane stress and plane strain (Chapter 4)
- id: R0151
  resource: /references/R0151.md
  title: Sheet Metal Forming (2.810 lecture 6)
- id: R0327
  resource: /references/R0327.md
  title: Mechanical Metallurgy of Flat-Rolled Metal Products (Chapter 1) in Handbook of Metalforming Processes
- id: R0364
  resource: /references/R0364.md
  title: Tensile and Fatigue Testing and Material Hardening Model Development for 508 LAS Base Metal and 316 SS Similar Metal Weld under In-air and PWR Primary Loop Water Conditions
- id: R0452
  resource: /references/R0452.md
  title: Springback (AHSS Application Guidelines)
- id: R0485
  resource: /references/R0485.md
  title: '2.008 (S25) Lecture 20: Metal Deforming: Forging, Extrusion, Sheet Metal: Processes and Equipment'
- id: R0490
  resource: /references/R0490.md
  title: Roll Forming Handbook
- id: R0556
  resource: /references/R0556.md
  title: 1 Material properties - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
- id: R0557
  resource: /references/R0557.md
  title: 10 Combined bending and tension of she - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
- id: R0576
  resource: /references/R0576.md
  title: Solutions to exercises - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The elastic modulus (Young's modulus E) is the slope of the elastic part of the stress-strain curve and measures the stiffness of the material in the elastic range. It sets how much elastic strain is recovered on unloading and therefore controls springback. For plane strain bending an effective modulus E' = E/(1 - nu^2) is used. [^R0327][^R0490][^R0068][^R0557]

# Key facts

### Values
- Steel has a modulus of about 30 x 10^6 psi (about 210 GPa), and all steel grades are nearly identical in modulus. [^R0327][^R0490][^R0452]
- Aluminium alloys have a modulus about one third that of steel: about 10 x 10^6 psi, about 70 GPa, or 71000 MPa for Al2008. [^R0327][^R0068][^R0070][^R0452]
- Titanium: about 15,000,000 psi in one lecture table. [^R0151]
- Typical tabulated values: steel 29000 ksi, aluminium 5052 10200 ksi, titanium 16500 ksi. [^R0485]
- Reported moduli for specific materials: 508 LAS base metal about 209 GPa at 22 C and about 198 GPa at 300 C in tensile tests. [^R0364]
- 316 SS weld about 132 GPa at room temperature and about 131 GPa at 300 C in tensile tests. [^R0364]

### Effect on springback
- A lower modulus at the same yield strength gives greater springback, and the springback is inversely proportional to the modulus relative to yield stress. [^R0068][^R0327][^R0151]
- Aluminium alloys have roughly three times the springback of a similar-strength steel. [^R0151][^R0452]
- A lower modulus increases the elastic unloading strain that causes springback. [^R0070][^R0364]
- Springback tends to increase with the ratio of yield stress to modulus. [^R0556]
- Elastic strain at initial yield is typically about 0.1 percent, so the elastic part of the curve is very small. [^R0556]

### Effect of temperature and cycling
- Modulus decreases approximately linearly with temperature up to about half the melting temperature, then falls faster. [^R0327]
- Temperature has a significant effect on the modulus of 316 SS weld in fatigue tests, more than test method, environment or strain rate. [^R0364]
- At room temperature the cyclic modulus of 508 LAS base metal shows a clear downward trend, while at 300 C in air and in PWR water it shows a slight upward trend. [^R0364]

### Deflection
- Steel wires of the same cross-section deflect the same under the same load regardless of strength, while aluminium specimens deflect about three times as much. [^R0490]

### Disagreements in the notes
- Steel modulus is given as about 210 GPa in some notes [^R0452][^R0068] and about 200 GPa in others [^R0557][^R0576], with the same plane strain results of about 220 GPa and 219.8 GPa respectively.
- The steel modulus is given as 2056 GPa in one note, which conflicts with the 210 GPa value given elsewhere; the psi conversion is consistent with about 210 GPa. [^R0490]

# Equations
- Young's modulus: $E = \frac{\sigma}{\varepsilon}$, where $\sigma$ is stress and $\varepsilon$ is strain in the elastic range. [^R0327][^R0490]
- Yield-based elastic modulus: $E = \frac{\sigma_{f0}}{e_y}$, where $\sigma_{f0}$ is the initial yield stress and $e_y$ is the strain at initial yield. [^R0556]
- Plane strain effective modulus: $E' = \frac{E}{1-\nu^2}$, where $E$ is Young's modulus and $\nu$ is Poisson's ratio; plane stress uses $E' = E$. For $\nu = 1/3$ this is about 1.12 times $E$. [^R0068][^R0557][^R0576]
- For isotropic elasticity the elasticity matrix is proportional to $E$. [^R0118]

# Practical guidance
- Aluminium needs a larger springback allowance than steel for the same strength because of its lower modulus. [^R0151][^R0452]
- Use the modulus of the actual material in springback prediction, since the loading and unloading elastic moduli both affect the predicted stress state after forming. [^R0084]
- Track cyclic modulus changes when checking whether it evolves under cyclic loading and environment. [^R0364]

# Related concepts

- [springback](/springback_residual/springback.md)
- [yield strength](/plasticity/yield-strength.md)
- [yield stress](/plasticity/yield-stress.md)
- [tensile test](/testing_characterisation/tensile-test.md)
- [springback parameter](/springback_residual/springback-parameter.md)
- [unloading elastic modulus](/springback_residual/unloading-elastic-modulus.md)
- [flow curve](/hardening_microstructure/flow-curve.md)
- [poisson's ratio](/plasticity/poisson-s-ratio.md)
- [plane stress](/plasticity/plane-stress.md)
- [elastic limit stress](/plasticity/elastic-limit-stress.md)
- [cyclic plasticity model](/plasticity/cyclic-plasticity-model.md)
- [strain-controlled fatigue test](/testing_characterisation/strain-controlled-fatigue-test.md)

[^R0068]: Springback (2006), p. 2, 3, 4
[^R0070]: Analytical prediction of springback based on residual differential strain during sheet metal bending (2008), p. 1, 10
[^R0084]: Springback and compensation in sheet metal forming reconsidered as an ill-posed problem (2021), p. 4
[^R0118]: Plane stress and plane strain (Chapter 4) (2000), p. 4
[^R0151]: Sheet Metal Forming (2.810 lecture 6) (2015), p. 46, 48, 49, 50
[^R0327]: Mechanical Metallurgy of Flat-Rolled Metal Products (Chapter 1) in Handbook of Metalforming Processes (1999), p. 38, 40
[^R0364]: Tensile and Fatigue Testing and Material Hardening Model Development for 508 LAS Base Metal and 316 SS Similar Metal Weld under In-air and PWR Primary Loop Water Conditions (2015), p. 22, 23, 44, 56, 70, 78, 166, 184
[^R0452]: Springback (AHSS Application Guidelines) (2021), p. 2
[^R0485]: 2.008 (S25) Lecture 20: Metal Deforming: Forging, Extrusion, Sheet Metal: Processes and Equipment (2025), p. 28
[^R0490]: Roll Forming Handbook (2005), p. 168
[^R0556]: 1 Material properties - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 3, 11
[^R0557]: 10 Combined bending and tension of she - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 4
[^R0576]: Solutions to exercises - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 15
