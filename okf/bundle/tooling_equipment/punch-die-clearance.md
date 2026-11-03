---
type: Property
title: die clearance
description: Gap between punch and die that must be matched to sheet thickness, material strength and operation to control cut quality, burrs, springback and tool life.
tags:
- punching
- blanking
- die design
- clearance
- burr
- springback
aliases:
- punch and die clearance
- punch die clearance
- punch-die clearance
- punch-to-die clearance
sources:
- id: R0150
  resource: /references/R0150.md
  title: Metal stamping (Lecture 2)
- id: R0228
  resource: /references/R0228.md
  title: 'Sheet Metal Forming: Process & Application'
- id: R0328
  resource: /references/R0328.md
  title: 'TO 34-1-10 Technical Manual: Machining Equipment and Fundamentals'
- id: R0401
  resource: /references/R0401.md
  title: Work-hardening Behavior and Springback Simulation of Lean Duplex Stainless Steel (NSSC 2120)
- id: R0402
  resource: /references/R0402.md
  title: AI Applications in Sheet Metal Forming (eds. S. Kumar, H.M.A. Hussein)
- id: R0410
  resource: /references/R0410.md
  title: 'Principles of Shearing, Blanking, and Piercing (ASM Handbook Vol. 14B, Metalworking: Sheet Forming)'
- id: R0454
  resource: /references/R0454.md
  title: Tooling and Die Wear (AHSS Application Guidelines)
- id: R0480
  resource: /references/R0480.md
  title: 'Fine-Edge Blanking (ASM Handbook Vol. 14B, Metalworking: Sheet Forming)'
- id: R0510
  resource: /references/R0510.md
  title: Hole Expansion Testing (AHSS Guidelines)
- id: R0520
  resource: /references/R0520.md
  title: Cutting, Blanking, Shearing & Trimming (AHSS Guidelines)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Punch die clearance is the gap between the punch and the die. It is selected from sheet thickness, material type and hardness or strength, and the operation being performed. Clearance controls cut quality, burr formation, material flow, springback and tool wear. Notes differ on the appropriate value, so the figures below are kept as reported.

# Key facts

### General selection
- Clearance is determined by material type and thickness and by the operation to be performed [^R0150]
- Clearance must match the material thickness during punch and die setup [^R0328]
- Proper clearance is critical to clean cuts and minimised burr formation [^R0328][^R0328]
- Correct clearance and tolerances ensure clean cuts and proper material flow [^R0328]
- Clearance is mainly set by material thickness and is also affected by punch profile and workpiece material [^R0480]
- Clearance is selected by trial and error, and its effect on blanking force and work depends on material and thickness [^R0410]
- Clearance should increase with sheet tensile strength, from about 6% of thickness for mild steel up to 16% or higher above 1400 MPa tensile strength [^R0520]
- Recommended clearance increases with sheet thickness even at the same strength level [^R0520][^R0520]
- Clearance is generally recommended to be at least 1.10 times the sheet thickness [^R0402]
- Clearance between punch and die ranges from 1.1t to 1.5t, where t is the initial sheet thickness [^R0402]

### Typical values by material
- Mild steel: typically 8-12% of material thickness [^R0228]
- Harder materials: about 12-15% of thickness [^R0228]
- Stainless steel AISI 1090 (shear strength 600-650 N/mm2, hardness 50-55 HRC, thickness up to 1.0 mm): 5.4% of sheet thickness all around [^R0402]
- Brass (shear strength 350-400 N/mm2, hardness 40-50 HRC, thickness up to 1.0 mm): 3.8% of sheet thickness all around [^R0402]
- Advanced high-strength steels: about 15% was optimal for three AHSS grades, while 10% gave poor hole expansion; ISO 16630 specifies 12%, which may miss grade-specific optima [^R0520]
- CP1200: hole expansion improved from 10% to 15% clearance, and 20% was better than 10% but worse than 15%, so the 10% rule of thumb does not apply to all grades [^R0520]
- DP590: a traditional 10% clearance used for HSLA was too small, and 15% is recommended at the thickness studied [^R0454]
- Fine-blanking: about 0.2 to 0.5% of material thickness, roughly one-tenth of conventional blanking clearance (about 2 to 5%) [^R0480][^R0480]

### Effects of small clearance
- Small clearances require better press and die alignment, cause greater punching force and more punch wear, and can produce secondary shear and voids [^R0520]
- A small clearance confines deformation to a narrow zone and restricts metal flow outside the deformation zone [^R0480]
- Clearance smaller than the sheet thickness produces an ironing effect [^R0401]
- Clearance below about 6% for 3 mm material causes excessive tool wear and press stress [^R0410]
- A smaller clearance decreases the die shoulder bend radius, increases friction between side wall and tools, and hinders material flow, raising tension between die face and punch shoulder [^R0401]

### Effects of large clearance
- Larger clearances reduce tool wear but increase rollover and burr, and can cause tensile fracture in the rollover zone or punch chipping for high-strength martensitic grades [^R0520]
- Excessive clearance can cause punch cracking and head breakage from higher snap-through and reverse-unloading forces; adding shear angles to the punch face reduces these forces [^R0454]
- Increasing clearance to 8-12% reduces blanking work [^R0410]
- Edge quality improves as clearance increases to about 6-10%, beyond which plastic deformation occurs [^R0410]
- Increasing clearance beyond the proper value further reduces the ability to expand a cut edge [^R0510]

### Springback and force
- Reducing clearance from 1.5 mm to 1.0 mm (equal to the 1.0 mm sheet thickness) reduced springback in simulation and draw-bending experiment [^R0401][^R0401]
- At 1.0 mm clearance, bending and unbending strain increase and side wall stress becomes more uniform with higher tensile stress, which improves springback [^R0401]
- Dynamic blanking force is about 20-25% higher than static force for the same material and thickness [^R0410]
- Harder metals need higher maximum blanking force than softer metals of the same ultimate shear stress [^R0410]
- Higher cutting speed gave better sheared edge ductility for DP780 and a 980 MPa third-generation steel, with minimal rollover and negligible burr [^R0520]

### Tooling and wear
- Testing sheets of different thicknesses requires multiple punches or dies to keep clearance consistent as a percentage of thickness [^R0510]
- In production, clearance changes through tool wear and press misalignment and can vary around the cut perimeter; this is magnified as sheet strength increases [^R0510][^R0510]
- Wear and misalignment change clearance and degrade edge quality and hole expansion [^R0510]
- Die angle and die land are chosen by thickness: 0.25 degrees and 3.5 mm land up to 1.6 mm; 0.5 degrees and 4.0 mm for 1.6 to 4.5 mm; 0.75 degrees and 5.5 mm above 4.5 mm [^R0402]

# Equations
- Punch length at stage i: $l_{punch,i} = l_{p,i} - C$, where $l_{p,i}$ is the part length at stage i and $C$ is the clearance [^R0402]
- Die length at stage i: $l_{die,i} = l_{punch,i} + 2C$, where $C$ is the clearance [^R0402]

# Practical guidance
- Set clearance as a percentage of sheet thickness that increases with strength and thickness, and check it against the grade-specific optimum rather than a single rule of thumb [^R0520][^R0520]
- For sheet thickness near the punch-die gap in draw bending, set clearance equal to thickness to reduce springback without causing ironing [^R0401]
- Use shear angles on the punch face when clearance is large to reduce snap-through and reverse-unloading forces [^R0454]
- Maintain alignment and monitor wear, since clearance drift degrades edge quality [^R0510][^R0520]

# Related concepts

- [burr](/quality_defects/burr.md)
- [tool wear](/tooling_equipment/tool-wear.md)
- [blanking](/tooling_equipment/blanking.md)
- [punching](/tooling_equipment/punching.md)
- [hole expansion ratio](/formability_failure/hole-expansion-ratio.md)
- [stamping](/tooling_equipment/stamping.md)
- [springback](/springback_residual/springback.md)
- [die shoulder radius](/springback_residual/die-shoulder-radius.md)
- [blank holder force](/tooling_equipment/blank-holder-force.md)
- [ironing](/plasticity/wall-ironing.md)
- [punch radius](/tooling_equipment/punch-radius.md)
- [die radius](/tooling_equipment/die-radius.md)

[^R0150]: Metal stamping (Lecture 2) (), p. 1
[^R0228]: Sheet Metal Forming: Process & Application (), p. 3, 10
[^R0328]: TO 34-1-10 Technical Manual: Machining Equipment and Fundamentals (2025), p. 250, 252, 265, 266
[^R0401]: Work-hardening Behavior and Springback Simulation of Lean Duplex Stainless Steel (NSSC 2120) (2021), p. 4, 5
[^R0402]: AI Applications in Sheet Metal Forming (eds. S. Kumar, H.M.A. Hussein) (2017), p. 98, 133, 200
[^R0410]: Principles of Shearing, Blanking, and Piercing (ASM Handbook Vol. 14B, Metalworking: Sheet Forming) (2006), p. 9
[^R0454]: Tooling and Die Wear (AHSS Application Guidelines) (), p. 7, 8
[^R0480]: Fine-Edge Blanking (ASM Handbook Vol. 14B, Metalworking: Sheet Forming) (2006), p. 2, 3
[^R0510]: Hole Expansion Testing (AHSS Guidelines) (2026), p. 2
[^R0520]: Cutting, Blanking, Shearing & Trimming (AHSS Guidelines) (2026), p. 3, 4, 6, 7, 8, 9, 10, 18
