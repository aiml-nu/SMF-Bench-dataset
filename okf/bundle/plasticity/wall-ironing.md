---
type: Operation
title: ironing
description: Wall ironing is a process that thins a drawn cup or cylinder wall by forcing it through a die or ring with clearance smaller than the wall thickness, often with a punch.
tags:
- ironing
- deep drawing
- wall thinning
- lubrication
- can making
- friction
aliases:
- wall ironing
sources:
- id: R0144
  resource: /references/R0144.md
  title: Sheet Metal Working (Metal Forming Unit 4.1)
- id: R0151
  resource: /references/R0151.md
  title: Sheet Metal Forming (2.810 lecture 6)
- id: R0152
  resource: /references/R0152.md
  title: 'ME-215 Engineering Materials and Processes, Chapter 17: Sheet-Forming Processes'
- id: R0327
  resource: /references/R0327.md
  title: Mechanical Metallurgy of Flat-Rolled Metal Products (Chapter 1) in Handbook of Metalforming Processes
- id: R0406
  resource: /references/R0406.md
  title: 'Metal Forming: Process, Tools, Design (ed. M. Kazeminezhad)'
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
- id: R0455
  resource: /references/R0455.md
  title: Friction and Lubrication in Sheet Metal Forming
- id: R0456
  resource: /references/R0456.md
  title: Drawbead Forces in Sheet Metal Forming
- id: R0565
  resource: /references/R0565.md
  title: 8 Cylindrical deep drawing - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
- id: R0573
  resource: /references/R0573.md
  title: Introduction - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Wall ironing thins the wall of a drawn cup or cylinder by passing it between a punch and a die or ironing ring, with clearance smaller than the wall thickness [^R0144][^R0152][^R0412]. It often accompanies deep drawing and is used in beverage can manufacture [^R0144][^R0151]. Thickness reduction is controlled mainly by the die-punch clearance [^R0412].

# Key facts

### Thinning behaviour
- When die clearance is smaller than the sheet thickness, the cup wall is thinned during drawing; example: 2 mm sheet with clearance 1.8 to 1.9 mm [^R0412].
- Wall thickness can be reduced by more than half in one pass when several dies are used [^R0412][^R0573].
- Several dies in tandem with wide spacing ensure zero entry stress; aluminium beverage cans use three ironing dies, reducing wall thickness to about a third of the original [^R0565].
- Ironing reduces earing and gives a thinner, more uniform wall thickness [^R0327].
- Maximum thickness reduction in simultaneous ironing is smaller than in simple ironing because friction stretches the flange; as drawing ratio decreases, the reduction approaches the simple ironing value [^R0327].

### Kinematics
- Volume constancy gives exit cup velocity equal to punch velocity, which exceeds the entry velocity because the exit thickness is smaller than the entry thickness [^R0412][^R0565].

### Friction and lubrication
- Ironing lubrication is usually more stringent than deep drawing, but its theoretical base is more advanced because it resembles die/workpiece lubrication in wire drawing, strip drawing and hydrostatic extrusion [^R0456].
- Punch-side friction assists the process because the punch moves faster than the incoming material [^R0565].
- Maximum thickness reduction occurs when punch friction exceeds die friction [^R0565].
- In the lubricant film analysis, the film between ironing ring and workpiece is divided into inlet, work and outlet zones; in the inlet zone surfaces are effectively rigid and pressure builds up to about the workpiece yield strength at the inlet/work boundary [^R0455].
- Validated thick film models for ironing ring interfaces include temperature and pressure induced viscosity changes [^R0456].

### Forces
- In micro cup drawing the punch force shows two peaks: the first during sliding over the die corner and the second during ironing; the second peak appears only when surface asperities are modelled [^R0406].
- Ironing forces show the largest scatter in experiments because of high contact pressure [^R0406].

# Equations
- Mass flow balance during ironing, where $t_1$ is entry thickness, $t_2$ exit thickness, $v_1$ entry velocity, $v_p$ punch velocity, $r_i$ inner radius: $2\pi r_i t_1 v_1 = 2\pi r_i t_2 v_p$ [^R0412][^R0565]
- Volume conservation rearranged: $v_1 = v_p \frac{t_2}{t_1}$ [^R0565]
- Maximum ironing thickness reduction ratio, where $\mu_p$ is punch friction, $\mu_d$ die friction and $\gamma$ die semi-angle: $\frac{|\Delta t|}{t_2}\Big|_{max}=\frac{1}{1-(\mu_p-\mu_d)\tan\gamma}$ [^R0565]

# Practical guidance
- To aid ironing, the punch-side friction coefficient should exceed the die-side coefficient, achieved by roughening the punch and heavily lubricating the outside of the cup [^R0412][^R0565].
- Use several ironing dies in tandem to achieve large total thickness reduction [^R0412][^R0565][^R0573].

# Related concepts

- [deep drawing](/process_design_simulation/deep-drawing.md)
- [coining](/tooling_equipment/coining.md)
- [lubrication](/tribology/lubrication.md)
- [can making by deep drawing and ironing](/plasticity/can-making-by-deep-drawing-and-ironing.md)
- [earing](/quality_defects/earing.md)
- [surface topography](/tribology/surface-topography.md)
- [micro sheet metal forming](/process_design_simulation/micro-sheet-metal-forming.md)
- [clearance](/tooling_equipment/clearance.md)
- [coefficient of friction](/tribology/coefficient-of-friction.md)
- [film thickness](/tribology/film-thickness.md)
- [lubrication regime](/tribology/lubrication-regime.md)
- [viscosity pressure and temperature dependence](/tribology/viscosity-pressure-and-temperature-dependence.md)

[^R0144]: Sheet Metal Working (Metal Forming Unit 4.1) (), p. 27
[^R0151]: Sheet Metal Forming (2.810 lecture 6) (2015), p. 12
[^R0152]: ME-215 Engineering Materials and Processes, Chapter 17: Sheet-Forming Processes (), p. 41
[^R0327]: Mechanical Metallurgy of Flat-Rolled Metal Products (Chapter 1) in Handbook of Metalforming Processes (1999), p. 26, 27
[^R0406]: Metal Forming: Process, Tools, Design (ed. M. Kazeminezhad) (2012), p. 131, 132, 136
[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 11, 12, 243, 244, 245
[^R0455]: Friction and Lubrication in Sheet Metal Forming (1978), p. 164
[^R0456]: Drawbead Forces in Sheet Metal Forming (1978), p. 169, 170
[^R0565]: 8 Cylindrical deep drawing - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 9, 10, 11
[^R0573]: Introduction - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 7
