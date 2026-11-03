---
type: Process
title: finite element simulation
description: Numerical method that predicts sheet forming outcomes such as shape, stresses, forces, strains, failure and springback before physical trials.
tags:
- finite element
- springback
- sheet forming
- simulation
- constitutive model
- friction
sources:
- id: R0045
  resource: /references/R0045.md
  title: Study of Anisotropic Behavior in Sheet Metal Forming
- id: R0081
  resource: /references/R0081.md
  title: Die Surface Compensation Based on the Springback
- id: R0082
  resource: /references/R0082.md
  title: The Stamping Springback Compensation Technology Study for An Auto B Pillar
- id: R0091
  resource: /references/R0091.md
  title: The development of a finite elements based springback compensation tool for sheet metal products
- id: R0270
  resource: /references/R0270.md
  title: Forming Strategies for Robotic Incremental Sheet Forming
- id: R0300
  resource: /references/R0300.md
  title: Path-dependent plasticity and 3D discrete forming
- id: R0326
  resource: /references/R0326.md
  title: The Application of Flow Stress Model to Sheet Metal Forming Simulation
- id: R0354
  resource: /references/R0354.md
  title: Research on Springback Simulation in Rubber Diaphragm Forming of Aircraft U-Shaped Parts Based on Autoform
- id: R0359
  resource: /references/R0359.md
  title: 'Optimizing Formability in the Production of 304 Stainless Steel Parts: A Comprehensive Study Using SIMULIA ABAQUS and Taguchi Method'
- id: R0385
  resource: /references/R0385.md
  title: Analysis of Side-Wall Wrinkling in Deep Drawing Processes
- id: R0393
  resource: /references/R0393.md
  title: 'Factors Affecting on Springback in Sheet Metal Bending: A Review'
- id: R0395
  resource: /references/R0395.md
  title: Optimization of the Spring-Back in Roll Forming Process with Finite Element Simulation
- id: R0431
  resource: /references/R0431.md
  title: A review on hot stamping
- id: R0435
  resource: /references/R0435.md
  title: 'Investigation of deformation and failure features in hot stamping of AA6082: Experimentation and modelling'
- id: R0446
  resource: /references/R0446.md
  title: Microstructures, Forming Limit and Failure Analyses of Inconel 718 Sheets for Fabrication of Aerospace Components
- id: R0451
  resource: /references/R0451.md
  title: Springback prediction and validation in hot forming of a double-curved component in alloy 718
- id: R0475
  resource: /references/R0475.md
  title: Tribological investigations on aluminum alloys at different contact conditions for simulation of deep drawing processes
- id: R0484
  resource: /references/R0484.md
  title: A Data-Based Tool Failure Prevention Approach in Progressive Die Stamping
- id: R0486
  resource: /references/R0486.md
  title: 'Aluminium Automotive Manual - Manufacturing: 3 Forming'
- id: R0500
  resource: /references/R0500.md
  title: Prediction of six or eight ears in a drawn cup based on a new anisotropic yield function
- id: R0508
  resource: /references/R0508.md
  title: Characterization and Prediction of Plane Strain Bendability in Advanced High-Strength Steels
- id: R0518
  resource: /references/R0518.md
  title: Prediction and assessment of skid line formation during deep drawing of sheet metal components by using FEM simulation
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Finite element (FE) simulation is a numerical method used to predict the formed shape, internal stresses, process forces, strain distributions, wrinkling, failure and springback of sheet forming operations. It is run before physical trials to reduce trial-and-error and tooling iterations. Its results depend strongly on the material model, friction and numerical settings used.

# Key facts

### Capabilities
- FE simulation can predict the final shape, internal stresses and process forces of realistic industrial forming operations.[^R0091]
- Finite element analysis gives reasonable shape accuracy and is a cheaper way to check sheet failure before experiments.[^R0270]
- Simulation allows analysis of process parameter changes at low expense and early identification of forming limits, reducing risk before equipment investment.[^R0486]
- Finite element simulation can be preferred over plastic bifurcation analysis for wrinkling because of its simplicity and reliability.[^R0385]
- A calibrated finite element model predicted the limit dome height, strain distribution and failure location of IN718 sheets in agreement with experiments.[^R0446]
- Simulated stress and strain distributions of discrete die samples compared well with experimental results.[^R0300]
- FEM simulations of V-bending were validated against experiments by comparing bending force and springback angle across punch heights and stroke.[^R0393]
- Virtual metal forming process design using FE simulation with calibrated alloy-specific models can be extended to other alloys when material models and data are available.[^R0435]

### Springback
- For industrial deep drawn products the accuracy of springback predictions had not yet reached an acceptable level.[^R0091]
- Springback predictions from simulation are used to compensate the die shape; the springback simulation is imported from the forming result file into a springback module.[^R0081]
- A 2D U-draw bending study found blank holder force, friction, spatial and time integration schemes and constitutive laws all influence springback.[^R0082]
- Punch velocity, bending parameters and material also influence springback.[^R0082]
- Simulation accuracy at large strain depends on the flow stress model used, and inaccurate flow stress beyond necking can affect springback prediction.[^R0326]
- Free springback was computed with three datum points constraining rigid-body motion; the simulation matched observed physical trends.[^R0354]
- Assembly constraints can be applied in a second, mainly elastic FE calculation to evaluate springback in the assembled product; assembly forces above about 30 N are unacceptable for car body panels.[^R0091]

### Modelling choices
- Shell elements (S4R) are used for plane stress models and solid elements (C3D8R) for three-dimensional stress models; dies are modelled as discrete rigid bodies.[^R0045]
- Selecting an appropriate constitutive model is crucial for predicting wrinkles at the correct time and in the correct form.[^R0385]
- Friction model inputs strongly affect predicted forces and thickness in deep drawing.[^R0500]
- The thickness stress parameter accounts for surface pressure from tool reaction forces and blank holder pressure, causing extra local thinning when sheet is bent over a sharp tool radius, which matters for skid line formation.[^R0518]
- Inverse approach finite element methods are combined with optimisation procedures to design blanks and process parameters.[^R0300]
- Hot forming simulations use coupled thermo-mechanical analysis; realistic simulation must consider mechanical, thermal and microstructural interaction through heat transfer, flow behaviour and phase transformation.[^R0431][^R0451]

### Reported model settings
- Aluminium was modelled with 70 GPa elastic modulus, Poisson's ratio 0.3, density 2700 kg/m3, and tangential contact with friction coefficient 0.1 using penalty contact.[^R0270]
- Friction coefficient was 0.15 between sheet and lower die and 0.3 for other contacts; forming pressure was 5 MPa with 11 through-thickness integration points.[^R0354]
- Friction was modelled with a Coulomb coefficient of 0.1 and a Tresca friction factor of 0.2.[^R0484]
- Hot forming tools were modelled as rigid, the die moved at 500 mm/s with a scale factor of 100, and a static and dynamic Coulomb friction coefficient of 0.40 was used.[^R0451]
- Simulations of deformable dies used tungsten carbide Young's modulus 520 GPa and 1.3343 tool steel Young's modulus 226.5 GPa.[^R0484]

# Practical guidance
- Hydroforming development is iterative; a virtual FE process check is recommended before prototyping, and prototyping should only start if the virtual process is successful.[^R0486]
- Hydroforming simulation involves nonlinear material behaviour, finite deformation, frictional contact with large sliding, pressure-dependent loads and buckling, so expertise is required.[^R0486]
- Punch velocity, bending parameters and material should be considered during design to obtain adequate dimensional accuracy.[^R0082]
- Plane strain fracture strains predicted from bend tests can feed forming and crash CAE simulations of AHSS.[^R0508]

# Related concepts

- [springback](/springback_residual/springback.md)
- [taguchi method](/process_design_simulation/taguchi-method.md)
- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [heat transfer coefficient](/rate_temperature/heat-transfer-coefficient.md)
- [process window](/process_design_simulation/process-window.md)
- [Yld2000-3d](/plasticity/yld2000-3d.md)
- [thickness stress](/plasticity/thickness-stress.md)
- [die surface compensation](/springback_residual/die-surface-compensation.md)
- [blank holder force](/tooling_equipment/blank-holder-force.md)
- [computer aided engineering simulation](/process_design_simulation/computer-aided-engineering-simulation.md)
- [springback compensation](/springback_residual/springback-compensation.md)
- [compensation method](/process_design_simulation/compensation-method.md)

[^R0045]: Study of Anisotropic Behavior in Sheet Metal Forming (2024), p. 9, 10, 12, 13
[^R0081]: Die Surface Compensation Based on the Springback (2012), p. 1, 5
[^R0082]: The Stamping Springback Compensation Technology Study for An Auto B Pillar (2018), p. 1
[^R0091]: The development of a finite elements based springback compensation tool for sheet metal products (2005), p. 1, 2
[^R0270]: Forming Strategies for Robotic Incremental Sheet Forming (2022), p. 7
[^R0300]: Path-dependent plasticity and 3D discrete forming (2005), p. 1, 3, 4
[^R0326]: The Application of Flow Stress Model to Sheet Metal Forming Simulation (2010), p. 4, 5, 6
[^R0354]: Research on Springback Simulation in Rubber Diaphragm Forming of Aircraft U-Shaped Parts Based on Autoform (2025), p. 6, 7, 16
[^R0385]: Analysis of Side-Wall Wrinkling in Deep Drawing Processes (2022), p. 1, 5
[^R0393]: Factors Affecting on Springback in Sheet Metal Bending: A Review (2014), p. 2, 3
[^R0431]: A review on hot stamping (2010), p. 15
[^R0435]: Investigation of deformation and failure features in hot stamping of AA6082: Experimentation and modelling (2012), p. 9, 10, 12
[^R0446]: Microstructures, Forming Limit and Failure Analyses of Inconel 718 Sheets for Fabrication of Aerospace Components (2017), p. 17
[^R0451]: Springback prediction and validation in hot forming of a double-curved component in alloy 718 (2021), p. 10, 11
[^R0484]: A Data-Based Tool Failure Prevention Approach in Progressive Die Stamping (2023), p. 5, 6
[^R0486]: Aluminium Automotive Manual - Manufacturing: 3 Forming (2002), p. 83, 84
[^R0500]: Prediction of six or eight ears in a drawn cup based on a new anisotropic yield function (2006), p. 6, 10, 13
[^R0508]: Characterization and Prediction of Plane Strain Bendability in Advanced High-Strength Steels (2023), p. 18
[^R0518]: Prediction and assessment of skid line formation during deep drawing of sheet metal components by using FEM simulation (2021), p. 4, 5
