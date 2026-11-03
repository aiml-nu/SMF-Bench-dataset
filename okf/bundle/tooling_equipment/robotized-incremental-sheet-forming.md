---
type: Equipment
title: robotized incremental sheet forming
description: Incremental sheet forming carried out with industrial robots, which offer flexibility and fast reprogramming but have lower stiffness than CNC machines and face tool-path accuracy issues.
tags:
- incremental forming
- robot
- sheet metal
- accuracy
- stiffness
- dieless forming
aliases:
- robot incremental forming
- robotic incremental sheet forming
sources:
- id: R0268
  resource: /references/R0268.md
  title: Robotized Incremental Sheet Forming trajectory control using deep neural network for force/torque compensator and task-space error tracking controller
- id: R0270
  resource: /references/R0270.md
  title: Forming Strategies for Robotic Incremental Sheet Forming
- id: R0494
  resource: /references/R0494.md
  title: 'The technology of Incremental Sheet Forming: A brief review of the history'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Robotized incremental sheet forming uses an industrial robot instead of a CNC milling machine to move a forming tool over a sheet, forming it by localized incremental deformation without dedicated dies [^R0268][^R0494]. The tool typically has a hemispherical tip 5 to 20 mm in diameter [^R0268]. Variants include a single robot moving the tool and a master-slave pair of robots coordinated by a robot team controller [^R0270].

# Key facts

### Process and suitability
- Incremental sheet forming needs no costly dies, making it suited to small-batch and one-off production [^R0268].
- An industrial robot can be used for incremental forming without changing the basic process [^R0494].
- Industrial robots offer multi-axis flexibility for complex geometries and large workpieces [^R0268].
- Robots can be reprogrammed quickly, reducing setup time compared with CNC machines [^R0268].

### Limitations
- A robot generally has lower stiffness than a CNC machine [^R0494].
- Trajectory tool center point position errors arise mainly from external reaction forces and torques between the forming tool and the elastic sheet, which degrade geometric accuracy [^R0268].

### Master-slave configuration
- One setup used two KUKA KR-210 robots: the master pushes the sheet along the tool path while the slave robot provides support [^R0270].
- The two robots were coordinated by KUKA.RoboTeam, which supports up to four robots [^R0270].

# Practical guidance
- Consider robot stiffness and tool-sheet reaction forces when targeting geometric accuracy, since these are the main sources of tool center point errors [^R0268][^R0494].

# Related concepts

- [incremental sheet forming](/process_design_simulation/incremental-sheet-forming.md)
- [tool center point error](/quality_defects/tool-center-point-error.md)
- [reaction force and torque](/tooling_equipment/reaction-force-and-torque.md)
- [springback](/springback_residual/springback.md)
- [single point incremental forming](/process_design_simulation/single-point-incremental-forming.md)
- [support strategy](/tooling_equipment/support-strategy.md)
- [tool path planning](/process_design_simulation/tool-path-planning.md)
- [kinematic incremental sheet forming](/process_design_simulation/kinematic-incremental-sheet-forming.md)

[^R0268]: Robotized Incremental Sheet Forming trajectory control using deep neural network for force/torque compensator and task-space error tracking controller (2025), p. 1, 2
[^R0270]: Forming Strategies for Robotic Incremental Sheet Forming (2022), p. 3, 4
[^R0494]: The technology of Incremental Sheet Forming: A brief review of the history (2010), p. 11
