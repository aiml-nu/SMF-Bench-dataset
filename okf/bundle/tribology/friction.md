---
type: Phenomenon
title: friction
description: Resistance to relative sliding at the contact interface between sheet/workpiece and tools, governed by friction coefficient, lubrication regime and contact conditions.
tags:
- friction
- lubrication
- coulomb friction
- contact
- sheet forming
- tribology
sources:
- id: R0029
  resource: /references/R0029.md
  title: 'Interface modeling: friction and wear'
- id: R0048
  resource: /references/R0048.md
  title: A non-associated constitutive model based on yld2004-18p yield criterion and its applications on sheet metal forming analysis
- id: R0077
  resource: /references/R0077.md
  title: Structural Mechanics Module User's Guide
- id: R0151
  resource: /references/R0151.md
  title: Sheet Metal Forming (2.810 lecture 6)
- id: R0274
  resource: /references/R0274.md
  title: Tool path planning of consecutive free-form sheet metal stamping with deep learning
- id: R0293
  resource: /references/R0293.md
  title: Determination of Forming Limit Curves - Strain Path and Failure Analysis
- id: R0317
  resource: /references/R0317.md
  title: 'Applied Metal Forming: Including FEM Analysis'
- id: R0332
  resource: /references/R0332.md
  title: Plastic Instability and Fracture in Sheets Stretched over Rigid Punches
- id: R0358
  resource: /references/R0358.md
  title: Recent Developments and Trends in Sheet Metal Forming
- id: R0365
  resource: /references/R0365.md
  title: The influence of strain hardening and surface flank angles on asperity flattening under subsurface deformation at low normal pressures
- id: R0396
  resource: /references/R0396.md
  title: Refinement of a material model for springback after press forming
- id: R0401
  resource: /references/R0401.md
  title: Work-hardening Behavior and Springback Simulation of Lean Duplex Stainless Steel (NSSC 2120)
- id: R0404
  resource: /references/R0404.md
  title: Experimental and numerical study of process limits for deep drawing of dome-structured sheet metals (C.G. Dengiz, K. Yildizli)
- id: R0405
  resource: /references/R0405.md
  title: Handbook of Flexible and Smart Sheet Forming Techniques (ed. Ajay et al.)
- id: R0407
  resource: /references/R0407.md
  title: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic)
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
- id: R0455
  resource: /references/R0455.md
  title: Friction and Lubrication in Sheet Metal Forming
- id: R0456
  resource: /references/R0456.md
  title: Drawbead Forces in Sheet Metal Forming
- id: R0482
  resource: /references/R0482.md
  title: Mechanical servo press technology for metal forming
- id: R0486
  resource: /references/R0486.md
  title: 'Aluminium Automotive Manual - Manufacturing: 3 Forming'
- id: R0490
  resource: /references/R0490.md
  title: Roll Forming Handbook
- id: R0500
  resource: /references/R0500.md
  title: Prediction of six or eight ears in a drawn cup based on a new anisotropic yield function
- id: R0518
  resource: /references/R0518.md
  title: Prediction and assessment of skid line formation during deep drawing of sheet metal components by using FEM simulation
- id: R0534
  resource: /references/R0534.md
  title: 'Sustainability issues in sheet metal forming processes: an overview'
- id: R0550
  resource: /references/R0550.md
  title: Tube and Sheet Metal Forming Processes and Applications (ed. G. Centeno)
- id: R0565
  resource: /references/R0565.md
  title: 8 Cylindrical deep drawing - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
- id: R0566
  resource: /references/R0566.md
  title: 9 Stretching circular shells - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
- id: R0572
  resource: /references/R0572.md
  title: Index - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
- id: R0576
  resource: /references/R0576.md
  title: Solutions to exercises - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
- id: R0578
  resource: /references/R0578.md
  title: 'Chapter 11: sheetforming analysis - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Friction is the resistance to relative sliding of two solid bodies in contact, arising from interface stresses that oppose motion. In sheet and metal forming it acts between the blank and tools and is often specified by a friction coefficient. Its effect depends strongly on the lubrication regime, temperature and material pair.[^R0029][^R0077][^R0456]

# Key facts

### Effects on deformation and loads
- Perfect lubrication gives frictionless slab compression with homogeneous deformation; any friction makes plane strain specimens deviate from ideal shape.[^R0317]
- Friction raises compression load and produces barreling.[^R0317]
- Friction increases forming load and causes inhomogeneous deformation, and also influences surface quality and die wear.[^R0317]
- In wiredrawing, friction causes a pressure peak in the friction hill and adds frictional energy dissipation to the drawing force.[^R0317]
- Friction at tool-sheet interfaces increases shear stresses and the forming force in stamping and wall ironing.[^R0572]
- Friction at the punch face raises tension and strain localisation away from the pole in hemispherical punch stretching.[^R0566]
- Removing lubricant during a test immediately reduced straining at locations in contact with the punch and increased straining farther from the pole.[^R0332]
- Friction at the punch-sheet interface changes the strain distribution in punch stretching.[^R0293][^R0332]
- Higher friction between part side wall and tools hinders material flow and increases side wall tension, which reduces springback.[^R0401]
- Friction raises the forces needed in drawing and resists material flow between sheet, blank holder and die.[^R0151][^R0565]
- In plate upsetting, friction restricts deformation and raises pressure; lubricant trapped in gaps reduces it under oscillating motion.[^R0482]
- Friction is an energy dissipating process that raises interface temperature and can cause surface damage in roll forming.[^R0490]
- Friction becomes a larger share of drawing force in miniaturized tube drawing, since the friction force does not change while the deformation force decreases.[^R0550]
- Friction in the Erichsen test drives local thinning and tearing near the punch apex; insufficient lubrication and higher friction there caused the excessive thinning.[^R0404]
- Friction forces acting on both sides of a neck directed toward the groove delay localization and increase the limit strain outside the neck.[^R0455]
- Friction forces are higher for thicker sheets at the same thickness-to-radius ratio, one reason thicker sheets show higher limit strains.[^R0455]
- Friction in incremental forming affects formability; the source reports effects in both directions.[^R0405]

### Friction models
- Coulomb friction relates friction shear stress to contact pressure through a coefficient of friction; the Tresca model uses a shear factor limited by the material shear flow stress.[^R0317]
- Critical sliding resistance is the friction coefficient times normal pressure plus cohesion, limited by a maximum friction traction.[^R0077]
- In the penalty method the tangential friction force acts like a tangential spring proportional to sliding distance, so sticking allows a small relative movement.[^R0077]
- Friction requires tracking slip between boundaries since the last converged step, approximated with a backward Euler step.[^R0077]
- Amontons-Coulomb laws for nonlubricated metallic contacts state friction is independent of apparent contact area, proportional to normal load, and independent of sliding velocity; the velocity independence is known to be invalid but may be assumed constant over limited velocity ranges.[^R0029]
- Commonly used simple friction characterisations in analytical forming models can give erroneous results because they ignore the lubrication regime.[^R0456]

### Mechanisms
- Bowden and Tabor attribute metallic friction mainly to adhesion (shearing of asperity junctions) and abrasion (plowing of the softer surface by harder asperities).[^R0029][^R0456]
- Contact occurs at only asperity tips, which weld locally; sliding requires shearing these welds and plowing.[^R0456][^R0490]
- Clean nascent surfaces without contaminants or lubricant films form strong junctions and high friction, while oxide films or lubricant lower friction.[^R0490]
- The static coefficient of friction is generally higher than the kinetic coefficient; kinetic friction is often taken as a mean value because it is stochastic at the asperity level.[^R0029]
- Friction under sheet forming conditions depends only mildly on contact pressure and sliding speed; sheet, tool, lubricant and temperature matter.[^R0486]
- Friction is relatively low under full film (elastohydrodynamic) lubrication and much higher under boundary lubrication; deep drawing of aluminium typically occurs in mixed lubrication.[^R0486]
- In sheet forming complete hydrodynamic lubrication is usually impossible; mixed lubrication prevails.[^R0456]
- Aluminium asperities flatten under friction, so a small amount of lubricant suffices for mixed lubrication and blank holder friction can become very low.[^R0486]
- The friction at the sheet-tool interface is a system property governed mainly by the lubrication regime; aluminium generally shows lower friction than steel.[^R0456]
- Metal adhesion is a major failure mode in extrusion and is not easily resolved as in rolling, so friction must be kept low.[^R0550]

### Temperature, grain size and lubrication
- In warm deep drawing of laminated sheets, grain growth increased the friction coefficient, reducing formability.[^R0358]
- Friction in warm and hot forming is generally higher than in cold forming; galling from adhesion is a main problem at elevated temperature.[^R0358]
- Effective lubrication lowers friction, reducing tooling and workpiece loads, tooling deflection and wear, and improving dimensional accuracy.[^R0456]
- Better lubrication, reducing the friction coefficient, increases the limiting drawing ratio.[^R0565]
- Reducing die half angle or friction between tube and die suppresses excessive thinning by lowering drawing stress.[^R0550]
- Typical stamping lubricants include oil-based, aqueous, soap and grease, and solid film types.[^R0151]
- A Teflon film gave an estimated friction coefficient near 0.01 and was used as the low-friction extreme.[^R0332]
- Friction conditions should be minimised to reduce forming loads.[^R0534]
- Sheet forming is more dependent on friction and contact than most other forming operations; errors from inaccurate contact and friction accumulate.[^R0578]

### Reported coefficients
- Simulations used a friction coefficient of 0.025 for extrusion, lower than the normal lubricated value of 0.11 used for rolling.[^R0550]
- Friction coefficients of 0.1 (cup drawing) and 0.1 to 0.15 (hole expansion) were used in benchmark simulations.[^R0048]
- Coulomb friction coefficients were 0.22 (die-sheet), 0.24 (blank holder-sheet) and 0.11 (punch-sheet with potassium soap lubricant).[^R0404]
- A coefficient of 0.15 was used for steel plates on DC01 and for fixture plates contacting the DC01 specimen.[^R0396]
- Johnson Wax #122 lubricant was applied only to the die side, with a friction coefficient of 0.06 in simulation.[^R0401]
- A constant friction factor of 0.3 was used for soap lubricated aluminium.[^R0365]
- A friction coefficient of 0.05 was set on all contact surfaces in a lubricated deep-drawing simulation.[^R0407]
- A Coulomb coefficient of 0.1 with good lubrication was used in the earing verification.[^R0500]
- The FE model used a friction coefficient of 0.145; sheet strips were lubricated with 1 g/m² lubricant before each test.[^R0518]
- The sheet-to-rubber friction coefficient in the simulated rubber-tool setup was 0.76.[^R0274]

# Equations
- Critical sliding friction traction: $T_{t,crit}=\min(\mu T_{np}+T_{cohe},\,T_{t,max})$[^R0077], where $\mu$ is the friction coefficient, $T_{np}$ the normal pressure, $T_{cohe}$ the cohesion and $T_{t,max}$ the maximum friction traction.
- Shear stress to slide in mixed lubrication: $\tau=K\left[k\,\tau_m+(1-k)\,\tau_l\right]$[^R0456], where $K$ is the fraction of apparent area in contact, $k$ the fraction of $K$ in metal-to-metal contact, $\tau_m$ the metal shear flow stress and $\tau_l$ the lubricant shear flow stress.
- Stress after sliding over a 90 degree die radius: $\sigma_\varphi=\sigma_{ri}\exp\left(\frac{\mu\pi}{2}\right)$[^R0565][^R0412], where $\sigma_{ri}$ is the initial stress and $\mu$ the friction coefficient.
- Tension after wrap angle: $T_2=T_1\exp(\mu\theta)$[^R0576], where $T_1$, $T_2$ are tensions before and after the wrap, $\mu$ the Coulomb friction coefficient and $\theta$ the wrap angle.

# Practical guidance
- Reduce friction through effective lubrication to lower forming loads, tool wear and scoring.[^R0456][^R0534][^R0572]
- Use better lubrication to increase the limiting drawing ratio.[^R0565]
- Lubricant grooves, stepwise lubrication and FEA correction reduce the effect of friction in compression tests.[^R0317]
- Keep friction low in extrusion to avoid metal adhesion.[^R0550]

# Related concepts

- [blank holder force](/tooling_equipment/blank-holder-force.md)
- [lubrication](/tribology/lubrication.md)
- [coefficient of friction](/tribology/coefficient-of-friction.md)
- [galling](/tribology/galling.md)
- [deep drawing](/process_design_simulation/deep-drawing.md)
- [stribeck curve](/tribology/stribeck-curve.md)
- [cup drawing](/process_design_simulation/cup-drawing.md)
- [lubrication regime](/tribology/lubrication-regime.md)
- [microslip](/tribology/microslip.md)
- [boundary lubrication](/tribology/boundary-lubrication.md)
- [real contact area](/tribology/real-contact-area.md)
- [hole expansion test](/testing_characterisation/hole-expansion-test.md)

[^R0029]: Interface modeling: friction and wear (2009), p. 18, 19
[^R0048]: A non-associated constitutive model based on yld2004-18p yield criterion and its applications on sheet metal forming analysis (2025), p. 8, 10
[^R0077]: Structural Mechanics Module User's Guide (2017), p. 21, 394, 395, 396
[^R0151]: Sheet Metal Forming (2.810 lecture 6) (2015), p. 68, 69
[^R0274]: Tool path planning of consecutive free-form sheet metal stamping with deep learning (), p. 8
[^R0293]: Determination of Forming Limit Curves - Strain Path and Failure Analysis (2022), p. 2
[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 99, 108, 120, 121, 466, 472, 473, 476
[^R0332]: Plastic Instability and Fracture in Sheets Stretched over Rigid Punches (1961), p. 31, 50
[^R0358]: Recent Developments and Trends in Sheet Metal Forming (2020), p. 1, 9, 10
[^R0365]: The influence of strain hardening and surface flank angles on asperity flattening under subsurface deformation at low normal pressures (2022), p. 5
[^R0396]: Refinement of a material model for springback after press forming (2018), p. 4, 5
[^R0401]: Work-hardening Behavior and Springback Simulation of Lean Duplex Stainless Steel (NSSC 2120) (2021), p. 2, 3, 4
[^R0404]: Experimental and numerical study of process limits for deep drawing of dome-structured sheet metals (C.G. Dengiz, K. Yildizli) (2017), p. 6, 9, 12
[^R0405]: Handbook of Flexible and Smart Sheet Forming Techniques (ed. Ajay et al.) (2023), p. 265
[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 146
[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 231
[^R0455]: Friction and Lubrication in Sheet Metal Forming (1978), p. 227, 228, 234, 235
[^R0456]: Drawbead Forces in Sheet Metal Forming (1978), p. 157, 194, 195
[^R0482]: Mechanical servo press technology for metal forming (2011), p. 14
[^R0486]: Aluminium Automotive Manual - Manufacturing: 3 Forming (2002), p. 23, 25
[^R0490]: Roll Forming Handbook (2005), p. 191, 192
[^R0500]: Prediction of six or eight ears in a drawn cup based on a new anisotropic yield function (2006), p. 13, 14
[^R0518]: Prediction and assessment of skid line formation during deep drawing of sheet metal components by using FEM simulation (2021), p. 3, 4
[^R0534]: Sustainability issues in sheet metal forming processes: an overview (2011), p. 10
[^R0550]: Tube and Sheet Metal Forming Processes and Applications (ed. G. Centeno) (2022), p. 144, 153, 169, 170, 180
[^R0565]: 8 Cylindrical deep drawing - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 4, 5, 6
[^R0566]: 9 Stretching circular shells - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 5
[^R0572]: Index - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 2, 5
[^R0576]: Solutions to exercises - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 8, 10
[^R0578]: Chapter 11: sheetforming analysis - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 1
