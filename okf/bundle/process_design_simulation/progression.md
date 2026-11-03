---
type: Property
title: pitch
description: Progression is the axial or linear advance per cycle (roller pass, die stroke, thread or strip step) that sets spacing between successive features in forming.
tags:
- flow forming
- progressive die
- pitch
- strip feed
- threads
- nesting
aliases:
- progression
sources:
- id: R0076
  resource: /references/R0076.md
  title: Analytical solution of the tooling/workpiece contact interface shape during a flow forming operation
- id: R0154
  resource: /references/R0154.md
  title: 'TriparTech: Progressive Dies & Progressive Die Stamping'
- id: R0328
  resource: /references/R0328.md
  title: 'TO 34-1-10 Technical Manual: Machining Equipment and Fundamentals'
- id: R0530
  resource: /references/R0530.md
  title: Stamping strip layout for optimal raw material utilization
- id: R0548
  resource: /references/R0548.md
  title: 'Lec 18 : Sheet metal forming: Stock Layout-Nesting'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Progression, or pitch, is the constant advance between successive features in a forming process. In flow forming it is the axial distance a roller travels per mandrel revolution, and in progressive dies it is the feed step between stations. In threads it is the axial spacing between adjacent threads, and in strip layouts it is the advance of the strip between successive strokes or blanks. [^R0076][^R0154][^R0328][^R0548]

# Key facts

### Flow forming
- Pitch equals the axial feed rate divided by the mandrel rotation rate. [^R0076]
- Varying pitch by ±50% or more changes the total contact area substantially. [^R0076]
- Increasing pitch increases the tangential contact component Axz, while the overall contact area is less sensitive to pitch. [^R0076]
- In the sensitivity study, pitch has about 50% less effect on overall contact area than starting thickness, but about 50% greater effect on Axz. [^R0076]

### Progressive die and strip layout
- The feeder advances the strip through the die by a fixed distance called the pitch, equal to the spacing between stations. [^R0154]
- Progression is the successive advance of the strip between two stocks. Progression times strip width gives the sheet area used per blank divided by the number of blanks. [^R0548]

### Threads
- Pitch in inches is one divided by the number of threads per inch. [^R0328]

### Computational geometry (sweepline)
- Pitch changes as the sweepline crosses an edge of the Minkowski sum, and changes abruptly at vertices (event points). [^R0530]
- Pitch is the distance from the origin to the intersection of the sweepline with the Minkowski sum edge. [^R0530]

# Equations
- Roller path pitch: $P = \frac{f_z}{n}$, where $P$ is the roller path pitch (mm), $f_z$ is the axial feed rate (mm/min), and $n$ is the mandrel rotation rate (rev/min). [^R0076]
- Strip pitch at sweepline angle: $p = \frac{x_F y_S - x_S y_F}{(y_S - y_F)\cos\theta + (x_F - x_S)\sin\theta}$, where $p$ is the strip pitch, $\theta$ is the sweepline angle, and $(x_S,y_S)$ and $(x_F,y_F)$ are the start and finish vertices of the active Minkowski sum edge. [^R0530]

# Practical guidance
- Choose pitch with the overall effect in mind: in flow forming, a change of ±50% or more in pitch changes total contact area substantially, and increasing pitch raises the tangential contact component. [^R0076]

# Related concepts

- [roller contact area](/process_design_simulation/roller-contact-area.md)
- [flow forming](/plasticity/flow-forming.md)
- [feed rate](/process_design_simulation/feed-rate.md)
- [progressive die stamping](/tooling_equipment/progressive-die-stamping.md)
- [pilot](/tooling_equipment/pilot.md)
- [screw thread](/tooling_equipment/screw-thread.md)
- [minkowski sum](/process_design_simulation/minkowski-sum.md)
- [material utilisation](/economics_sustainability/material-utilization.md)
- [strip layout](/process_design_simulation/strip-layout.md)
- [yield](/economics_sustainability/yield.md)
- [stock layout](/process_design_simulation/stock-layout.md)

[^R0076]: Analytical solution of the tooling/workpiece contact interface shape during a flow forming operation (2010), p. 2, 9, 10
[^R0154]: TriparTech: Progressive Dies & Progressive Die Stamping (2018), p. 1
[^R0328]: TO 34-1-10 Technical Manual: Machining Equipment and Fundamentals (2025), p. 133
[^R0530]: Stamping strip layout for optimal raw material utilization (2000), p. 5
[^R0548]: Lec 18 : Sheet metal forming: Stock Layout-Nesting (2025), p. 6
