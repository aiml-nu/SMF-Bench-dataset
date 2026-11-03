---
type: Process
title: progressive die stamping
description: Progressive die stamping is a high-volume sheet metal process in which a coil-fed strip advances through successive stations of one die, each performing a modification, with a finished part cut off per press stroke.
tags:
- sheet metal
- stamping
- progressive die
- mass production
- strip layout
- tooling
sources:
- id: R0149
  resource: /references/R0149.md
  title: The Importance of Metal Stamping in Today's World
- id: R0154
  resource: /references/R0154.md
  title: 'TriparTech: Progressive Dies & Progressive Die Stamping'
- id: R0402
  resource: /references/R0402.md
  title: AI Applications in Sheet Metal Forming (eds. S. Kumar, H.M.A. Hussein)
- id: R0484
  resource: /references/R0484.md
  title: A Data-Based Tool Failure Prevention Approach in Progressive Die Stamping
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Progressive die stamping is a sheet metal process in which a coil-fed strip is moved through a series of punches and dies, each station performing a successive modification [^R0149][^R0154]. All stations act simultaneously on each press stroke, and a finished part is separated at the final cutoff station [^R0154]. It is regarded as the highly productive, though most complex, sheet metal process and is suited to mass production and automation [^R0402][^R0149].

# Key facts

### Station structure and operation
- Progressive dies contain several work stations, each performing one or more operations such as piercing, blanking, coining, bending, forming and drawing [^R0154].
- The strip is pushed through all stations at a constant distance called the pitch [^R0154].
- The final station is a cutoff operation that separates the finished part from the carrier web; one completed part is released per press stroke [^R0154].
- A single tooling setup for tiny washers can include more than 50 tools operating simultaneously, with stroke rates of several hundred strokes per minute [^R0484].

### Economics and quality
- Progressive die stamping gives the lowest part cost at high volumes because of high production rates, low labour per part and often no secondary operations [^R0154].
- Consistency of part quality can be maintained within the limits of tool wear [^R0402].
- In progressive die stamping of small parts, deterioration of tool condition easily leads to reduced quality or more defects, so tool maintenance also indirectly improves quality [^R0484].

### Strip layout planning
- Strip layout planning determines layout angle, material width and pitch, cutting burr side, forming direction, number of stations, operations per station and their sequence [^R0402].
- Once the strip layout is set, material utilization, tooling size and cost, press tonnage and production rate can be estimated, supporting early quotations [^R0402].

### Force monitoring
- Tonnage is the combined effect of multiple simultaneously working tools, so the force signal of one stroke must be segmented into portions [^R0484].

# Practical guidance
- Plan the strip layout early, since it fixes material utilization, tooling cost, press tonnage and production rate [^R0402].
- Maintain tooling regularly, because tool deterioration reduces part quality and increases defects [^R0484].

# Related concepts

- [blanking](/tooling_equipment/blanking.md)
- [metal stamping](/tooling_equipment/metal-stamping.md)
- [progressive die](/tooling_equipment/progressive-die.md)
- [pitch](/process_design_simulation/progression.md)
- [pilot](/tooling_equipment/pilot.md)
- [cutoff operation](/tooling_equipment/cutoff-operation.md)
- [die set](/tooling_equipment/die-set.md)
- [strip layout](/process_design_simulation/strip-layout.md)
- [bending](/plasticity/bending.md)
- [die design](/tooling_equipment/die-design.md)
- [tool failure](/quality_defects/tool-failure.md)
- [tonnage monitoring](/testing_characterisation/tonnage-monitoring.md)

[^R0149]: The Importance of Metal Stamping in Today's World (), p. 2
[^R0154]: TriparTech: Progressive Dies & Progressive Die Stamping (2018), p. 1, 2
[^R0402]: AI Applications in Sheet Metal Forming (eds. S. Kumar, H.M.A. Hussein) (2017), p. 14, 15, 20
[^R0484]: A Data-Based Tool Failure Prevention Approach in Progressive Die Stamping (2023), p. 1, 2
