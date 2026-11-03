---
type: Property
title: punch force
description: Force exerted by the punch during sheet metal drawing, blanking or stamping operations, depending on deformation, friction, sheet properties and geometry.
tags:
- punch force
- deep drawing
- blanking
- stamping
- friction
- press capacity
sources:
- id: R0385
  resource: /references/R0385.md
  title: Analysis of Side-Wall Wrinkling in Deep Drawing Processes
- id: R0402
  resource: /references/R0402.md
  title: AI Applications in Sheet Metal Forming (eds. S. Kumar, H.M.A. Hussein)
- id: R0459
  resource: /references/R0459.md
  title: Tribology of flat contacts and its application in deep drawing
- id: R0475
  resource: /references/R0475.md
  title: Tribological investigations on aluminum alloys at different contact conditions for simulation of deep drawing processes
- id: R0511
  resource: /references/R0511.md
  title: An experimental study for the effect of different clearances on burr, smooth-sheared and blanking force on aluminium sheet metal
- id: R0518
  resource: /references/R0518.md
  title: Prediction and assessment of skid line formation during deep drawing of sheet metal components by using FEM simulation
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Punch force is the force exerted by the punch on the sheet during forming operations such as deep drawing, stamping and blanking. In deep drawing it is recorded against punch displacement and used as a benchmark for validating constitutive and friction models. In blanking and stamping it is calculated from sheet thickness, shear strength and cut area and is used to select the press and size dies.

# Key facts

### Deep drawing contributions
- The forming force consists of the force to deform the material in the blankholder area plus friction in the blankholder and over the die radius [^R0459]
- The main contributions to punch force are blankholder friction and plastic deformation of the drawn material [^R0459]
- The deformation force is directly proportional to the momentary yield stress of the material [^R0459]
- For cylindrical cups the punch force at fracture equals the plane strain tensile strength of the cup wall [^R0459]
- A higher punch force induces more plastic strain in the cup wall, so the remaining flange after drawing is larger, typically by a few percent [^R0459]

### Friction and lubrication
- Punch force increases with increasing roughness; the size of this influence depends on lubricant amount, product type and sheet type [^R0459]
- A higher lubricant quantity consistently gives lower punch forces, and higher roughness gives higher punch forces [^R0459]
- A larger material roughness always results in a larger punch force in deep drawing tests [^R0459]
- The punch force relation to blankholder force has a slope related to blankholder friction [^R0459]
- Punch force was correlated with skid line offset and blank holder force [^R0518]

### Material
- EN AW-5182 showed higher overall forming force than EN AW-6016-T4 at all blankholder forces, attributed to its higher strength and strain hardening [^R0475]

### Validation and measurement
- Punch force versus punch displacement curves were compared between numerical simulations and experiments to validate constitutive models for deep drawing of AA5042 [^R0385]
- Punch force variation was used with wrinkling profile to compare numerical models against Numisheet 2014 Benchmark 4 experiments [^R0385]
- The BBC2008 yield criteria underestimated the punch force variation compared with experiment [^R0385]
- Punch force variation at various punch displacements during the drawing process was reported as a function of displacement [^R0385]
- Punch force was recorded with a 2 MN load cell and tool displacement with a laser distance sensor during cross-shaped deep drawing tests [^R0475]

### Stamping and box parts
- Punch force required for stamping depends on sheet thickness, shear strength of the sheet material, and the area of the design feature of the part [^R0402]
- Punch force for box parts is estimated from ultimate tensile strength, corner radius and total straight edge length [^R0402]
- In the die life model, stripping force is taken as 10 percent of punch force and force on the die block as 5 percent of punch force [^R0402]

### Blanking
- Punch force is calculated as sheet thickness times shear strength times the cut feature area [^R0402]
- Punch force changes during cutting as cutting resistance varies with penetration; after about 30% of thickness penetration it rises while the punch progresses steadily [^R0511]
- Reducing clearance increases punch force, with changes of about 5% to 10% observed in the experiments [^R0511]
- Punch force must be known to choose the press capacity for a blanking operation [^R0511]

# Equations
- Stamping/box-part empirical force: $F_{d,i} = S_{ut}(2\pi r_{c,i} c_1 + l_{s,i} c_2)$, where $F_{d,i}$ is the drawing force, $S_{ut}$ the ultimate tensile strength, $r_{c,i}$ the corner radius, $l_{s,i}$ the total straight edge length, and $c_1$, $c_2$ empirical coefficients [^R0402]. The coefficient $c_2$ is 0.2 for ample clearance with no holding pressure and can rise to 1.0 for difficult drawing [^R0402].
- Blanking/shearing force: $F = t \cdot \tau \cdot a$, where $F$ is punch force, $t$ sheet thickness (mm), $\tau$ shear strength of the sheet material (N/mm$^2$), and $a$ area of the cutting feature (mm$^2$) [^R0402][^R0402].
- Approximate deep drawing punch force: $F_P = \pi d_{punch} \cdot e^{\mu_{die}\cdot \pi/2} \cdot F_{def} + \mu_{bl}\cdot \pi \cdot d_{bl,mean}\cdot F_B$, where $F_P$ is punch force, $d_{punch}$ punch diameter, $\mu_{die}$ die-radius friction coefficient, $\mu_{bl}$ blankholder friction coefficient, $F_{def}$ plastic deformation force, $d_{bl,mean}$ mean diameter of flange contact, and $F_B$ blankholder force. This form was reconstructed from a garbled source and should be treated as approximate [^R0459].

# Practical guidance
- Use the blanking force relation $F = t \cdot \tau \cdot a$ to size the press [^R0402][^R0511]
- Account for lubrication and roughness, since more lubricant lowers and more roughness raises punch force [^R0459]
- Allow for the 5% to 10% force increase from reduced clearance in blanking [^R0511]
- Use the stripping (10%) and die block (5%) force fractions of punch force in die life estimates [^R0402]

# Related concepts

- [blank holder force](/tooling_equipment/blank-holder-force.md)
- [deep drawing](/process_design_simulation/deep-drawing.md)
- [surface roughness](/quality_defects/surface-roughness.md)
- [yield criterion](/plasticity/yield-criterion.md)
- [constitutive model](/plasticity/constitutive-model.md)
- [cup drawing](/process_design_simulation/cup-drawing.md)
- [stripping force](/tooling_equipment/stripping-force.md)
- [die block](/tooling_equipment/die-block.md)
- [corner radius in box drawing](/process_design_simulation/corner-radius-in-box-drawing.md)
- [compound die](/tooling_equipment/compound-die.md)
- [clearance](/tooling_equipment/clearance.md)
- [friction factor](/tribology/friction-factor.md)

[^R0385]: Analysis of Side-Wall Wrinkling in Deep Drawing Processes (2022), p. 6, 7, 10
[^R0402]: AI Applications in Sheet Metal Forming (eds. S. Kumar, H.M.A. Hussein) (2017), p. 145, 190, 217, 223, 231
[^R0459]: Tribology of flat contacts and its application in deep drawing (1997), p. 1, 2, 14, 15, 48, 49, 142, 146
[^R0475]: Tribological investigations on aluminum alloys at different contact conditions for simulation of deep drawing processes (2021), p. 3, 9
[^R0511]: An experimental study for the effect of different clearances on burr, smooth-sheared and blanking force on aluminium sheet metal (2006), p. 3, 4
[^R0518]: Prediction and assessment of skid line formation during deep drawing of sheet metal components by using FEM simulation (2021), p. 3, 4
