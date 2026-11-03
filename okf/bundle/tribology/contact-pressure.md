---
type: Property
title: contact pressure
description: Normal force per unit area transmitted between two bodies in contact, including tool-workpiece interface pressure in sheet, bulk and wear contexts.
tags:
- contact
- pressure
- friction
- tooling
- galling
- sheet forming
sources:
- id: R0024
  resource: /references/R0024.md
  title: A variational method to wear with embedded roughness
- id: R0025
  resource: /references/R0025.md
  title: Measuring Friction at an Interface Using Nonlinear Ultrasonic Response
- id: R0077
  resource: /references/R0077.md
  title: Structural Mechanics Module User's Guide
- id: R0127
  resource: /references/R0127.md
  title: Novel Instability Framework to Predict Local Formability in 3rd Gen AHSS B-Pillar Technology Demonstrator
- id: R0317
  resource: /references/R0317.md
  title: 'Applied Metal Forming: Including FEM Analysis'
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
- id: R0457
  resource: /references/R0457.md
  title: Application of the bending-under-tension friction test to coated sheet steels
- id: R0462
  resource: /references/R0462.md
  title: Investigation of galling in forming galvanized advanced high strength steels (AHSSs) using the twist compression test (TCT)
- id: R0463
  resource: /references/R0463.md
  title: Contact pressure evolution and its relation to wear in sheet metal forming
- id: R0464
  resource: /references/R0464.md
  title: Evaluation of stamping lubricants in forming advanced high strength steels (AHSS) using deep drawing and ironing tests
- id: R0465
  resource: /references/R0465.md
  title: 'Wear Mechanisms in Galling: Cold Work Tool Materials Sliding Against High-strength Carbon Steel Sheets'
- id: R0474
  resource: /references/R0474.md
  title: Galling phenomena in metal forming
- id: R0485
  resource: /references/R0485.md
  title: '2.008 (S25) Lecture 20: Metal Deforming: Forging, Extrusion, Sheet Metal: Processes and Equipment'
- id: R0514
  resource: /references/R0514.md
  title: Criteria for Predicting Skid Line by Simulation
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Contact pressure is the normal force per unit area transmitted between two bodies in contact, such as sheet and die, punch or roller. It is a key variable in contact analyses and is often treated as the mean normal stress across the tool-workpiece interface. It drives friction behaviour, galling, skid lines, cracking, tool wear and, in the rough-interface case, slip and nonlinearity. [^R0077][^R0514][^R0474][^R0024][^R0025]

# Key facts

### Definition and modelling
- In a frictionless contact analysis the contact state is either in contact or not, and the force variable is the normal contact pressure. [^R0077]
- In the augmented Lagrangian method, contact pressure is a dependent variable with its own degrees of freedom and can be given an initial value. [^R0077]
- In force-controlled contact with no other stiffness resisting deformation, the initial contact pressure is critical: if too low the parts may pass through each other in the first iteration, and if too high they never come into contact. [^R0077]
- The maximum contact pressure for each contact pair can be monitored as a global variable during the solution. [^R0077]
- Penalty normal pressure is $P_n = K_n g_n^*$ when $g_n^*<0$, otherwise zero. [^R0024]

### Typical magnitudes
- Typical contact pressure ranges are 1–100 MPa in sheet forming, 100–1000 MPa in drawing and ironing, and 100–3000 MPa in forging and extrusion. [^R0474]
- In closed-die forging and extrusion, contact pressure can rise to many times the flow stress, requiring a different friction model than Coulomb. [^R0317]
- Contact pressure reaches about 800 MPa locally in high strength steel stamping and up to 3000 MPa in cold forging. [^R0462][^R0474]
- In ironing the maximum interface pressure was predicted to be about 1 GPa. [^R0464]
- Channel forming FE analysis: a transient phase at the start produced contact pressures above 1000 MPa, more than double the steady-state peak, and the maximum was 1247 MPa, about three times blank yield strength and almost twice blank tensile strength. [^R0463]

### Distribution
- In channel forming, steady-state contact pressure over the die radius shows two distributed peaks: one where the blank first meets the radius and a smaller one where it leaves, with a minimum near the midpoint of contact. [^R0463]
- Non-zero contact pressure occurs over only about half of the die radius in steady state, even though the blank wrap angle is close to 90 degrees. [^R0463]
- In normal wiredrawing the die contact pressure has one peak close to the die inlet and one close to the outlet. [^R0317]
- Contact pressure is highest at the die corner radius, reaching about 400 MPa at 30 ton blank holder force; along the sheet curvature it was 50 to 150 MPa and at the straight flange 10 to 45 MPa. It increases with blank holder force. [^R0464]
- At the tool-workpiece interface of an annular tool, pressure rises sharply at the edge, which can squeeze lubricant out and cause large local friction and lubricant breakdown. [^R0462]
- In upsetting, friction raises pressure toward the centre line of the radial distribution. [^R0485]
- With Y = 75000 psi and h = 0.5 inch, contact pressure at the centre line is about -75000 psi for zero friction and becomes more compressive (about -125000 psi at mu = 0.5) at the outer edge as friction increases. A higher friction coefficient makes the gradient steeper. [^R0485]

### Dependence on process variables
- At a given draw depth, contact pressure increases as drawing proceeds and decreases as die fillet radius increases. [^R0514]
- Wear increases the separation gap at constant imposed normal displacement, which lowers contact pressure and the normal reaction force. [^R0024]
- Increasing indenter radius spreads contact tractions over a larger area and lowers the maximum material removal at the centre. [^R0024]
- In the bending-under-tension test, average contact pressure is proportional to controlled back-tension force, and increasing back-tension increases it. [^R0457]
- Contact pressure $p = T_1/R$ is inversely proportional to bend ratio R/t. [^R0412]
- Tension along a sheet wrapped on a curved die depends only on friction and wrap angle: $T_{1k}=T_{1j}e^{\mu\theta}$. [^R0412]
- For Hertzian disc-on-sheet contact, maximum contact pressure was 1360, 1715 and 1960 MPa for normal loads of 100, 200 and 300 N. [^R0465]
- Contact pressure at incipient yielding lies between about 1.6 and 1.79 times yield strength, so subsurface plastic strain may occur at the highest loads. [^R0465]

### Failure and friction effects
- Contact pressure at the tool-workpiece interface was the significant factor for initiating galling, whereas interface temperature was not under the tested conditions. [^R0462]
- Contact pressure at the tool-workpiece interface is among the factors measured to characterise galling status and strongly influences friction models. [^R0474]
- Excessive contact pressure can crack parts and is an important cause of skid lines. [^R0514]
- In a skid line study, a simulated contact pressure of about 5% of yield strength (15 MPa for AL6061-T6) was used as the skid line limit, consistent with experiments. [^R0514]
- Simulation-based criteria gave contact pressure of 16.3 MPa at 0.6 µm roughness and 28.9 MPa at 0.9 µm roughness for AL6061-T6. [^R0514]
- Contact nonlinearity from stick-slip occurs at low contact stress and is restricted at high contact pressure, so the third harmonic peaks at intermediate stress. [^R0025]
- Contact pressure superimposed on plane strain stretch-bending shifts the strain path to positive minor strains (biaxial shift), giving a secondary delay in plastic instability. [^R0127]
- With contact pressure, in-plane limits on the concave layer increase due to the strain path shift, while plane strain tension necking limits are not affected. [^R0127]
- Boundary conditions for contact pressure govern material instability; a proportionally evolving contact pressure best captured the overall formability trend for DP980. [^R0127]

# Equations
- Maximum Hertz contact pressure: $p_0=\frac{3P}{2\pi ab}=\frac{1}{\pi}\left(\frac{6PE^2}{\pi^3R_1R_2}\right)^{1/3}F_3(R_1/R_2)$, where $P$ is normal load, $a$ and $b$ are contact semi-axes, $E$ is effective modulus, $R_1$ and $R_2$ are disc radii of curvature, and $F_3$ is a shape factor (about 1.07). [^R0465]
- Effective elastic modulus: $E=\left(\frac{1-\nu_t^2}{E_t}+\frac{1-\nu_s^2}{E_s}\right)^{-1}$, with $E_t$ and $E_s$ about 210 GPa and Poisson ratios about 0.3. [^R0465]
- Bend contact pressure: $p=T_1/R$, where $T_1$ is major tension and $R$ is punch or die radius. [^R0412]
- Wrap tension: $T_{1k}=T_{1j}e^{\mu\theta}$, where $\mu$ is friction coefficient and $\theta$ is wrap angle. [^R0412]
- Average contact pressure in bending under tension: $p=\frac{F_1+F_2}{2wr}$, where $F_1$ is pulling force, $F_2$ is back force, $w$ is sheet width and $r$ is roll radius. [^R0457]

# Practical guidance
- Set the initial contact pressure with care in force-controlled contact: too low lets parts pass through each other in the first iteration, too high prevents contact. [^R0077]
- Use a skid line limit near 5% of yield strength as a simulation criterion when skid lines are a concern. [^R0514]
- Monitor the maximum contact pressure per contact pair as a global variable during the solution. [^R0077]

# Related concepts

- [galling](/tribology/galling.md)
- [penalty method](/process_design_simulation/penalty-method.md)
- [coefficient of friction](/tribology/coefficient-of-friction.md)
- [friction coefficient](/tribology/friction-coefficient.md)
- [yield strength](/plasticity/yield-strength.md)
- [archard wear law](/tribology/archard-wear-law.md)
- [contact acoustic nonlinearity](/rate_temperature/contact-acoustic-nonlinearity.md)
- [stick-slip](/tribology/stick-slip.md)
- [contact analysis](/process_design_simulation/contact-analysis.md)
- [augmented lagrangian method](/process_design_simulation/augmented-lagrangian-method.md)
- [friction](/tribology/friction.md)
- [boundary conditions](/formability_failure/boundary-conditions.md)

[^R0024]: A variational method to wear with embedded roughness (2025), p. 5, 7, 9, 15
[^R0025]: Measuring Friction at an Interface Using Nonlinear Ultrasonic Response (2018), p. 3
[^R0077]: Structural Mechanics Module User's Guide (2017), p. 141, 144, 150, 155
[^R0127]: Novel Instability Framework to Predict Local Formability in 3rd Gen AHSS B-Pillar Technology Demonstrator (2022), p. 6, 11, 12, 17, 18, 22
[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 152, 439
[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 108, 109
[^R0457]: Application of the bending-under-tension friction test to coated sheet steels (1992), p. 3, 6
[^R0462]: Investigation of galling in forming galvanized advanced high strength steels (AHSSs) using the twist compression test (TCT) (2008), p. 1, 7, 10
[^R0463]: Contact pressure evolution and its relation to wear in sheet metal forming (2008), p. 4, 5, 8
[^R0464]: Evaluation of stamping lubricants in forming advanced high strength steels (AHSS) using deep drawing and ironing tests (2009), p. 8, 11
[^R0465]: Wear Mechanisms in Galling: Cold Work Tool Materials Sliding Against High-strength Carbon Steel Sheets (2009), p. 2, 3
[^R0474]: Galling phenomena in metal forming (2021), p. 2, 12
[^R0485]: 2.008 (S25) Lecture 20: Metal Deforming: Forging, Extrusion, Sheet Metal: Processes and Equipment (2025), p. 14
[^R0514]: Criteria for Predicting Skid Line by Simulation (2017), p. 12, 13, 14, 19, 20
