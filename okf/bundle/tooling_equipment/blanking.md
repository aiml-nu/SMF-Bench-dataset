---
type: Process
title: blanking
description: Blanking is a shearing operation that cuts a closed contour from flat sheet so the removed piece becomes the part, a core step before forming.
tags:
- shearing
- sheet metal
- blanking
- punch and die
- yield loss
- scrap
sources:
- id: R0139
  resource: /references/R0139.md
  title: 'Chapter 17: Cold Forming Metal Sheet (Modern Metalworking)'
- id: R0144
  resource: /references/R0144.md
  title: Sheet Metal Working (Metal Forming Unit 4.1)
- id: R0150
  resource: /references/R0150.md
  title: Metal stamping (Lecture 2)
- id: R0151
  resource: /references/R0151.md
  title: Sheet Metal Forming (2.810 lecture 6)
- id: R0152
  resource: /references/R0152.md
  title: 'ME-215 Engineering Materials and Processes, Chapter 17: Sheet-Forming Processes'
- id: R0308
  resource: /references/R0308.md
  title: Analyses of Residual Stresses on Stamped Valves by X-Ray Diffraction and Finite Elements Method
- id: R0317
  resource: /references/R0317.md
  title: 'Applied Metal Forming: Including FEM Analysis'
- id: R0402
  resource: /references/R0402.md
  title: AI Applications in Sheet Metal Forming (eds. S. Kumar, H.M.A. Hussein)
- id: R0403
  resource: /references/R0403.md
  title: 'Metal Forming Processes: Fundamentals (Z. Huda)'
- id: R0493
  resource: /references/R0493.md
  title: Mod-1 Lec-7 Sheet Metal Operations (Manufacturing Processes I)
- id: R0531
  resource: /references/R0531.md
  title: Analysis of aluminum in auto body designs and its strategic implications for the aluminum industry
- id: R0535
  resource: /references/R0535.md
  title: Assessing the potential of yield improvements, through process scrap reduction, for energy and CO2 abatement in the steel and aluminium sectors
- id: R0540
  resource: /references/R0540.md
  title: Yield improvement opportunities for manufacturing automotive sheet metal components
- id: R0541
  resource: /references/R0541.md
  title: 'The energy requirements and environmental impacts of sheet metal forming: An analysis of five forming processes'
- id: R0543
  resource: /references/R0543.md
  title: Scrap, carbon and cost savings from the adoption of flexible nested blanking
- id: R0573
  resource: /references/R0573.md
  title: Introduction - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Blanking is a shearing operation in which a punch forces a closed contour through flat sheet or strip against a die, cutting a blank to the shape and size of the finished part in one step [^R0150][^R0403][^R0493]. The removed piece is the useful product, which distinguishes it from piercing, where the punched-out piece is scrap [^R0403][^R0152]. It is usually the first operation applied to sheet or coil before further pressing [^R0573].

# Key facts

### Definition and distinction from piercing
- Blanking cuts the sheet along a closed outline to separate the piece from surrounding stock [^R0150][^R0308].
- In blanking the cut-out piece is the workpiece; in piercing the cut-out is scrap [^R0403][^R0152][^R0144].
- Blanking produces outside features of a component, while piercing produces holes or internal shapes [^R0403].
- Blanking can be performed on any sheet metal that can be sheared with punches and dies; tool steel must withstand cutting-edge stresses [^R0403].

### Edge quality and mechanics
- Blanking is characterised by large localised deformation followed by ductile fracture [^R0308].
- The blanked edge shows three or four zones: a bending (roll-over) zone, a shearing zone and a fracture zone [^R0308].
- Shearing involves plastic deformation of metal adjacent to the sheared edge [^R0317].
- Blanking is a complicated plastic shearing and fracture process; the cut edge is likely to become locally hardened, which may hinder later forming [^R0573].
- In conventional blanking the sheet tends to lift off the bottom die, giving a lower-quality cut surface [^R0317].
- Fine blanking uses a circumferential blankholder that prevents vertical sheet movement and gives a finer cut surface [^R0317].
- An angular shear (inclined punch face) lowers maximum force and lengthens contact stroke, while total work equals that of a square-faced punch [^R0152].
- Blanking of 1.5 mm UHB 15N20 steel produced residual stresses whose FEM values were close to X-ray diffraction measurements [^R0308].

### Die design
- Blanking dies are single-station cutting dies, used in the first operation when a part is made in a series of stamping operations [^R0402].
- Blanking dies are designed by classifying die size and type from part contour and thickness [^R0402].
- Fixed stripper blanking dies are selected for strip thickness of 1 to 6 mm; movable stripper dies for 0.5 to 1 mm [^R0402].
- Die size is chosen from a diameter equal to blank contour length divided by pi: up to 100 mm small; 100 to 125 mm small-medium; 125 to 150 mm medium; 150 to 250 mm large; above 250 mm extra-large [^R0402].
- Blanking die size equals blank diameter; punch size equals blank size minus twice the clearance [^R0403][^R0150].
- Round holes are preferred over square or rectangular holes because their tooling cost is much lower [^R0150].
- Parts can be cut from strip with a parting die of part width, which uses material better than full-periphery blanking from wider strip [^R0150].

### Material yield and scrap
- Material cost is on average about 75 percent of total stamped part cost, so strip layout is optimised for material utilisation [^R0402].
- Blanking and forming losses were estimated at 10% and 30% respectively, averaged across five components [^R0540][^R0540].
- Blanking yield is about 90% in the case studies; blanking yield losses for a car door and beverage can were between 10 and 32% when combined with stamping [^R0535].
- Nesting software that tessellates blanks in fluid cell forming gave an overall blanking yield of 85% [^R0541].
- Blanking often needs a sacrificial skeleton around each blank; removing it would allow better tessellation and higher material utilisation [^R0535].
- Planned blanking material loss depends on nesting and tessellation and can reach 10% or more [^R0541][^R0540].
- Scrap from blanking arises from nesting gaps, simplified blank shapes, edge trimming and internal cut-outs [^R0540][^R0541].
- Simplifying blanks to a standard blade-cuttable form creates hidden blanking scrap that is misclassified as stamping scrap, because it is removed after forming [^R0540][^R0540].
- A small amount of scrap is taken from the blank perimeter because rough sheared edges and coil edges may crack during forming [^R0540].
- About one third of yield losses in automotive manufacturing arise from cutting flat parts from coil with a blanking press [^R0543].
- Blanking scrap accounts for about one third of average scrap yield in automotive stamping [^R0543].
- Blanking scrap is one of two routes, with trimming, by which purchased sheet leaves the process as waste [^R0541].
- Blanking is the last step of the aluminium supply chain shown, and accumulated yield losses up to this step give the highest embodied energy per kilogram of output [^R0151].

### Cost and emissions
- Example blanking line: 1500 mm by 1200 mm bed, 50 tons required press tonnage, 2500 parts/hr, average power 103 kW [^R0531].
- Example cost model: blanking material loss 1%, reject rate 0.0%, average die change time 0.08 hr, average lot size 20000 parts [^R0531].
- Example predicted blanking press cost $420,000; blanking die cost $40,000 [^R0531].
- Example blanking fabrication cost about $0.21 per piece, with material cost $0.08 per piece as the largest variable cost component [^R0531].
- Blanking manufacturing emissions were estimated at 0.02 t CO2 per tonne of output [^R0543].
- Blanking may be performed on a CNC punch press [^R0139].

# Equations
- Material utilisation in strip layout: $\eta = \frac{n\cdot A}{W\cdot P}\times 100\%$, where $\eta$ is utilisation (%), $n$ the number of blanks, $A$ the blank area, $W$ the strip width and $P$ the pitch of the layout [^R0402].
- Blanking punch diameter: $D_p = D_b - 2c$, where $D_p$ is the punch diameter (mm), $D_b$ the blank diameter (mm) and $c$ the clearance (mm) [^R0403].

# Practical guidance
- Use nesting and tessellation to reduce blanking waste, and consider removing sacrificial skeletons to improve material utilisation [^R0541][^R0535].
- Select die type by strip thickness: fixed stripper for 1 to 6 mm, movable stripper for 0.5 to 1 mm [^R0402].
- Prefer round holes to square or rectangular holes for lower tooling cost [^R0150].
- Cut parts from strip with a parting die of part width where possible to improve material use [^R0150].
- Account for hidden blanking scrap when simplifying blank shapes, so it is not misclassified as stamping scrap [^R0540].

# Related concepts

- [shearing](/tooling_equipment/shearing.md)
- [piercing](/tooling_equipment/piercing.md)
- [stamping](/tooling_equipment/stamping.md)
- [nesting](/process_design_simulation/nesting.md)
- [punching](/tooling_equipment/punching.md)
- [progressive die](/tooling_equipment/progressive-die.md)
- [fracture](/formability_failure/fracture.md)
- [stock utilization](/economics_sustainability/stock-utilization.md)
- [burr](/quality_defects/burr.md)
- [die clearance](/tooling_equipment/punch-die-clearance.md)
- [embodied energy of aluminum sheet](/economics_sustainability/embodied-energy-of-aluminum-sheet.md)
- [residual stress](/springback_residual/residual-stress.md)

[^R0139]: Chapter 17: Cold Forming Metal Sheet (Modern Metalworking) (), p. 4
[^R0144]: Sheet Metal Working (Metal Forming Unit 4.1) (), p. 25
[^R0150]: Metal stamping (Lecture 2) (), p. 1, 4, 6, 7
[^R0151]: Sheet Metal Forming (2.810 lecture 6) (2015), p. 83, 84
[^R0152]: ME-215 Engineering Materials and Processes, Chapter 17: Sheet-Forming Processes (), p. 9, 13
[^R0308]: Analyses of Residual Stresses on Stamped Valves by X-Ray Diffraction and Finite Elements Method (2006), p. 2, 3, 7, 9
[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 22, 42, 43
[^R0402]: AI Applications in Sheet Metal Forming (eds. S. Kumar, H.M.A. Hussein) (2017), p. 78, 80, 84
[^R0403]: Metal Forming Processes: Fundamentals (Z. Huda) (2024), p. 199, 202, 203
[^R0493]: Mod-1 Lec-7 Sheet Metal Operations (Manufacturing Processes I) (2009), p. 9, 10
[^R0531]: Analysis of aluminum in auto body designs and its strategic implications for the aluminum industry (2001), p. 73, 74, 76
[^R0535]: Assessing the potential of yield improvements, through process scrap reduction, for energy and CO2 abatement in the steel and aluminium sectors (2011), p. 4, 10
[^R0540]: Yield improvement opportunities for manufacturing automotive sheet metal components (2017), p. 10, 21, 22, 35, 36, 47, 48
[^R0541]: The energy requirements and environmental impacts of sheet metal forming: An analysis of five forming processes (2017), p. 12, 15
[^R0543]: Scrap, carbon and cost savings from the adoption of flexible nested blanking (2019), p. 1, 2, 6
[^R0573]: Introduction - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 1
