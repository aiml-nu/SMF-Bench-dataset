---
type: Property
title: step size
description: Vertical increment between successive tool passes or contours in incremental sheet forming, controlling surface roughness, forces, formability and production time.
tags:
- incremental forming
- step size
- surface roughness
- formability
- forming force
- toolpath
aliases:
- vertical step size
sources:
- id: R0272
  resource: /references/R0272.md
  title: Tool path planning for hole-flanging process using single point incremental forming
- id: R0405
  resource: /references/R0405.md
  title: Handbook of Flexible and Smart Sheet Forming Techniques (ed. Ajay et al.)
- id: R0492
  resource: /references/R0492.md
  title: Asymmetric Single Point Incremental Forming of Sheet Metal
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Step size is the vertical increment (pitch, delta z) the tool descends between successive horizontal passes or contour levels in incremental sheet forming. It is one of the most influential toolpath parameters, governing surface finish, forming force, formability and thinning. It also sets the trade-off between accuracy and production time.

# Key facts

### Surface quality
- Smaller steps give the best surface quality; surface roughness decreases as step size decreases [^R0405]
- Larger step size produces greater surface roughness, while small step size gives comparatively sparse roughness [^R0405]
- Surface roughness decreases as the axial step size is reduced, but production time increases [^R0405]
- Feed marks became invisible at step sizes below 6 μm in micro-level forming, and water-jet incremental forming showed no feed marks below 0.1 mm step size [^R0405]
- Step size and tool speed are key choices in optimising the tool path to reduce surface roughness [^R0272]

### Forces
- Increasing step size increases maximum forming force because more material is pushed ahead of the tool [^R0405]
- Forming force increases with step size [^R0405][^R0405]
- Increasing the vertical step size increases total forces on the forming tool and machine; among step size, tool diameter and wall angle it has the least significant impact [^R0492]
- Constant angular step size requires higher forming force than constant step size [^R0405]

### Formability and thinning
- Formability decreases as step size increases [^R0405]
- Increasing step size, tool diameter and feed rate reduces formability; a larger step size also lowers formability in polypropylene tests [^R0405]
- Step size is a key parameter, together with tool path, tool radius, initial thickness and feed rate, in reducing formability limits [^R0405]
- Decreasing step size and feed reduces part thinning [^R0405]

### Production time
- Smaller step sizes require more time to form the part because more z-plane motions are needed [^R0405]
- Because it has the least significant force impact, step size can be increased without penalty to reduce production time [^R0492]

### Definitions and examples
- Step size is the vertical distance covered in completing one contour [^R0405]
- In ISF the tool steps vertically downward by a specific step size after each horizontal pass [^R0405]
- Peak force regression for tool diameter, wall angle and step size from a conical part in AA 3003-0 showed good linear fits (R2 about 0.96 to 0.99) [^R0492]
- In a commercial solar oven cavity, a step of 0.4 mm and 0.3 mm was used in two zones [^R0492]
- In the worked example the step depth between tool passes is 0.5 mm [^R0272]

# Equations
- Peak force for 1.21 mm AA 3003-0 conical parts: $F_p = 151.58\,\Delta z + 466.9$, where $F_p$ is peak force in N and $\Delta z$ is vertical step size in mm [^R0492]
- Average stable force: $F_s = 148.13\,\Delta z + 447.17$, where $F_s$ is average stable force in N and $\Delta z$ is vertical step size in mm [^R0492]

# Practical guidance
- Reduce step size to improve surface quality and thinning, accepting longer production time and lower forming force gains [^R0405][^R0405]
- Step size can be increased to shorten production time with limited force penalty, since its influence is the smallest of the main parameters [^R0492]

# Related concepts

- [surface roughness](/quality_defects/surface-roughness.md)
- [forming force](/process_design_simulation/forming-force.md)
- [formability](/formability_failure/formability.md)
- [tool path](/process_design_simulation/tool-path.md)
- [helical tool path](/process_design_simulation/helical-tool-path.md)
- [energy consumption](/economics_sustainability/energy-consumption.md)
- [constant z spiral tool path](/process_design_simulation/constant-z-spiral-tool-path.md)
- [thickness distribution](/quality_defects/thickness-distribution.md)
- [geometric accuracy](/quality_defects/geometric-accuracy.md)
- [single point incremental forming](/process_design_simulation/single-point-incremental-forming.md)
- [surface roughness in incremental forming](/quality_defects/surface-roughness-in-incremental-forming.md)
- [tool diameter](/tooling_equipment/tool-diameter.md)

[^R0272]: Tool path planning for hole-flanging process using single point incremental forming (2024), p. 5, 7
[^R0405]: Handbook of Flexible and Smart Sheet Forming Techniques (ed. Ajay et al.) (2023), p. 27, 42, 51, 53, 55, 58, 59, 63, 69, 71, 137, 266
[^R0492]: Asymmetric Single Point Incremental Forming of Sheet Metal (2005), p. 12, 13, 20
