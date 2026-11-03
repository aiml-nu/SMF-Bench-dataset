---
type: Property
title: coefficient of friction
description: Dimensionless ratio of the tangential friction force to the normal force at a sliding interface, the central friction characterisation in sheet metal forming and tribology.
tags:
- friction
- tribology
- coulomb
- sheet metal forming
- lubrication
- contact pressure
sources:
- id: R0019
  resource: /references/R0019.md
  title: 'Friction, Fretting and Wear: Emerging Materials and Technologies - Foreword'
- id: R0020
  resource: /references/R0020.md
  title: Empirical relationship between interfacial shear stress and contact pressure in micro- and macro-scale friction
- id: R0023
  resource: /references/R0023.md
  title: 'Wear modeling and friction-induced noise: A review'
- id: R0028
  resource: /references/R0028.md
  title: 'Characterization and Modeling of Friction and Wear: An Overview'
- id: R0029
  resource: /references/R0029.md
  title: 'Interface modeling: friction and wear'
- id: R0078
  resource: /references/R0078.md
  title: Continuum framework for multiscale contact mechanics of elastic-plastic fractal interfaces with intervening boundary film
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
- id: R0437
  resource: /references/R0437.md
  title: Hot stamping of ultra-high strength steel parts
- id: R0446
  resource: /references/R0446.md
  title: Microstructures, Forming Limit and Failure Analyses of Inconel 718 Sheets for Fabrication of Aerospace Components
- id: R0455
  resource: /references/R0455.md
  title: Friction and Lubrication in Sheet Metal Forming
- id: R0456
  resource: /references/R0456.md
  title: Drawbead Forces in Sheet Metal Forming
- id: R0458
  resource: /references/R0458.md
  title: Direct Observation of Contact Behaviour to Interpret the Pressure Dependence of the Coefficient of Friction in Sheet Metal Forming
- id: R0459
  resource: /references/R0459.md
  title: Tribology of flat contacts and its application in deep drawing
- id: R0462
  resource: /references/R0462.md
  title: Investigation of galling in forming galvanized advanced high strength steels (AHSSs) using the twist compression test (TCT)
- id: R0464
  resource: /references/R0464.md
  title: Evaluation of stamping lubricants in forming advanced high strength steels (AHSS) using deep drawing and ironing tests
- id: R0467
  resource: /references/R0467.md
  title: Evaluation of coefficients of friction in hot stamping by hot flat drawing test
- id: R0473
  resource: /references/R0473.md
  title: Recent Developments and Trends in the Friction Testing for Conventional Sheet Metal Forming and Incremental Sheet Forming
- id: R0475
  resource: /references/R0475.md
  title: Tribological investigations on aluminum alloys at different contact conditions for simulation of deep drawing processes
- id: R0476
  resource: /references/R0476.md
  title: Lubrication (AHSS Application Guidelines)
- id: R0477
  resource: /references/R0477.md
  title: Effects of temperature on friction and degradation of dry film lubricants during sliding against aluminum alloy sheets
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The coefficient of friction is the dimensionless ratio of the tangential (friction) force to the normal force at an interface, commonly used as a static or kinetic value. In the Coulomb model it is treated as a material constant that relates friction shear stress to contact pressure. Its value depends on the system and conditions, so it is not a universal property of a material pair.[^R0029][^R0459][^R0473][^R0455]

# Key facts

### Definition and measurement
- Defined as friction force divided by normal force; static values are usually higher than kinetic values, and kinetic values are commonly reported as a mean because friction forces are stochastic.[^R0029]
- Measured in pin-on-plate tests as the ratio of measured tangential force to measured normal force at each time step.[^R0477][^R0475]
- Results of different tribological tests are not directly comparable because the value depends on lubrication, roughness, contact pressure, temperature, tool material and coating, and sliding velocity.[^R0473]
- Pin-on-disc and ball-on-disc tests can overestimate the value for sheet forming because they run on unlimited friction tracks that intensify wear.[^R0473]
- A single pin-on-disc value may not represent drawing friction: in drawing of wax-lubricated aluminium strip the value varied by about a factor of thirty with die angle.[^R0455][^R0456][^R0475]

### Coulomb model and its limits
- In the Coulomb model friction force is proportional to normal pressure and the ratio is treated as a constant independent of process geometry and sliding speed.[^R0473][^R0456][^R0455]
- In a first approximation the Coulomb value depends only on the surface pair, not on normal force, apparent area or sliding speed.[^R0459]
- The constant model is limited at high local pressures where adhesion and plowing dominate, and in hot sheet forming because of high adhesive shear.[^R0473]
- The constant model fails at lubrication regime transitions, where the value rises strongly from thick film through thin and mixed regimes to the boundary regime.[^R0455]
- A constant value cannot represent friction and galling in hot forming because temperature changes dynamically during the process.[^R0473]
- The value is not uniform across a part during forming, so a single value in FE models is a simplification.[^R0476]
- An average value may need to be replaced by more detailed lubrication modelling because friction is complicated.[^R0456]

### Dependence on load and pressure
- For a given sliding pair the value depends appreciably on normal load and decreases as load increases; the decrease is most pronounced at low plasticity index and low normal load.[^R0028]
- The value decreases at very high normal forces because surface shear strength limits the tangential force.[^R0459]
- Must fall with increasing pressure once mean pressure exceeds the indentation pressure of the softer surface.[^R0456]
- For cylindrical counter-samples the relation is nonlinear because real contact area does not grow proportionally with load.[^R0473]
- For AlSi aluminium sheet drawing the nominal value stayed constant at low average pressure but decreased significantly above roughly 0.3 times the flow stress.[^R0458]
- For rolled commercially pure aluminium at constant drawing speed the nominal value stayed near 0.23 (specimen A) and 0.2 (specimen B) up to about 45 MPa, then fell to about 0.12 and 0.1 at around 72 MPa.[^R0458]
- For a single elastic asperity the value decreases with increasing surface interference and approaches the film pressure sensitivity at large interference.[^R0078]
- For a fractal interface, plastic deformation governs at high interference (low load) while elastic deformation and film shear govern at low interference (high load).[^R0078]
- Some sources report that the value increases with contact pressure in other cases, and that very large values can cause parts of the sheet to stick to the punch or die.[^R0456]

### Lubrication, roughness and material
- Depends on lubrication, normal pressure, surface roughness of sheet and tool, material pair, sliding speed and temperature.[^R0473]
- Rough surfaces generally show a higher value because asperities interlock more; lubricants reduce it by forming a protective layer.[^R0023]
- Wear debris can have a greater influence than hardness, and one study found no direct correlation between the value and hardness.[^R0023]
- Friction is lower when tested perpendicular to the rolling direction than at 0 degrees for MF aluminium.[^R0459]
- Conventional water-based and oil-based lubricants may lose viscosity at high die temperature, increasing the value.[^R0476]
- Galling occurs if strips are washed in organic solvent, which removes residual oil that otherwise acts as a relatively good lubricant.[^R0456]
- Drawbead tests on steel gave about 0.16 to 0.18 for mill oil and about 0.05 to 0.07 for a soap base lubricant, showing a strong lubricant effect.[^R0456][^R0455]
- For mill oil the value varied only about 3% to 6% over a roughly 40% change in clamping load, supporting the Coulomb law.[^R0456][^R0455]
- For drawbeads the value is not a material constant and must be measured under the same conditions in which it will be used.[^R0456][^R0455]
- For n-pentanol vapour phase lubrication on stainless steel the value was about 0.16 ± 0.05 regardless of solid material, indicating friction is governed by shear of adsorbed molecules.[^R0020]
- MoS2 basal plane sliding against alumina or stainless steel gave values from 0.028 to 0.054.[^R0020]
- For a recommended hydrodynamic regime a value of about 0.01 is suitable in many FEM friction models.[^R0459]
- For IN718 against EN31 pin the value was stable at about 0.175 after about 150 s under loads of 5 to 20 N, regardless of normal load.[^R0446]

### Temperature and speed
- Usually higher in hot forming than cold forming because higher temperature increases adhesion at the interface.[^R0473]
- For aluminium alloys the value increased with surface temperature; the largest increase occurred between 40 C and 60 C, with average increases of 21% (6016 EDT), 37% (5182 EDT) and 93% (5182 MF) over that range.[^R0477]
- For EN AW-5182 and EN AW-6016-T4 pin-on-plate tests the value ranged from 0.06 to 0.12 at room temperature and rose to 0.09 to 0.17 at 100 °C.[^R0475]
- Material transfer of aluminium to the tool raises the value in cold forming.[^R0477]
- For Al-Si coated 22MnB5 the value increases with decreasing blank temperature, and contact pressure has the largest influence while sliding speed had no notable effect.[^R0437]
- For Zn-coated sheets the value rises as temperature and sliding speed decrease.[^R0437]
- In hot stamping, for SPHC steel at 700 C it falls from 0.43 dry to 0.15 with lubricant, while 22MnB5 at 720 C falls from 0.58 to 0.3.[^R0467]
- Under dry conditions 22MnB5 has a higher value than SPHC steel and increases with temperature, whereas SPHC is nearly temperature independent (attributed to scale thickness) and independent of die pressure over the tested range.[^R0467]

### Tool wear and TCT indicators
- In the TCT, a value of 0.3 was used as the indicator for the start of metal-to-metal contact between tool and sheet.[^R0462]
- Material pick-up on the tool and tool surface roughness both increase with the value.[^R0462]

### Other applications
- The value influences the step size of an inertial micropositioning slider, from tens to hundreds of nanometres.[^R0019]
- It strongly affects stress distribution in coated cylinders under fretting loads.[^R0019]
- Changing friction during forming limit testing changes the strain path, moving the reached point along the same forming limit.[^R0412]
- Friction force equals the value times contact pressure and opposes sliding, so a higher value increases tension change over a given wrap angle.[^R0412]
- In deep drawing FE simulation a constant value between 0.01 and 0.14 was selected to match measured punch force.[^R0464]

# Equations
- Coulomb law, where $\mu$ is the coefficient of friction, $\tau$ the friction shear stress, $P$ the normal pressure, $F$ the friction force and $N$ the normal force: $\mu=\frac{\tau}{P}=\frac{F}{N}$[^R0455][^R0456]
- Friction stress from a constant value, where $\tau_f$ is the friction stress and $p$ the local interface pressure: $\tau_f = \mu p$[^R0455][^R0456]
- Blank holder form, where $P_b$ is the blank holder pressure: $\tau = \mu P_b$[^R0464]
- Flat drawing test, where $T_F$ is the drawing tension and $P$ the compression load: $\mu = \frac{T_F}{2P}$[^R0467]
- Mean value over sliding length $L_s$: $\bar{\mu} = \frac{1}{L_s}\int_{L_0}^{L_s}\mu\,dL$[^R0467]
- Strip drawing, where $F_P$ is the pulling force and $F_N$ the normal force (factor 2 for two surfaces): $\mu = \frac{F_P}{2F_N}$[^R0473]
- Drawbead constant-pressure model, where $D_{d+f}$ is the fixed-bead drawing force, $D_d$ the frictionless drawing force and $C_{d+f}$ the fixed-bead clamping force: $\mu=\frac{D_{d+f}-D_d}{\pi C_{d+f}}$[^R0455][^R0456]
- Total value for a fractal interface, where $F_e$, $F_p$ are elastic and plastic friction forces and $L_e$, $L_p$ elastic and plastic normal forces: $\mu=\frac{F_e+F_p}{L_e+L_p}$[^R0078]
- Nominal value in sheet drawing, where $F_t$ is tangential force and $F_n$ normal force: $\mu_N = \frac{F_t}{F_n}$[^R0458][^R0477]
- Pre-sliding fit, where $F$ is friction force, $x$ displacement, $h_0$ a friction force scale, $a$ the inverse pre-sliding length and $x_0$ the origin: $F(x)=h_0\left(1-e^{-a(x-x_0)}\right)$[^R0028]

# Practical guidance
- Measure the value under the same conditions (sheet drawn through the tool, same pressure, lubricant and temperature) as the intended application rather than using a generic tribotest value.[^R0456][^R0455][^R0473]
- Include the value in FE models, but recognise that a constant average value may be inadequate at high pressure, in hot forming or across regime transitions.[^R0473][^R0455][^R0476]
- Do not wash strips in organic solvent before testing if residual oil is meant to act as lubricant, since this can promote galling.[^R0456]

# Related concepts

- [galling](/tribology/galling.md)
- [lubrication](/tribology/lubrication.md)
- [stribeck curve](/tribology/stribeck-curve.md)
- [contact pressure](/tribology/contact-pressure.md)
- [blank holder force](/tooling_equipment/blank-holder-force.md)
- [drawbead force](/tooling_equipment/drawbead-force.md)
- [lubricant](/tribology/lubricant.md)
- [boundary lubrication](/tribology/boundary-lubrication.md)
- [friction factor](/tribology/friction-factor.md)
- [lubrication regime](/tribology/lubrication-regime.md)
- [coulomb friction law](/tribology/coulomb-friction-law.md)
- [friction](/tribology/friction.md)

[^R0019]: Friction, Fretting and Wear: Emerging Materials and Technologies - Foreword (2008), p. 3, 4
[^R0020]: Empirical relationship between interfacial shear stress and contact pressure in micro- and macro-scale friction (2021), p. 11, 12, 14, 17
[^R0023]: Wear modeling and friction-induced noise: A review (2026), p. 2, 3
[^R0028]: Characterization and Modeling of Friction and Wear: An Overview (2011), p. 5, 6
[^R0029]: Interface modeling: friction and wear (2009), p. 19, 24
[^R0078]: Continuum framework for multiscale contact mechanics of elastic-plastic fractal interfaces with intervening boundary film (2026), p. 7, 9
[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 108, 109, 173, 174
[^R0437]: Hot stamping of ultra-high strength steel parts (2017), p. 10
[^R0446]: Microstructures, Forming Limit and Failure Analyses of Inconel 718 Sheets for Fabrication of Aerospace Components (2017), p. 5
[^R0455]: Friction and Lubrication in Sheet Metal Forming (1978), p. 174, 175, 176, 197, 199, 200, 203
[^R0456]: Drawbead Forces in Sheet Metal Forming (1978), p. 170, 172, 175, 197, 199, 200, 203, 204, 205, 389, 393, 397, 405
[^R0458]: Direct Observation of Contact Behaviour to Interpret the Pressure Dependence of the Coefficient of Friction in Sheet Metal Forming (1995), p. 1, 2, 3
[^R0459]: Tribology of flat contacts and its application in deep drawing (1997), p. 16, 139, 142
[^R0462]: Investigation of galling in forming galvanized advanced high strength steels (AHSSs) using the twist compression test (TCT) (2008), p. 4, 7, 10
[^R0464]: Evaluation of stamping lubricants in forming advanced high strength steels (AHSS) using deep drawing and ironing tests (2009), p. 2, 5, 7
[^R0467]: Evaluation of coefficients of friction in hot stamping by hot flat drawing test (2009), p. 1, 2, 3, 4
[^R0473]: Recent Developments and Trends in the Friction Testing for Conventional Sheet Metal Forming and Incremental Sheet Forming (2020), p. 1, 3, 4, 7, 9, 28
[^R0475]: Tribological investigations on aluminum alloys at different contact conditions for simulation of deep drawing processes (2021), p. 1, 3, 7
[^R0476]: Lubrication (AHSS Application Guidelines) (2021), p. 2, 3, 5
[^R0477]: Effects of temperature on friction and degradation of dry film lubricants during sliding against aluminum alloy sheets (2023), p. 1, 3, 7, 8, 11
