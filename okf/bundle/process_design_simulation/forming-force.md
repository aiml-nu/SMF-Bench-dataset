---
type: Property
title: forming force
description: Force exerted by the forming tool on the sheet during forming, including its magnitude, components and the factors that raise or lower it.
tags:
- forming force
- incremental forming
- springback
- peak force
- tool diameter
- sheet thickness
sources:
- id: R0079
  resource: /references/R0079.md
  title: In-situ springback compensation in incremental sheet forming
- id: R0142
  resource: /references/R0142.md
  title: Digital Sheet Metal Forming (Figur overview slides)
- id: R0405
  resource: /references/R0405.md
  title: Handbook of Flexible and Smart Sheet Forming Techniques (ed. Ajay et al.)
- id: R0485
  resource: /references/R0485.md
  title: '2.008 (S25) Lecture 20: Metal Deforming: Forging, Extrusion, Sheet Metal: Processes and Equipment'
- id: R0492
  resource: /references/R0492.md
  title: Asymmetric Single Point Incremental Forming of Sheet Metal
- id: R0497
  resource: /references/R0497.md
  title: 'Single point incremental forming: An assessment of the progress and technology trends from 2005 to 2015'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Forming force is the force the forming tool exerts on the sheet, and it is measured in situ or predicted in incremental and single point incremental forming. It is decomposed into bending, stretching and shearing contributions and into axial, radial and tangential components. Its magnitude affects formability, geometric accuracy, machine power and tool durability.

# Key facts

### Magnitude and measurement
- The Figur G15 forming force is rated at 2,000 lbs in each of the X, Y and Z directions [^R0142]
- Force on the tool during SPIF is measured by a spindle-mounted cantilever sensor, and SPIF forces are low relative to conventional stamping [^R0497]
- Forming force is measured with dynamometers and load cells [^R0405]
- Vertical force is measured in situ and used to predict local springback for compensation [^R0079]
- Tool-lift tests showed the vertical force at a given depth and the force on returning to that depth are very close, supporting the assumption that springback is purely elastic [^R0079]
- For 1.21 mm AA 3003-O formed into a truncated pyramid, the maximum axial force measured was about 450 N [^R0492]

### Components and stages
- Forming force divides into bending, stretching and shearing stages [^R0405]
- Most forming energy goes into pushing the sheet down, so the axial force Fa is much larger than the resultant horizontal force Fb of the tangential and radial components [^R0492]
- The axial force peaks at every step down in contouring toolpaths [^R0497]
- At very low wall angles such as 20 degrees the radial force components became nearly zero or even negative, meaning the tool was pushed outwards rather than toward the cone centre [^R0497]
- Shear force is estimated as UTS times the sheared area, stretching force from the average of UTS and yield strength times the area, and bending force from yield strength times b h squared over span L [^R0485]

### Factors that increase force
- Forming force rises with sheet thickness, which is the most influential parameter, followed by step size and tool diameter [^R0405]
- Axial force increases with tool diameter because the tool-sheet contact zone grows [^R0405]
- Larger tool diameters increase forming forces; increasing tool diameter from 10 mm to 25 mm substantially increases the required force, so large diameters can become a limiting factor [^R0492]
- Forces increase with steeper draw angles; for a conical part with a 0.5 mm step, 10 mm tool and 2000 mm/min feed, the total force rose as drawing angle went from 20 to 60 degrees [^R0492]
- Forming force increases with larger tool radius and with step size 
- The resultant force rises with forming depth, mainly because of strain hardening and secondly because the tool-sheet contact area changes [^R0405]
- Power consumption of machines rises as the forming force increases [^R0405]

### Factors that decrease force
- Higher spindle speed decreases forming force, because localised heat softens the material and hydrodynamic lubrication forms between foil and tool [^R0405]
- A larger tool tip radius decreases forming force 
- A smaller wall angle lengthens bending time and strain hardening, reducing peak force [^R0405]
- Tilting the part reduces the relative wall angle, delaying peak force and allowing a steady-state force curve at higher wall angle [^R0405]
- Reduced grain size lowers the forming force, consistent with the Hall–Petch effect [^R0405]

### Peak force and failure
- Peak forces occur in the region where failure occurs at maximum draw angle [^R0492]
- Large peaks at a 60 degree draw angle were interpreted as the sheet approaching its maximum sustainable force, analogous to ultimate tensile strength, indicating approaching failure [^R0492]
- Minimising peak forming force increases formability by delaying failure and improves geometric accuracy [^R0405]
- Online monitoring of tool force predicted failure for a conical part, which was saved by observing the force trend and changing tool diameter and step down [^R0497]
- Online force monitoring does not work well for pyramids, because ribs between planar faces reinforce the part and mask the force rise before failure [^R0497]
- Aluminium is used most often for AISF mainly because of reduced forming forces [^R0492]

### Other notes
- Forces radiate across the sheet from the tool contact point, which makes sheet deformation difficult to predict [^R0142]
- Force models with error below 15 percent have been reported, but fast force simulation and in-situ force control are still needed [^R0497]
- Geometric deviations in SPIF are mainly due to elastic strains from structural bending of the tool, with a minor contribution from localised springback [^R0497]

# Equations
- $F_{shear}=\sigma_{UTS}A_{shear}=\sigma_{UTS}bh$, shearing force, where $\sigma_{UTS}$ is ultimate tensile strength, $b$ width and $h$ thickness [^R0485]
- $F_{stretch}=\frac{\sigma_{UTS}+\sigma_y}{2}bh$, stretching force using average strength, where $\sigma_y$ is yield strength [^R0485]
- $F_{bending}=\frac{\sigma_y b h^2}{L}$, bending force for midspan load on span $L$ [^R0485]
- $F_{max} = F_{measured} / \cos\phi$, maximum force at draw angle, where $\phi$ is the draw angle [^R0492]
- $F_p = 12.761\,\varnothing + 434.5$, empirical peak force $F_p$ in N versus tool diameter $\varnothing$ in mm [^R0492]

# Practical guidance
- Forming force should be reduced, since it affects quality, machine power and durability [^R0405]
- Monitor axial, radial and tangential forces to predict failure and guide changes to tool diameter and step down [^R0497]
- Force is important for machine safety, and its prediction is a key validation target [^R0497]

# Related concepts

- [sheet thickness](/quality_defects/sheet-thickness.md)
- [springback](/springback_residual/springback.md)
- [step size](/process_design_simulation/step-size.md)
- [wall angle](/formability_failure/wall-angle.md)
- [tool diameter](/tooling_equipment/tool-diameter.md)
- [springback compensation](/springback_residual/springback-compensation.md)
- [elastic deformation](/plasticity/elastic-deformation.md)
- [incremental sheet forming](/process_design_simulation/incremental-sheet-forming.md)
- [digital sheet forming](/process_design_simulation/digital-sheet-forming.md)
- [energy consumption](/economics_sustainability/energy-consumption.md)
- [strain hardening](/hardening_microstructure/strain-hardening.md)
- [formability](/formability_failure/formability.md)

[^R0079]: In-situ springback compensation in incremental sheet forming (2019), p. 3
[^R0142]: Digital Sheet Metal Forming (Figur overview slides) (2022), p. 5, 10
[^R0405]: Handbook of Flexible and Smart Sheet Forming Techniques (ed. Ajay et al.) (2023), p. 51, 55, 56, 71, 143, 144, 147, 265, 266
[^R0485]: 2.008 (S25) Lecture 20: Metal Deforming: Forging, Extrusion, Sheet Metal: Processes and Equipment (2025), p. 31
[^R0492]: Asymmetric Single Point Incremental Forming of Sheet Metal (2005), p. 11, 12, 13, 24
[^R0497]: Single point incremental forming: An assessment of the progress and technology trends from 2005 to 2015 (2017), p. 6, 9, 21, 30
