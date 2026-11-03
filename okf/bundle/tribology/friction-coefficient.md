---
type: Property
title: friction coefficient
description: The friction coefficient is the dimensionless ratio of tangential friction force to normal load at a sliding or stuck contact, and its value depends strongly on test method, environment, surface condition and process variables.
tags:
- friction
- coulomb friction
- tribology
- sheet metal forming
- contact
- lubrication
sources:
- id: R0025
  resource: /references/R0025.md
  title: Measuring Friction at an Interface Using Nonlinear Ultrasonic Response
- id: R0027
  resource: /references/R0027.md
  title: Characterization and Modeling of Engineering Friction and Wear with LS-DYNA
- id: R0057
  resource: /references/R0057.md
  title: Analysis of formability of advanced high strength steel sheets with phenomenologically based failure criteria with separate treatment of instability, shear and normal fracture
- id: R0069
  resource: /references/R0069.md
  title: 'A Comprehensive Benchmark Dataset for Sheet Metal Forming: Advancing Machine Learning and Surrogate Modelling in Process Simulations'
- id: R0090
  resource: /references/R0090.md
  title: Compensation of Springback Deformation in Sheet Metal Forming Analysis
- id: R0148
  resource: /references/R0148.md
  title: Lightweight Metal Stamping Optimization Enabled by Artificial Intelligence (ORNL/SPR-2024/3746)
- id: R0302
  resource: /references/R0302.md
  title: 'Strain path dependency in sheet metal: Experiments and models'
- id: R0317
  resource: /references/R0317.md
  title: 'Applied Metal Forming: Including FEM Analysis'
- id: R0326
  resource: /references/R0326.md
  title: The Application of Flow Stress Model to Sheet Metal Forming Simulation
- id: R0353
  resource: /references/R0353.md
  title: Simulation of metal forming - Visualization of invisible phenomena in the digital era
- id: R0359
  resource: /references/R0359.md
  title: 'Optimizing Formability in the Production of 304 Stainless Steel Parts: A Comprehensive Study Using SIMULIA ABAQUS and Taguchi Method'
- id: R0383
  resource: /references/R0383.md
  title: Effect of Various Parameters on the Wrinkling In Deep Drawing Cylindrical Cups
- id: R0385
  resource: /references/R0385.md
  title: Analysis of Side-Wall Wrinkling in Deep Drawing Processes
- id: R0389
  resource: /references/R0389.md
  title: Analysis of Wrinkling in Deep Drawing Processes
- id: R0403
  resource: /references/R0403.md
  title: 'Metal Forming Processes: Fundamentals (Z. Huda)'
- id: R0431
  resource: /references/R0431.md
  title: A review on hot stamping
- id: R0436
  resource: /references/R0436.md
  title: 'Hot stamping of boron steel sheets with tailored properties: A review'
- id: R0438
  resource: /references/R0438.md
  title: A review on forming techniques for manufacturing lightweight complex-shaped aluminium panel components
- id: R0439
  resource: /references/R0439.md
  title: Episode 14 - Forming and Hot Stamping - presentations from FAU Erlangen and Imperial College
- id: R0451
  resource: /references/R0451.md
  title: Springback prediction and validation in hot forming of a double-curved component in alloy 718
- id: R0455
  resource: /references/R0455.md
  title: Friction and Lubrication in Sheet Metal Forming
- id: R0456
  resource: /references/R0456.md
  title: Drawbead Forces in Sheet Metal Forming
- id: R0457
  resource: /references/R0457.md
  title: Application of the bending-under-tension friction test to coated sheet steels
- id: R0461
  resource: /references/R0461.md
  title: Surface modification to improve friction and galling properties of forming tools
- id: R0463
  resource: /references/R0463.md
  title: Contact pressure evolution and its relation to wear in sheet metal forming
- id: R0465
  resource: /references/R0465.md
  title: 'Wear Mechanisms in Galling: Cold Work Tool Materials Sliding Against High-strength Carbon Steel Sheets'
- id: R0466
  resource: /references/R0466.md
  title: Effects of die surface patterning on lubrication in strip drawing
- id: R0469
  resource: /references/R0469.md
  title: Tribology in metal forming at elevated temperatures
- id: R0470
  resource: /references/R0470.md
  title: 'Multi-scale friction modeling for sheet metal forming: The mixed lubrication regime'
- id: R0471
  resource: /references/R0471.md
  title: 'Friction and lubrication modelling in sheet metal forming: Influence of lubrication amount, tool roughness and sheet coating on product quality'
- id: R0472
  resource: /references/R0472.md
  title: Friction and wear mechanisms during hot stamping of AlSi coated press hardening steel
- id: R0485
  resource: /references/R0485.md
  title: '2.008 (S25) Lecture 20: Metal Deforming: Forging, Extrusion, Sheet Metal: Processes and Equipment'
- id: R0499
  resource: /references/R0499.md
  title: 'A state of the art review of hydroforming technology: Its applications, research areas, history, and future in manufacturing'
- id: R0555
  resource: /references/R0555.md
  title: 'Chapter 1: mathematical background - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
- id: R0578
  resource: /references/R0578.md
  title: 'Chapter 11: sheetforming analysis - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The friction coefficient is the dimensionless ratio of the tangential friction force to the normal load (or contact pressure) at a sliding or stuck interface. Static and dynamic (kinetic) values must be distinguished. In forming and crash simulations it is commonly represented by a Coulomb friction law. [^R0025][^R0317]

# Key facts

### Measurement and definition
- Friction measurements depend strongly on the test method and environment, making friction hard to measure reliably. [^R0025][^R0025][^R0025]
- Friction is a system parameter rather than a material property, so friction results from different test procedures should not be directly compared. [^R0457]
- Under real sheet forming conditions the friction coefficient is hard to measure and may change during deformation. [^R0455][^R0456]
- Precise measurement is challenging in hot stamping because contact is non-isothermal and the coefficient depends on material pair, temperature, sliding speed, sliding distance, lubrication and surface roughness. [^R0438]
- Pin-on-disc is the most commonly used method but its contact differs from hot stamping; hot strip drawing best reproduces hot stamping contact. [^R0438]
- Pin-on-disc results (up to 0.8) are not suitable for sheet forming because the contact condition differs. [^R0431]
- In many high temperature tribometer tests friction was measured dry, a serious concern because lubricant is essential to avoid tool-workpiece contact. [^R0469]
- Static friction from the tilt-based sliding test equals tan of the tilt angle at which the upper specimen starts to slide. [^R0025][^R0025]
- Amontons' laws: friction force is proportional to normal load in sliding and independent of apparent contact area; the static coefficient is slightly higher than the kinetic coefficient. [^R0025]
- Metal-metal contact friction is roughly 0.2 from adhesion alone and about 0.2 to 0.3 when ploughing is included. [^R0025]

### Values reported
- Aluminium-alloy contact pairs in sliding tests gave about 0.4 with roughly 10% variation between pairs. [^R0025]
- Dry block-on-cylinder friction of H13 against AA6063 rose from about 1.00 to 1.50 between room temperature and 620 °C. [^R0469]
- Hot stamping pin-on-disc on 22MnB5 with Al-Si coating fell from 0.80 at 500 °C to 0.60 at 800 °C in dry conditions. [^R0469]
- Deep drawing type tests on Al-Si coated 22MnB5 showed the coefficient decreasing from about 0.6 to 0.3 as temperature rose; friction decreases with temperature and normal pressure, attributed to intermetallic Fe-Al formation. [^R0431]
- Strip drawing of SPHC against SKD61 gave lowest friction near 200-300 °C and about 0.18 at 800 °C. [^R0469][^R0469]
- Bending under tension of magnesium with DLC-coated tools gave 0.08 to 0.41 at 150-250 °C. [^R0469][^R0469]
- Zinc-based coated steels in bending under tension ranged from about 0.12 (EG3) to 0.19 (EG1 and EG2). [^R0457][^R0457]
- For coated steels the coefficient varied with contact pressure, violating the Coulombic assumption: EG1 increased with pressure while EA, HD and EG3 decreased. [^R0457][^R0457]
- Pedestrian rubber against Class A coated steel gave a normalized coefficient about 0.8, much higher than textbook values, nearly constant with velocity and normal stress. [^R0027]
- Friction in a front fender simulation (electrogalvanized baseline) ranged from about 0.15 in the blankholder area to 0.20 in the punch area, decreasing towards about 0.05 at blankholder and punch radii. [^R0471]
- Hot strip drawing at 700 °C stabilised at about 0.5 after roughly 3 passes as transferred material accumulated. [^R0472]
- Woo's deep drawing test with graphite-in-tallow suggested 0.04; a dry hemispherical punch test matched 0.4 while a lubricated test (teflon-coated sheet and polyethylene layer) was modelled with 0.25. [^R0455][^R0455][^R0456]
- Dynamic friction by flat sliding test was 0.168 for 270 MPa steel, 0.144 for DP780 and 0.128 for DP980 (galvannealed, lower than the two cold-rolled blanks). [^R0326]
- Measured friction was about 0.13; 0.14 was chosen for simulations with reduced lubrication and at least 0.16 was suggested by the force fit. [^R0302][^R0302]
- Ultrasonically estimated friction for aluminium contacts ranged from 0.3 to 1, with about 40% agreement with sliding tests for the cut-off stress strategy and 67% for the correlation strategy. [^R0025][^R0025]
- The ultrasonic estimate agreed with sliding test results (54% in total) and published data; it is validated only for similar-material dry contacts. [^R0025][^R0025][^R0025]

### Dependencies
- Higher contact pressures and higher plastic strains give lower friction coefficients. [^R0471]
- Advanced multiscale models predict friction as a function of contact pressure, sliding velocity, plastic strain and temperature. [^R0353]
- Higher contact pressure flattens asperities and reduces the coefficient; higher stamping temperature reduces coating shear strength and lowers the COF at macro level. [^R0472]
- Contact pressure, tool and sheet roughness and lubrication all affect the value. [^R0385]
- At 10 MPa ground and polished tool surfaces give better friction and wear, but at 20 MPa roughness matters less. [^R0436]
- Surface treatment of the blank strongly influences friction in hot stamping. [^R0436]
- As interface temperature rises, friction decreases due to oxide or intermetallic formation reducing adhesion. [^R0436]
- Friction in strip drawing rose with tool temperature and austenitization temperature. [^R0436]
- In most pin-on-disc tests friction decreases with temperature regardless of work roll grade; HSS rolls are the exception. [^R0469]
- Friction behaviour of coated steels depends on coating strength, surface roughness and crystallographic texture. [^R0457]
- The first strip in a series shows higher, gradually increasing friction due to transferred material on the tool. [^R0472]
- Changes in friction correspond to transitions in sheet wear mechanisms and can detect galling; an increase during load scanning marks onset of galling. [^R0465][^R0465][^R0461]
- In the SOFS tests friction starts near 0.3, rises at the first transition and becomes unstable near 0.6 in the third regime. [^R0465]
- Friction in a mixed lubrication model varies in time and depends on lubricant amount and type. [^R0470]
- Friction is one of the largest sources of error in metal forming models; it depends on strain rate, pressure, roughness, lubrication and temperature. [^R0555]

### Effects on forming and simulation
- Increasing friction reduces wrinkling but high values cause cracks, rupture or material breakage. [^R0383][^R0389][^R0148]
- Lower friction produces more pronounced wrinkling; reducing friction to the minimum has a contradictory effect, so friction must be optimized for die construction, geometry and BHF. [^R0383][^R0383]
- Friction was the dominant factor (about 63.9% of variation in FLD_CRT); lower friction (0.01) gave the lowest FLD, so higher friction raises tearing risk. [^R0359][^R0359]
- Increasing friction makes peak strain grow more rapidly with punch depth in hemispherical stretching; friction concentrates strain in the unsupported region. [^R0456][^R0456]
- Higher friction shifts the maximum punch force to larger punch depth. [^R0302]
- Increasing friction from 0 to 0.5 increases forging force, most strongly for large parts. [^R0485]
- Friction causes barrelling in upsetting. [^R0485][^R0485]
- Friction changes strain strongly in the contact region but has almost no effect on strain between the tools. [^R0578]
- Steady-state peak pressure decreases approximately linearly with friction, over a total range of 9.8%. [^R0463]
- Friction strongly influences wrinkling amplitude and punch load in simulation. [^R0389][^R0385]
- Friction in hot stamping simulations of 0.5 and 0.4 gave sheet thickness predictions differing by 25 to 30 percent. [^R0439]
- Friction in hydroforming can reduce thinning in key areas, and optimizing geometry reduced the coefficient from 0.15 to 0.03 in one tube study. [^R0499]
- Lubricant performance indicators: axial feeding, axial force and part thickness. [^R0499]
- Some regions may stick at very high friction; the scheme fixes nodes in a non-slip condition. [^R0455]
- In punch stretching, once the sheet sticks to the punch it moves as a rigid body. [^R0456]
- Mean friction in small taper tests can be approximated by drawing force divided by twice the indentation force. [^R0466][^R0466]

### Modelling practice
- Textbook friction values are often used in crash models but may not represent actual friction between particular material pairs. [^R0027][^R0027][^R0027]
- A constant coefficient cannot describe local contact conditions in finite element hot stamping simulations. [^R0472]
- Friction is modelled as nodal values recomputed every increment rather than a single constant. [^R0471]
- Coulomb friction must be regularized in simulation to achieve numerical convergence. [^R0578][^R0578]
- Constant Coulomb coefficients are often fitted by trial and error to punch forces and must be refitted for each process setting. [^R0470][^R0057]
- Friction values used in literature: 0.1 nominal between sheet and tools [^R0359]; 0.03 for Numisheet benchmark, 0.008 for verification and 0.06 for cup flange cases [^R0389][^R0389][^R0389][^R0389]; 0.12 die-blank [^R0090]; 0.40 static and dynamic in hot stamping, with similar studies at 0.42 to 0.45 [^R0451]; static parameterized between 0.05 and 0.15 [^R0069][^R0069].
- Friction limits draft per pass in rolling: a coefficient of 0.1 limits maximum draft to about 3 mm with 300 mm rolls. [^R0403]
- Lubricant with graphite foils in cold compression was recommended to minimise friction in extrusion and upsetting. [^R0439]

# Equations
- Coulomb friction force: $F = \mu N$, where $F$ is the friction force, $\mu$ the friction coefficient and $N$ the normal load. [^R0025]
- Static coefficient from tilt test: $\mu=\frac{W\sin\theta}{W\cos\theta}=\tan\theta$, where $W$ is weight and $\theta$ the tilt angle at onset of sliding. [^R0025]
- Coulomb coefficient as stress ratio: $\mu = \frac{\tau_i}{\sigma_n}$, where $\tau_i$ is friction shear stress and $\sigma_n$ mean normal stress (contact pressure). [^R0317]
- Coulomb condition: $|F| = \mu |P|$ (slip) and $|F| < \mu |P|$ (non-slip), where $F$ is tangential friction force and $P$ normal pressure. [^R0455][^R0456]
- Nodal tangential force: $R = -\mu\,\mathrm{sgn}(\dot{u})\,P \cdot (dS_0/dp)$, where $R$ is the tangential nodal force, $\mathrm{sgn}(\dot{u})$ the sliding direction sign, $P$ the normal contact force and $dS_0/dp$ a die surface slope factor. [^R0455]
- Coulombic coefficient: $\mu = \frac{F_s}{F_n} = \frac{\tau}{p}$, where $F_s$ is shear force, $F_n$ normal force, $\tau$ interfacial shear stress and $p$ average contact pressure. [^R0457]
- Mean friction in small-taper test: $\mu \approx \frac{D}{2N}$, where $D$ is drawing force and $N$ indentation force. [^R0466]
- General taper relation: $\frac{D}{N} = 2\,\frac{\mu + \tan\alpha}{1 - \tan\alpha}$, where $\alpha$ is die taper angle. [^R0466]

# Practical guidance
- Determine the friction coefficient by inverse analysis or fitting to punch force for each process setting, since lubrication and grid location change it. [^R0057][^R0470]
- Use friction values measured under conditions close to the process; avoid dry-test values for lubricated forming and avoid pin-on-disc values for sheet forming. [^R0431][^R0469]
- Optimize friction for the process: enough to suppress wrinkling but not so high that cracking occurs. [^R0383][^R0389]
- Where possible, model friction as a function of pressure, velocity, strain and temperature rather than a constant value. [^R0353][^R0472]
- Where the average coefficient cannot be used, improve friction modelling for complex high-pressure 3D forming. [^R0455]

# Related concepts

- [blank holder force](/tooling_equipment/blank-holder-force.md)
- [lubrication](/tribology/lubrication.md)
- [deep drawing](/process_design_simulation/deep-drawing.md)
- [contact pressure](/tribology/contact-pressure.md)
- [stick-slip](/tribology/stick-slip.md)
- [tearing](/quality_defects/tearing.md)
- [wrinkling](/quality_defects/wrinkling.md)
- [sliding test](/testing_characterisation/sliding-test.md)
- [coulomb friction model](/tribology/coulomb-friction-model.md)
- [pin-on-disc test](/testing_characterisation/pin-on-disc-test.md)
- [coulomb friction](/tribology/coulomb-friction.md)
- [surface roughness](/quality_defects/surface-roughness.md)

[^R0025]: Measuring Friction at an Interface Using Nonlinear Ultrasonic Response (2018), p. 3, 5, 25, 31, 33, 34, 191, 192, 193, 219, 220, 233, 238, 239
[^R0027]: Characterization and Modeling of Engineering Friction and Wear with LS-DYNA (2017), p. 1, 2, 3, 4, 5, 8
[^R0057]: Analysis of formability of advanced high strength steel sheets with phenomenologically based failure criteria with separate treatment of instability, shear and normal fracture (2011), p. 5
[^R0069]: A Comprehensive Benchmark Dataset for Sheet Metal Forming: Advancing Machine Learning and Surrogate Modelling in Process Simulations (2025), p. 2, 3
[^R0090]: Compensation of Springback Deformation in Sheet Metal Forming Analysis (2012), p. 7
[^R0148]: Lightweight Metal Stamping Optimization Enabled by Artificial Intelligence (ORNL/SPR-2024/3746) (2025), p. 4
[^R0302]: Strain path dependency in sheet metal: Experiments and models (2009), p. 131, 132
[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 153, 154
[^R0326]: The Application of Flow Stress Model to Sheet Metal Forming Simulation (2010), p. 4
[^R0353]: Simulation of metal forming - Visualization of invisible phenomena in the digital era (2022), p. 10
[^R0359]: Optimizing Formability in the Production of 304 Stainless Steel Parts: A Comprehensive Study Using SIMULIA ABAQUS and Taguchi Method (2023), p. 4, 7, 8
[^R0383]: Effect of Various Parameters on the Wrinkling In Deep Drawing Cylindrical Cups (2012), p. 1, 5, 6
[^R0385]: Analysis of Side-Wall Wrinkling in Deep Drawing Processes (2022), p. 5, 7
[^R0389]: Analysis of Wrinkling in Deep Drawing Processes (2019), p. 34, 36, 37, 40, 42, 55
[^R0403]: Metal Forming Processes: Fundamentals (Z. Huda) (2024), p. 291
[^R0431]: A review on hot stamping (2010), p. 10
[^R0436]: Hot stamping of boron steel sheets with tailored properties: A review (2016), p. 8, 12
[^R0438]: A review on forming techniques for manufacturing lightweight complex-shaped aluminium panel components (2018), p. 18
[^R0439]: Episode 14 - Forming and Hot Stamping - presentations from FAU Erlangen and Imperial College (2021), p. 2, 4
[^R0451]: Springback prediction and validation in hot forming of a double-curved component in alloy 718 (2021), p. 10
[^R0455]: Friction and Lubrication in Sheet Metal Forming (1978), p. 357, 360, 367, 383, 389, 393, 405
[^R0456]: Drawbead Forces in Sheet Metal Forming (1978), p. 360, 361, 367, 374, 382, 383
[^R0457]: Application of the bending-under-tension friction test to coated sheet steels (1992), p. 1, 7, 8
[^R0461]: Surface modification to improve friction and galling properties of forming tools (2006), p. 4
[^R0463]: Contact pressure evolution and its relation to wear in sheet metal forming (2008), p. 10
[^R0465]: Wear Mechanisms in Galling: Cold Work Tool Materials Sliding Against High-strength Carbon Steel Sheets (2009), p. 1, 2, 3
[^R0466]: Effects of die surface patterning on lubrication in strip drawing (2009), p. 4, 5
[^R0469]: Tribology in metal forming at elevated temperatures (2015), p. 4, 11, 12, 14, 16, 22, 23
[^R0470]: Multi-scale friction modeling for sheet metal forming: The mixed lubrication regime (2015), p. 13, 15
[^R0471]: Friction and lubrication modelling in sheet metal forming: Influence of lubrication amount, tool roughness and sheet coating on product quality (2017), p. 4, 5, 7
[^R0472]: Friction and wear mechanisms during hot stamping of AlSi coated press hardening steel (2017), p. 2, 3, 9
[^R0485]: 2.008 (S25) Lecture 20: Metal Deforming: Forging, Extrusion, Sheet Metal: Processes and Equipment (2025), p. 15, 16, 17
[^R0499]: A state of the art review of hydroforming technology: Its applications, research areas, history, and future in manufacturing (2020), p. 12
[^R0555]: Chapter 1: mathematical background - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 15
[^R0578]: Chapter 11: sheetforming analysis - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 43, 53, 54
