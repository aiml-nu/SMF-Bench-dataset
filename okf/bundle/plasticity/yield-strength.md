---
type: Property
title: yield strength
description: Yield strength is the stress at which a sheet or metal begins to deform plastically, the limit used in yield criteria and a driver of springback and forming loads.
tags:
- yield strength
- plasticity
- springback
- high strength steel
- proof stress
- forming
sources:
- id: R0052
  resource: /references/R0052.md
  title: 'Unsupervised Deep Learning for Advanced Forming Limit Analysis in Sheet Metal: A Tensile Test-Based Approach'
- id: R0061
  resource: /references/R0061.md
  title: Analysis Tool of Failure Criteria Validation Using Experimental Data in Engineering Material Safety Assessment
- id: R0077
  resource: /references/R0077.md
  title: Structural Mechanics Module User's Guide
- id: R0088
  resource: /references/R0088.md
  title: A method for modifying the forming tool geometry in order to compensate for springback effects
- id: R0098
  resource: /references/R0098.md
  title: Experimental identification of CP-Cu yield surface and its evolution due to complex loading pre-deformation
- id: R0100
  resource: /references/R0100.md
  title: Yield Surface Identification of Functional Materials and Its Evolution Reflecting Deformation History under Complex Loadings
- id: R0151
  resource: /references/R0151.md
  title: Sheet Metal Forming (2.810 lecture 6)
- id: R0212
  resource: /references/R0212.md
  title: Work Hardening of Ultra-High-Strength Steels and Influence of Temperature on Their Strain Hardening Behaviour (S960MC and S1100)
- id: R0279
  resource: /references/R0279.md
  title: 'The strain path dependence of plastic deformation response of AA5754: Experiment and modeling'
- id: R0327
  resource: /references/R0327.md
  title: Mechanical Metallurgy of Flat-Rolled Metal Products (Chapter 1) in Handbook of Metalforming Processes
- id: R0348
  resource: /references/R0348.md
  title: Residual Stresses and the Bauschinger Effect
- id: R0352
  resource: /references/R0352.md
  title: Understanding and Controlling End-Flare Error in Rollforming
- id: R0356
  resource: /references/R0356.md
  title: Post-forming, electro-plastic effect internal stress reduction in AA5754 aluminium alloy
- id: R0360
  resource: /references/R0360.md
  title: Finite Element Analysis of Sheet Metal Forming Process
- id: R0368
  resource: /references/R0368.md
  title: Concept of Strain Hardening and Effects of Mechanical Working
- id: R0376
  resource: /references/R0376.md
  title: 'MMSM 1 - Handout: Plasticity and Hardening'
- id: R0377
  resource: /references/R0377.md
  title: Strain Hardening (Plasticity course notes)
- id: R0397
  resource: /references/R0397.md
  title: Springback Analysis in Bending Through Finite Element Method Based Artificial Neural Networks
- id: R0401
  resource: /references/R0401.md
  title: Work-hardening Behavior and Springback Simulation of Lean Duplex Stainless Steel (NSSC 2120)
- id: R0403
  resource: /references/R0403.md
  title: 'Metal Forming Processes: Fundamentals (Z. Huda)'
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
- id: R0452
  resource: /references/R0452.md
  title: Springback (AHSS Application Guidelines)
- id: R0463
  resource: /references/R0463.md
  title: Contact pressure evolution and its relation to wear in sheet metal forming
- id: R0481
  resource: /references/R0481.md
  title: 'Contour Roll Forming (ASM Handbook Vol. 14B, Metalworking: Sheet Forming)'
- id: R0485
  resource: /references/R0485.md
  title: '2.008 (S25) Lecture 20: Metal Deforming: Forging, Extrusion, Sheet Metal: Processes and Equipment'
- id: R0490
  resource: /references/R0490.md
  title: Roll Forming Handbook
- id: R0504
  resource: /references/R0504.md
  title: 'ISO 6892-1:2019 Metallic materials — Tensile testing — Part 1: Method of test at room temperature'
- id: R0513
  resource: /references/R0513.md
  title: The effect of process and geometric parameters on longitudinal edge strain and product defects in cold roll forming
- id: R0514
  resource: /references/R0514.md
  title: Criteria for Predicting Skid Line by Simulation
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Yield strength is the stress at which a material begins to deform plastically, marking the transition from elastic to irreversible deformation. It is commonly determined from uniaxial tensile testing, usually by the 0.2% offset (proof stress) method. It serves as the limit in yield criteria such as Tresca and von Mises and sets the stress level for elastic-plastic forming models.[^R0100][^R0376][^R0061][^R0212]

# Key facts

### Definition and measurement
- Yield strength is commonly the 0.2% offset value; 0.1% or 0.5% offset is used when specified; for sharp yield points the lower yield stress is taken.[^R0327]
- The 0.2% offset yield strength is also called 0.2% proof stress, 0.2% proof strength or 0.2% yield stress.[^R0077]
- Yield strength is the stress that produces a specified permanent strain, typically 0.2%.[^R0376]
- Upper yield strength ReH is the maximum stress before the first decrease in force; lower yield strength ReL is the lowest stress during plastic yielding, ignoring initial transient effects.[^R0504]
- Yield strength equals the force at the upper yield point divided by the original cross-sectional area.[^R0403]
- Initial yield stress is the load at yielding divided by the initial cross-sectional area; the 0.2 percent strain offset line parallel to the elastic slope is used when the elastic-plastic transition is smooth.[^R0412]
- In this study yield strength is measured as the 0.1 % offset proof stress.[^R0279]
- In one study the yield point was arbitrarily defined as the proportional limit.[^R0348]
- Tresca and von Mises use the uniaxial tensile yield strength as the reference limit, with the shear yield strength taken as half of it.[^R0061]

### Influencing factors
- Polished surfaces tend to raise measured yield strength because they minimise stress concentration points, while rough surfaces with micro-cracks reduce it.[^R0100]
- Thinner or micro/nano-scale samples can show apparently higher yield strength (size effect) because fewer slip systems are available for deformation.[^R0100]
- Specimens for strength testing must be free of surface defects, since scratches or voids create local stress concentrations that cause early deformation.[^R0100]
- Yield strength increases with percent cold working.[^R0368][^R0088]
- Reported yield strengths of pure copper range from about 70 to 300 MPa depending on grain size, purity, processing and heat treatment.[^R0098]
- Commercially pure copper had a 0.2 % proof strength of 286 MPa (solid specimen) and 264 MPa (tubular specimen).[^R0098]
- Yield strength of pre-strained AA5754 during uniaxial reloading decreases with increasing pre-strain above about 10 % because of dynamic recovery.[^R0279]
- Plastic deformation in one direction lowers the yield strength in the opposite direction through the Bauschinger effect.[^R0348]
- In perfect plasticity the yield strength is constant regardless of deformation, whereas in strain hardening it increases with plastic deformation.[^R0377]
- Plastic flow of a metal depends on the amount of deformation and is insensitive to the rate of deformation.[^R0377]
- For S960MC, yield strength falls from 1115 MPa at room temperature to 30 MPa at 900 °C; for S1100 it falls from 1088 MPa to 36 MPa at 900 °C.[^R0212]
- Parent-material minimum 0.2% proof strengths were 1028 MPa for S960 and 1126 MPa for S1100 at room temperature.[^R0212]
- After about 6.25% pre-strain the AA5754H22 yield strength was about 184 MPa; pulses below 1000 A·ms/mm2 left it unchanged, pulses near 2200 A·ms/mm2 reduced it to about 175 MPa, near 4500 A·ms/mm2 to about 160 MPa (still above the virgin value of 150 MPa), and above about 4800 A·ms/mm2 it fell suddenly to about 100 MPa.[^R0356]

### Material values reported
- Typical yield strengths in the lecture table are about 50,000 psi for Al 2024-T3, 14,000 psi for commercial pure aluminum (99.0%), 33,000 psi for mild steel and 80,000 psi for titanium.[^R0151]
- Mild steel and aluminum 5052-H32 both have yield strength of about 33,000 psi, while aluminum 2024-T3 has about 50,000 psi.[^R0151]
- Yield strengths were 185, 325, 286 and 340 MPa for steels 1 to 4 in the air bending study.[^R0397]
- For 12L14 steel the intercept where plastic flow begins is roughly 500 MPa on the true stress-strain curve.[^R0485]
- Yield strength (Rp0.2) was 446 MPa for DP600 2 mm, 764 MPa for DP1000 2 mm and 932 MPa for MS900 2 mm.[^R0513]
- Yield strength was 173.8 MPa for DX54D at 0.8 mm, 154.4 MPa for AA6016 and 580.2 MPa for DP800.[^R0052]
- The yield strength of DX51D galvanized steel used in the study is 277 MPa.[^R0352]
- The sheet model uses uniaxial yield strength 550 MPa.[^R0360]
- NSSC 2120 0.2% proof stress is 613 MPa versus 300 MPa for SUS304.[^R0401]
- Yield strength of AL6061-T6 1.0 mm sheet is 119 MPa.[^R0514]
- Annealed brass and mild steel show yield strengths of roughly 70-200 MPa and 200-400 MPa respectively.[^R0403]
- AHSS and UHSS have yield strengths more than triple those of traditional softer steel grades.[^R0513]
- AHSS grades generally have lower yield strength than conventional HSLA at the same tensile strength.[^R0452]

### Effects on forming
- Higher yield strength with a modest modulus increases elastic recovery and thus springback.[^R0151][^R0401]
- The springback effect gets larger when forming with materials of high yield strength.[^R0088]
- Higher yield strength material exhibits much higher von Mises stress values than lower yield strength material in the same bending applications; yield strength is the dominant factor for maximum von Mises stress in air bending, more than thickness or bending angle.[^R0397]
- The simulated von Mises stresses reached or marginally exceeded the yield strength of the DX51D steel.[^R0352]
- Uniform and total elongation both decrease as yield strength increases.[^R0327]
- The formability range lies between yield strength and ultimate tensile strength on the stress-strain curve.[^R0485]
- Difficulty in holding size and angle tolerance increases as work metal yield strength increases.[^R0481]
- Increasing blank yield strength raises both maximum and steady-state peak contact pressure, with similar percentage changes, due to higher resistance to bending.[^R0463]
- Blank initial yield strength; increasing it raises die contact pressure roughly linearly.[^R0463]
- Once yield strength is exceeded, plastic deformation starts; loads below it return the blank to flat.[^R0452]
- The compensation method for springback is applicable regardless of yield strength, but it is most valuable for materials with large springback such as high strength steel and aluminium.[^R0088]
- Yield strength is the stress at the onset of plastic deformation on the stress-strain curve.[^R0485]

# Equations
- Yield strength from upper yield point: $\sigma_{ys}=\frac{F_{UYP}}{A_o}$, where $F_{UYP}$ is the force at the upper yield point and $A_o$ the original cross-sectional area.[^R0403]
- Initial yield stress: $\sigma_{f0} = \frac{P_y}{A_0}$, where $P_y$ is the load at yielding and $A_0$ the initial area.[^R0412]
- Engineering stress: $\sigma = \frac{F}{A_0}$, where $\sigma$ is stress, $F$ the test load and $A_0$ the original cross-sectional area; e.g. 2000 lb on 0.1 in.² gives 20,000 psi.[^R0490]

# Practical guidance
- Specimens for strength testing should be free of surface defects, since scratches or voids cause early deformation.[^R0100]
- Because springback grows with yield strength, compensation is most valuable for high strength steel and aluminium.[^R0088]

# Related concepts

- [springback](/springback_residual/springback.md)
- [tensile strength](/plasticity/tensile-strength.md)
- [elastic modulus](/plasticity/elastic-modulus.md)
- [ultimate tensile strength](/plasticity/ultimate-tensile-strength.md)
- [strain hardening](/hardening_microstructure/strain-hardening.md)
- [von mises yield criterion](/plasticity/von-mises-yield-criterion.md)
- [work hardening](/hardening_microstructure/work-hardening.md)
- [yield point](/plasticity/yield-point.md)
- [plastic deformation](/plasticity/plastic-deformation.md)
- [stress strain curve](/plasticity/stress-strain-curve.md)
- [strain hardening exponent](/hardening_microstructure/strain-hardening-exponent.md)
- [tensile test](/testing_characterisation/tensile-test.md)

[^R0052]: Unsupervised Deep Learning for Advanced Forming Limit Analysis in Sheet Metal: A Tensile Test-Based Approach (2023), p. 3
[^R0061]: Analysis Tool of Failure Criteria Validation Using Experimental Data in Engineering Material Safety Assessment (2025), p. 7
[^R0077]: Structural Mechanics Module User's Guide (2017), p. 247
[^R0088]: A method for modifying the forming tool geometry in order to compensate for springback effects (2003), p. 2
[^R0098]: Experimental identification of CP-Cu yield surface and its evolution due to complex loading pre-deformation (2025), p. 5
[^R0100]: Yield Surface Identification of Functional Materials and Its Evolution Reflecting Deformation History under Complex Loadings (2025), p. 73, 74
[^R0151]: Sheet Metal Forming (2.810 lecture 6) (2015), p. 46, 48, 49, 50
[^R0212]: Work Hardening of Ultra-High-Strength Steels and Influence of Temperature on Their Strain Hardening Behaviour (S960MC and S1100) (2023), p. 34, 47, 58
[^R0279]: The strain path dependence of plastic deformation response of AA5754: Experiment and modeling (2013), p. 2, 3
[^R0327]: Mechanical Metallurgy of Flat-Rolled Metal Products (Chapter 1) in Handbook of Metalforming Processes (1999), p. 40, 41, 43
[^R0348]: Residual Stresses and the Bauschinger Effect (1965), p. 6, 44
[^R0352]: Understanding and Controlling End-Flare Error in Rollforming (2025), p. 4, 6
[^R0356]: Post-forming, electro-plastic effect internal stress reduction in AA5754 aluminium alloy (2022), p. 4, 8
[^R0360]: Finite Element Analysis of Sheet Metal Forming Process (2009), p. 8
[^R0368]: Concept of Strain Hardening and Effects of Mechanical Working (), p. 1
[^R0376]: MMSM 1 - Handout: Plasticity and Hardening (), p. 1, 2
[^R0377]: Strain Hardening (Plasticity course notes) (2014), p. 1, 2, 6
[^R0397]: Springback Analysis in Bending Through Finite Element Method Based Artificial Neural Networks (2013), p. 47, 48, 92
[^R0401]: Work-hardening Behavior and Springback Simulation of Lean Duplex Stainless Steel (NSSC 2120) (2021), p. 2, 3
[^R0403]: Metal Forming Processes: Fundamentals (Z. Huda) (2024), p. 47
[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 17
[^R0452]: Springback (AHSS Application Guidelines) (2021), p. 2, 5, 6
[^R0463]: Contact pressure evolution and its relation to wear in sheet metal forming (2008), p. 8, 9
[^R0481]: Contour Roll Forming (ASM Handbook Vol. 14B, Metalworking: Sheet Forming) (2006), p. 2
[^R0485]: 2.008 (S25) Lecture 20: Metal Deforming: Forging, Extrusion, Sheet Metal: Processes and Equipment (2025), p. 6, 7, 27
[^R0490]: Roll Forming Handbook (2005), p. 167, 168
[^R0504]: ISO 6892-1:2019 Metallic materials — Tensile testing — Part 1: Method of test at room temperature (2019), p. 6
[^R0513]: The effect of process and geometric parameters on longitudinal edge strain and product defects in cold roll forming (2017), p. 2, 3
[^R0514]: Criteria for Predicting Skid Line by Simulation (2017), p. 5, 14
