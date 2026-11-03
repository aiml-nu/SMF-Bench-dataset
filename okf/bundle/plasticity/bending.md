---
type: Process
title: bending
description: Bending is plastic deformation of sheet or bar about a linear axis, with little or no change in surface area, producing an angled or curved shape limited by minimum radius and springback.
tags:
- bending
- sheet metal
- press brake
- springback
- minimum bend radius
- neutral axis
sources:
- id: R0139
  resource: /references/R0139.md
  title: 'Chapter 17: Cold Forming Metal Sheet (Modern Metalworking)'
- id: R0144
  resource: /references/R0144.md
  title: Sheet Metal Working (Metal Forming Unit 4.1)
- id: R0152
  resource: /references/R0152.md
  title: 'ME-215 Engineering Materials and Processes, Chapter 17: Sheet-Forming Processes'
- id: R0226
  resource: /references/R0226.md
  title: 'Sheet Metal Fabrication: Process, Hazards, and Safe Work Practices'
- id: R0239
  resource: /references/R0239.md
  title: Sheet Metalworking Process, Risks, and Safety Practices
- id: R0252
  resource: /references/R0252.md
  title: Vevor Metal Roller Review (slip roller)
- id: R0317
  resource: /references/R0317.md
  title: 'Applied Metal Forming: Including FEM Analysis'
- id: R0327
  resource: /references/R0327.md
  title: Mechanical Metallurgy of Flat-Rolled Metal Products (Chapter 1) in Handbook of Metalforming Processes
- id: R0402
  resource: /references/R0402.md
  title: AI Applications in Sheet Metal Forming (eds. S. Kumar, H.M.A. Hussein)
- id: R0403
  resource: /references/R0403.md
  title: 'Metal Forming Processes: Fundamentals (Z. Huda)'
- id: R0405
  resource: /references/R0405.md
  title: Handbook of Flexible and Smart Sheet Forming Techniques (ed. Ajay et al.)
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
- id: R0482
  resource: /references/R0482.md
  title: Mechanical servo press technology for metal forming
- id: R0485
  resource: /references/R0485.md
  title: '2.008 (S25) Lecture 20: Metal Deforming: Forging, Extrusion, Sheet Metal: Processes and Equipment'
- id: R0486
  resource: /references/R0486.md
  title: 'Aluminium Automotive Manual - Manufacturing: 3 Forming'
- id: R0572
  resource: /references/R0572.md
  title: Index - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
- id: R0573
  resource: /references/R0573.md
  title: Introduction - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Bending is plastic deformation of metal about a linear axis in which the surface area of the work is not appreciably changed and the metal is merely bent into shape. The outside of the bend is in tension and the inside in compression, with a neutral axis between them. Press brakes and tube benders are typical equipment, and a press brake bends sheet at exact angles. [^R0152][^R0139][^R0485][^R0239]

# Key facts

### Stress, strain and thickness
- In bending the outer fibres are stretched and the inner fibres compressed, with thinning at the bend to keep volume constant. [^R0144]
- The neutral axis is where stress and strain are zero; it shifts toward the compressive side as bend degree increases. [^R0403][^R0327]
- The centre of the bend thins more than the edges. [^R0152]
- Metal thins when bent, so the product lengthens during forming and the starting blank length must account for it. [^R0152]
- Strain in bending depends on the bend radius and thickness across the section. [^R0572]
- Bending under tension lowers the required bending moment compared with bending alone. [^R0572]

### Bend radius and cracking
- The minimum bend radius is the smallest radius bendable without cracking on the outer tensile surface, normally expressed as a multiple of sheet thickness (e.g. 3T). [^R0144]
- The smallest bend radius depends on metal ductility (reduction in area in tension test) and thickness. [^R0152]
- Cracking or necking occurs on the outside of a bend and wrinkling on the inside. [^R0327]
- Cracking on the outside bend surface may appear if the material lacks ductility. [^R0573]
- Narrow strips (low width-to-thickness ratio) bend with higher ductility; cracks tend to occur near the centre of the strip edge when b/h is high. [^R0144]
- Splitting tendency is greater when the bend axis is parallel to the rolling direction, where inclusions form lines of weakness. [^R0327]
- Bends should be made with the bend axis perpendicular to the rolling direction; intersecting bends should both be at an angle to the rolling direction. [^R0152]
- Inner bend radius should exceed 3t if the alloy's capability is uncertain; bending along the rolling direction increases orange peel. [^R0486]
- Layout the cut so the cut edge lies on the outside of the bend, keeping the burr on the inside. [^R0486]
- Lubrication is avoided over sharp radii because it causes localized strain and splitting. [^R0327]

### Springback and angle accuracy
- The greatest difficulty in bending is usually obtaining an accurate and repeatable bend angle, because elastic springback is appreciable. [^R0573]
- Soft annealed material with small bend radius may have negligible springback, but high springback tendency or large radius requires compensation at design stage. [^R0402]
- High strength steels spring back strongly and stretch flanging can fracture bent flanges. [^R0482][^R0412]
- Elastic springback is the main deviation from the die shape when a sheet is wrapped around a curved die. [^R0317]
- Bends with angles greater than 90 degrees, including springback compensation, typically require partial bending decomposition into two or more operations. [^R0402]
- V bending is more effective than Z for springback control; U bending is side-force balanced and is always preferred in process planning. [^R0402]

### Equipment and process variants
- Press brakes with a punch and die are the usual equipment for sheet bending; they range from manually or CNC-controlled entry-level machines to large tandem press brakes. [^R0403][^R0139]
- Bending is best suited to lower production volumes or thin sheet where casting is difficult. [^R0403]
- On a slip roll the curvature is produced by increasing the top roll depth in several passes, with depth adjusted to metal thickness. Thicker material requires less roll depth per pass and multiple passes to avoid overloading the machine. [^R0252]
- Roll forming uses successive sets of rolls to bend a sheet continuously into channel sections such as roofing panels. [^R0412]
- Section bending of complex channels can produce flange splitting, wrinkling, and a height reduction at the legs compared with the design height. [^R0412]
- In progressive die bending only one part orientation is used for all stations, so bend types beyond a simple V are needed. [^R0402]
- Bending can only be performed after the outline to be bent has been cut; lancing combines cutting and bending in one operation with the same punch. [^R0402]
- Bend types in progressive dies are classified into L, V, Z and U types. [^R0402]
- Stretch flanging causes large tensile stress in the flange and fracture tends to occur; improving sheared edge quality and optimising punch-die clearance before stretch flanging increased the fracturing strain. [^R0482]
- A bending operation generates deformation along a single axis; complex geometries require combining multiple or distinct processes. [^R0405]
- In straight-line bending, plastic deformation occurs only in the bend zone while the adjacent flat regions remain unaffected. [^R0412][^R0573]

# Equations
- Outer surface strain in bending: $e_a=\frac{1}{2}\frac{h}{R}$, where $e_a$ is outer surface strain, $h$ is sheet thickness and $R$ is bend radius. [^R0144]
- V-bending force: $F=K_{bf}\,\sigma_{UTS}\,w\,t/D$, where $F$ is bending force, $K_{bf}$ is the bending factor (1.33 for V-bending), $\sigma_{UTS}$ is ultimate tensile strength, $w$ is width, $t$ is thickness and $D$ is die opening width. [^R0403]
- Approximate force for a good 90 degree bend: $F = 1.33\,\frac{w\,t^{2}\,s}{W}$, where $w$ is strip width, $t$ is thickness, $s$ is ultimate tensile strength and $W$ is die opening width. [^R0327]
- Blank length before bending: $l=50+50+A_b$, where $A_b$ is the bend allowance (the length of the neutral axis through the bend) and the 50 terms are the flange lengths in the source example. [^R0403][^R0485]

# Practical guidance
- Keep the bend axis perpendicular to the rolling direction, and avoid bending parallel to it where splitting is more likely. [^R0152][^R0327]
- Use a minimum inner bend radius (about 3t when alloy capability is uncertain) and check ductility before forming tight bends. [^R0144][^R0486]
- Compensate for springback at the design stage for high-springback or large-radius bends, and split bends above 90 degrees into two or more operations. [^R0402]
- Place the cut edge on the outside of the bend so the burr sits on the inside. [^R0486]
- Improve sheared edge quality and punch-die clearance before stretch flanging. [^R0482]

# Related concepts

- [springback](/springback_residual/springback.md)
- [press brake](/tooling_equipment/press-brake.md)
- [neutral axis](/plasticity/neutral-axis.md)
- [bend allowance](/springback_residual/bend-allowance.md)
- [minimum bend radius](/formability_failure/minimum-bend-radius.md)
- [ductility](/formability_failure/ductility.md)
- [ultimate tensile strength](/plasticity/ultimate-tensile-strength.md)
- [roll forming](/tooling_equipment/roll-forming.md)
- [anisotropy](/plasticity/anisotropy.md)
- [sheet metalworking](/process_design_simulation/sheet-metalworking.md)
- [slip roll](/tooling_equipment/slip-roll.md)
- [stretch forming](/plasticity/stretch-forming.md)

[^R0139]: Chapter 17: Cold Forming Metal Sheet (Modern Metalworking) (), p. 8, 9
[^R0144]: Sheet Metal Working (Metal Forming Unit 4.1) (), p. 28, 29, 30
[^R0152]: ME-215 Engineering Materials and Processes, Chapter 17: Sheet-Forming Processes (), p. 18, 22, 23, 24
[^R0239]: Sheet Metalworking Process, Risks, and Safety Practices (), p. 1
[^R0252]: Vevor Metal Roller Review (slip roller) (), p. 2
[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 40
[^R0327]: Mechanical Metallurgy of Flat-Rolled Metal Products (Chapter 1) in Handbook of Metalforming Processes (1999), p. 19, 20, 21
[^R0402]: AI Applications in Sheet Metal Forming (eds. S. Kumar, H.M.A. Hussein) (2017), p. 16, 17, 18
[^R0403]: Metal Forming Processes: Fundamentals (Z. Huda) (2024), p. 218, 293, 294, 295
[^R0405]: Handbook of Flexible and Smart Sheet Forming Techniques (ed. Ajay et al.) (2023), p. 214
[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 6, 7
[^R0482]: Mechanical servo press technology for metal forming (2011), p. 10
[^R0485]: 2.008 (S25) Lecture 20: Metal Deforming: Forging, Extrusion, Sheet Metal: Processes and Equipment (2025), p. 29
[^R0486]: Aluminium Automotive Manual - Manufacturing: 3 Forming (2002), p. 8
[^R0572]: Index - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 1, 2
[^R0573]: Introduction - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 1, 2
