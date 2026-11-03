---
type: Operation
title: tool path
description: The programmed trajectory followed by the forming tool in incremental sheet forming, which largely governs geometry, accuracy, forces, formability and surface quality.
tags:
- incremental forming
- tool path
- toolpath strategy
- geometric accuracy
- surface roughness
- compensation
sources:
- id: R0267
  resource: /references/R0267.md
  title: Robot-based incremental sheet forming - the tool path planning
- id: R0272
  resource: /references/R0272.md
  title: Tool path planning for hole-flanging process using single point incremental forming
- id: R0405
  resource: /references/R0405.md
  title: Handbook of Flexible and Smart Sheet Forming Techniques (ed. Ajay et al.)
- id: R0497
  resource: /references/R0497.md
  title: 'Single point incremental forming: An assessment of the progress and technology trends from 2005 to 2015'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The tool path is the locus of coordinates followed by the moving forming tool in incremental forming, generated from the CAD model by computer-aided process planning or CAM software [^R0405][^R0405]. Because incremental forming overlaps local deformations along the trajectory, the tool path is the main lever for controlling final geometry, accuracy and productivity [^R0267]. Its type, tool direction and tool geometry also affect surface finish, forces and forming limit [^R0272][^R0405].

# Key facts

### Geometry and accuracy
- Tool path and intrusion depth both have a considerable effect on geometrical accuracy; higher intrusion and lower depth lead to springforward and springback respectively [^R0272].
- Tool path selection should favour geometric accuracy, low resultant force on the forming tool and higher forming limit [^R0272].
- Multi-step tool paths enhance the process window of SPIF compared with single-pass approaches [^R0497].
- Toolpath compensation using MARS-based methods reduced maximum deviations of formed thin sheet molds to about 0.56 to 0.92 mm [^R0497][^R0497].
- Feature-based and regression-based compensation of toolpaths has been used to improve accuracy of cranial implants, with maximum deviations below 1 mm in many cases [^R0497][^R0497].

### Surface finish
- Tool path had little influence on surface finish, but spiral paths avoid the straight-line scars left by profile paths [^R0405].
- A profile tool path leaves a straight-line scar mark on the surface, whereas a spiral tool path avoids this drawback [^R0405].
- Consistent scallop height with variable step sizes gives a superior surface finish in TPIF [^R0405].
- Step size and tool speed are part of tool path selection and reduce surface roughness of hole flanges [^R0272].
- Tool entry and exit marks create surface roughness, a recognised limitation of ISF [^R0405].

### Forces, wall thickness and tool direction
- Constant angular step size requires higher forming force than constant step depth [^R0405].
- Multistep tool paths give thicker walls than single-step paths, but leave a thinner bottom layer [^R0405].
- Tool direction had no major effect on formability in one study, while another found 15% higher forming angle in conventional than climb direction for titanium [^R0405][^R0405]. These findings disagree on the influence of tool direction.

### Common path types and productivity
- Truncated cone and square pocketing are the most commonly used tool path types in ISF [^R0405].
- Designing a successful tool path depends on material parameters, tool diameter, step depth and tool path shape [^R0267].
- Production time depends on the length of the tool path, the punch speed and the available equipment power, so simulating the process beforehand is recommended [^R0267].

# Practical guidance
- Keep a 90-degree angle between the surface being processed and the tool, which favours forming and improves part accuracy [^R0267].
- Simulate the process beforehand to estimate production time, which depends on path length, punch speed and equipment power [^R0267].
- Prefer spiral paths over profile paths where surface scars must be avoided [^R0405].
- Use multi-step paths where wall thickness and process window are priorities [^R0405][^R0497].

# Related concepts

- [surface roughness](/quality_defects/surface-roughness.md)
- [step size](/process_design_simulation/step-size.md)
- [spiral tool path](/process_design_simulation/spiral-tool-path.md)
- [z-level tool path](/process_design_simulation/z-level-tool-path.md)
- [geometric accuracy](/quality_defects/geometric-accuracy.md)
- [resultant force](/tooling_equipment/resultant-force.md)
- [G-code](/process_design_simulation/g-code.md)
- [formability](/formability_failure/formability.md)
- [tool path compensation](/springback_residual/toolpath-compensation.md)
- [incremental sheet forming](/process_design_simulation/incremental-sheet-forming.md)
- [springback](/springback_residual/springback.md)
- [forming time](/rate_temperature/forming-time.md)

[^R0267]: Robot-based incremental sheet forming - the tool path planning (2021), p. 4, 5
[^R0272]: Tool path planning for hole-flanging process using single point incremental forming (2024), p. 2, 7
[^R0405]: Handbook of Flexible and Smart Sheet Forming Techniques (ed. Ajay et al.) (2023), p. 35, 42, 51, 53, 59, 63, 265
[^R0497]: Single point incremental forming: An assessment of the progress and technology trends from 2005 to 2015 (2017), p. 26, 28, 29
