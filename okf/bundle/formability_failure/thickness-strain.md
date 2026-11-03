---
type: Property
title: thickness strain
description: Thickness strain is the logarithmic change in sheet thickness during forming, which under constant volume follows from the in-plane principal strains and the strain ratio beta.
tags:
- thickness strain
- sheet metal
- thinning
- volume constancy
- strain ratio
- forming limits
sources:
- id: R0132
  resource: /references/R0132.md
  title: 'Mechanics of Sheet Metal Forming, Week 3 Lecture 6: Sheet Deformation in Plane Stress'
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
- id: R0455
  resource: /references/R0455.md
  title: Friction and Lubrication in Sheet Metal Forming
- id: R0560
  resource: /references/R0560.md
  title: 3 Deformation of sheet in plane stres - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
- id: R0566
  resource: /references/R0566.md
  title: 9 Stretching circular shells - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Thickness strain is the logarithmic measure of change in sheet thickness during forming, equal to the natural log of the ratio of current to initial thickness. Assuming constant volume (incompressible plastic deformation), it equals minus the sum of the in-plane principal strains and can be written in terms of the major strain and strain ratio beta. It is used to assess thinning or thickening of the sheet.[^R0132][^R0455][^R0566]

# Key facts

### Relation to in-plane strains
- Thickness strain eps3 is computed from the in-plane strains as eps3 = -(1+beta) eps1, assuming constant volume.[^R0132][^R0560]
- Thickness strain equals minus the sum of the two membrane (in-plane) strains.[^R0566]

### Thinning and thickening by strain ratio
- For beta greater than -1 the sheet thins; for beta between -1 and -2 the sheet thickens, which can occur at the flange edge.[^R0132]
- For drawing (beta = -1) thickness strain is zero, so thickness remains constant.[^R0132]
- For equal biaxial stretching (beta = 1) thickness strain is -2 eps1, so the sheet thins twice as fast as the major strain increases; this is the fastest thinning per unit major strain.[^R0132][^R0560]
- In plane stress with beta = 0 the new thickness is t = t0 exp(-eps1), so thinning follows the major strain.[^R0412]

### Worked example
- An element with eps1 = 0.015 and beta = 0 thinned from 0.5 mm, giving a new thickness of about 0.485 mm in one region and about 0.456 mm to 0.476 mm in more strained regions.[^R0412]

### Measurement and application
- Thickness strain can be obtained from measured thickness or from in-plane strains under constant volume.[^R0455][^R0132]
- In hemispherical deep drawing, thickness strains predicted by rigid-plastic FEM were compared with Woo's experimental distributions.[^R0455]

# Equations
- $\varepsilon_3=\ln\frac{t}{t_0}=-(1+\beta)\varepsilon_1$, where $\varepsilon_3$ is thickness strain, $t$ current thickness, $t_0$ initial thickness, $\beta$ strain ratio and $\varepsilon_1$ major in-plane principal strain.[^R0132][^R0560]
- $t=t_0\exp[-(1+\beta)\varepsilon_1]$, giving current thickness from original thickness and principal strains.[^R0132][^R0560]
- $t=\frac{t_0 d_0^2}{d_1 d_2}$, giving current thickness from constant volume of a grid element, where $d_0$ is original circle diameter, $d_1,d_2$ are ellipse axes and $t_0$ original thickness.[^R0132]
- $\varepsilon_t=\ln\frac{t}{t_0}=-(\varepsilon_\phi+\varepsilon_\theta)$, where $\varepsilon_\phi,\varepsilon_\theta$ are in-plane principal strains.[^R0566]
- $\varepsilon_h=\ln(h/h_0)$, where $h$ is current and $h_0$ initial sheet thickness.[^R0455]

# Practical guidance
- Use the strain ratio beta to predict whether a region will thin (beta greater than -1), stay constant (beta = -1) or thicken (beta between -1 and -2) when assessing thinning in forming.[^R0132]

# Related concepts

- [effective strain](/plasticity/effective-strain.md)
- [circle grid analysis](/testing_characterisation/circle-grid-analysis.md)
- [strain path](/formability_failure/strain-path.md)
- [thinning](/formability_failure/sheet-thinning.md)
- [wrinkling](/quality_defects/wrinkling.md)
- [volume constancy](/plasticity/volume-constancy.md)
- [instability](/formability_failure/instability.md)
- [deep drawing](/process_design_simulation/deep-drawing.md)
- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [strain ratio](/plasticity/strain-ratio.md)
- [sheet tension](/springback_residual/sheet-tension.md)
- [punch shape effect on stretching](/formability_failure/punch-shape-effect-on-stretching.md)

[^R0132]: Mechanics of Sheet Metal Forming, Week 3 Lecture 6: Sheet Deformation in Plane Stress (), p. 5, 7, 8, 9, 10
[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 100, 101, 105, 106
[^R0455]: Friction and Lubrication in Sheet Metal Forming (1978), p. 359, 370
[^R0560]: 3 Deformation of sheet in plane stres - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 3, 4
[^R0566]: 9 Stretching circular shells - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 1, 5
