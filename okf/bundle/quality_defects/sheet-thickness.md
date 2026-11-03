---
type: Property
title: sheet thickness
description: Sheet thickness is the nominal thickness of the blank, a geometric parameter that governs forming forces, energy, springback, formability and design rules in sheet metal forming.
tags:
- sheet metal
- thickness
- springback
- formability
- forming force
- design rules
aliases:
- stock thickness
sources:
- id: R0059
  resource: /references/R0059.md
  title: Prediction of forming limit diagrams for steel sheets with an artificial neural network and comparison with empirical and theoretical models
- id: R0150
  resource: /references/R0150.md
  title: Metal stamping (Lecture 2)
- id: R0253
  resource: /references/R0253.md
  title: What Is Sheet Metal Gauge?
- id: R0268
  resource: /references/R0268.md
  title: Robotized Incremental Sheet Forming trajectory control using deep neural network for force/torque compensator and task-space error tracking controller
- id: R0316
  resource: /references/R0316.md
  title: Wrinkling of Curved Thin Sheet Metal
- id: R0359
  resource: /references/R0359.md
  title: 'Optimizing Formability in the Production of 304 Stainless Steel Parts: A Comprehensive Study Using SIMULIA ABAQUS and Taguchi Method'
- id: R0386
  resource: /references/R0386.md
  title: Determination of the Wrinkling Limit Curve in Sheet Metal
- id: R0393
  resource: /references/R0393.md
  title: 'Factors Affecting on Springback in Sheet Metal Bending: A Review'
- id: R0395
  resource: /references/R0395.md
  title: Optimization of the Spring-Back in Roll Forming Process with Finite Element Simulation
- id: R0397
  resource: /references/R0397.md
  title: Springback Analysis in Bending Through Finite Element Method Based Artificial Neural Networks
- id: R0399
  resource: /references/R0399.md
  title: Springback Analysis in Sheet Metal Forming Using Modified Ludwik Stress-Strain Relation
- id: R0405
  resource: /references/R0405.md
  title: Handbook of Flexible and Smart Sheet Forming Techniques (ed. Ajay et al.)
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
- id: R0447
  resource: /references/R0447.md
  title: 'Single point incremental forming: state-of-the-art and prospects'
- id: R0536
  resource: /references/R0536.md
  title: 'A sustainability point of view on sheet metal forming operations: material wasting and energy consumption in incremental forming and stamping processes'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Sheet thickness, denoted t, is the nominal thickness of the metal blank and is a geometric property set by the application rather than a material property. It strongly influences forming forces, deformation energy, springback, wrinkling and tearing susceptibility, and the forming limit. It also sets many stamping design rules for holes, edges, bends and radii.

# Key facts

### Forming forces and energy
- Increasing thickness raises forming forces and deformation energy, and does not change the shape of the force curves.[^R0536]
- Increasing thickness from 1 mm to 2 mm for AA5754-H11 greatly increased forming reaction forces and torques and the resulting trajectory errors.[^R0268]
- Sheet thickness is the factor that affects energy consumption of a deep drawing operation the most.[^R0386]
- Energy consumption increases with sheet thickness.[^R0405]
- Power increases with thickness due to higher forming force, larger strain in the thickness direction and a larger contact area.[^R0405]
- Thicker sheet needs more bending force.[^R0253]

### Springback
- Springback is reported in conflicting directions across studies: one study finds springback decreases with increasing strip thickness and decreasing radius of curvature.[^R0393]
- Another study reports springback increases as sheet thickness increases in U-bending, with experiments and FEM agreeing.[^R0393]
- In V-bending, material thickness has a major influence on springback.[^R0393]
- Sheet thickness was the most sensitive of three studied factors for springback angle, and springback increases with thickness.[^R0395]
- Springback ratio increases with sheet thickness up to about 2 mm, after which it becomes nearly constant.[^R0399]
- Springback amounts decrease as workpiece thickness increases.[^R0397]
- Springback is governed by the die radius-to-thickness ratio Ro/t; larger Ro/t gives less springback in bending.[^R0399]

### Formability and wrinkling
- Wrinkling becomes more likely as the ratio of sheet thickness to radius of curvature decreases.[^R0316]
- Thinner sheets are more susceptible to failure by tearing and wrinkling than thicker sheets.[^R0386]
- Increasing sheet thickness raises FLD0 even in plane strain, because the neck becomes more diffuse and localization is delayed until the neck spans the full thickness.[^R0412]
- Thickness contributed about 30.4% of the variation in FLD_CRT, with levels 1, 1.2 and 1.5 mm.[^R0359]
- Sheet thickness contributed about 15.28% of the ANN output influence.[^R0059]
- Increasing initial sheet thickness raises the maximum draw angle, and rigid-body translation decreases with increasing thickness or yield stress.[^R0447]

### Design rules and cost
- Minimum distance from a hole edge to the blank edge is about one stock thickness.[^R0150]
- Distance from a hole to a bend is at least 1.5 times stock thickness plus bend radius.[^R0150]
- Long narrow sections should be at least 1.5 times stock thickness wide to avoid fragile punches and distortion.[^R0150]
- Thicker sheets cost more and can take longer to cut.[^R0253]
- Stocked thicknesses for Fabworks 1008 steel include 0.048 in (1.22 mm), 0.059 in (1.50 mm), 0.074 in (1.88 mm), 0.104 in (2.64 mm), 0.119 in (3.02 mm), 0.135 in (3.43 mm) and 0.187 in (4.75 mm).[^R0253]
- Sheets in general practice are typically up to about 2.5 to 3 mm.[^R0412]
- The stamped part specification requires a minimum nominal thickness of 1 mm.[^R0359]

# Equations
- $t$: sheet thickness (mm).
- $R_o/t$: ratio of die radius $R_o$ to sheet thickness $t$; larger values give less springback in bending.[^R0399]
- Ratio of sheet thickness to radius of curvature $t/R$: wrinkling becomes more likely as this ratio decreases.[^R0316]

# Practical guidance
- Designing around stocked sheet thicknesses can reduce cost and lead time.[^R0253]
- Thinner sheets reduce energy and material use in deep drawing, but are more prone to tearing and wrinkling.[^R0386]

# Related concepts

- [springback](/springback_residual/springback.md)
- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [wrinkling](/quality_defects/wrinkling.md)
- [NADDRG empirical model](/formability_failure/naddrg-empirical-model.md)
- [piercing](/tooling_equipment/piercing.md)
- [drawing](/process_design_simulation/drawing.md)
- [forming](/formability_failure/forming.md)
- [sheet metal gauge](/testing_characterisation/sheet-metal-gauge.md)
- [bend radius](/springback_residual/bend-radius.md)
- [bending force](/tooling_equipment/bending-force.md)
- [reaction force and torque](/tooling_equipment/reaction-force-and-torque.md)
- [tool center point error](/quality_defects/tool-center-point-error.md)

[^R0059]: Prediction of forming limit diagrams for steel sheets with an artificial neural network and comparison with empirical and theoretical models (2024), p. 5, 19
[^R0150]: Metal stamping (Lecture 2) (), p. 3, 4, 7
[^R0253]: What Is Sheet Metal Gauge? (), p. 5, 6, 8
[^R0268]: Robotized Incremental Sheet Forming trajectory control using deep neural network for force/torque compensator and task-space error tracking controller (2025), p. 2, 3, 4
[^R0316]: Wrinkling of Curved Thin Sheet Metal (1985), p. 7
[^R0359]: Optimizing Formability in the Production of 304 Stainless Steel Parts: A Comprehensive Study Using SIMULIA ABAQUS and Taguchi Method (2023), p. 2, 6, 7
[^R0386]: Determination of the Wrinkling Limit Curve in Sheet Metal (2023), p. 1, 2
[^R0393]: Factors Affecting on Springback in Sheet Metal Bending: A Review (2014), p. 1, 3, 4
[^R0395]: Optimization of the Spring-Back in Roll Forming Process with Finite Element Simulation (2016), p. 3, 4
[^R0397]: Springback Analysis in Bending Through Finite Element Method Based Artificial Neural Networks (2013), p. 85
[^R0399]: Springback Analysis in Sheet Metal Forming Using Modified Ludwik Stress-Strain Relation (2013), p. 8, 10
[^R0405]: Handbook of Flexible and Smart Sheet Forming Techniques (ed. Ajay et al.) (2023), p. 68, 71
[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 172
[^R0447]: Single point incremental forming: state-of-the-art and prospects (2018), p. 5, 12
[^R0536]: A sustainability point of view on sheet metal forming operations: material wasting and energy consumption in incremental forming and stamping processes (2012), p. 8, 10
