---
type: Process
title: flat rolling
description: Flat rolling reduces sheet or plate thickness by passing stock between rolls, with volume constancy driving length increase and multi-pass schedules needed when draft exceeds the maximum.
tags:
- rolling
- flat rolling
- draft
- friction
- sheet metal
- slip roll
sources:
- id: R0259
  resource: /references/R0259.md
  title: Model T26472Z/G4011Z/T26751Z 3-in-1 Sheet Metal Machine Owner's Manual
- id: R0264
  resource: /references/R0264.md
  title: Model T25688 24" Slip Roll Owner's Manual
- id: R0317
  resource: /references/R0317.md
  title: 'Applied Metal Forming: Including FEM Analysis'
- id: R0403
  resource: /references/R0403.md
  title: 'Metal Forming Processes: Fundamentals (Z. Huda)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Flat rolling is the forming of flat products such as plate, strip and sheet by passing them between rolls, which compresses the stock in thickness. Because volume is constant, the material elongates mainly in length and somewhat in width. It is the metal forming process that works the largest tonnage of metal worldwide. The same term is also used in the notes for straightening sheet on a slip roll with nearly level rollers.

# Key facts

### Process and volume
- Rolling compresses the plate in thickness; volume is constant, so the plate expands mainly in length and somewhat in width [^R0317]
- Plate and strip are produced by hot rolling slabs; strip is often coiled and then cold rolled to sheet or foil [^R0317]
- Rolling is the metal forming process that works the largest tonnage of metal worldwide [^R0317]

### Velocities and friction
- With sticking friction the exit velocity exceeds roll surface speed (v0 < vR < v1); with sliding friction a neutral point exists where roll and material speeds are equal [^R0317]

### Draft limits and passes
- Maximum draft in single-pass flat rolling is d_max = μ²R; with μ = 0.1 and R = 300 mm this gives 3 mm [^R0403]
- If the required draft exceeds the maximum draft, the reduction is split into several passes; the minimum number of passes is total draft divided by maximum draft, rounded up [^R0403]
- Assuming no widening, strip length after each pass grows in inverse proportion to thickness (L_i · t_i constant); a 550 mm, 15 mm plate reduced to 3 mm becomes 2750 mm long [^R0403]

### Slip roll straightening (sources disagree on setup detail)
- Sheet is straightened or slightly flattened on a slip roll by passing it between flattened rollers under pressure [^R0259][^R0264]
- One source sets the bottom roller about 1/4 inch below the top roller and the rear roller level with the bottom roller at both ends using calipers or a spacer [^R0264]
- Another source says to lower the rear roller until level with the bottom roller, then pass the sheet with thickness knobs tightened, backing off and re-tightening in 1/4 turn increments for additional pressure [^R0259]
- The bottom roller is lifted with equal turns of both thickness knobs until the sheet is held snug, then the sheet is passed through [^R0264]
- Long workpieces should be supported at the exit so they do not sag and bend [^R0259]

# Equations
- Exit velocity: $v_1 = v_0 \frac{A_0}{A_1} = \frac{v_0}{1-r}$, where $v_0$ is entry velocity, $v_1$ exit velocity, $A_0$ and $A_1$ entry and exit cross sections, and $r$ the reduction of area [^R0317]
- Maximum draft per pass: $d_{max}=\mu^{2}R$, where $\mu$ is the friction coefficient and $R$ the roll radius [^R0403]
- Roll contact length: $L_c=\sqrt{R\,d}$, where $R$ is roll radius and $d$ the draft [^R0403]

# Practical guidance
- Split reductions larger than the maximum draft into several passes, using the minimum pass count given by total draft divided by maximum draft, rounded up [^R0403]
- Support long workpieces at the exit so they do not sag and bend [^R0259]

# Related concepts

- [slip roll](/tooling_equipment/slip-roll.md)
- [rolling force](/plasticity/rolling-force.md)
- [bottom roller](/tooling_equipment/bottom-roller.md)
- [section rolling](/tooling_equipment/section-rolling.md)
- [plastic zone](/process_design_simulation/plastic-zone.md)
- [neutral point](/plasticity/neutral-point.md)
- [slab method](/process_design_simulation/slab-method.md)
- [sticking friction](/tribology/sticking-friction.md)
- [sliding friction](/tribology/sliding-friction.md)
- [draft in rolling](/plasticity/draft-in-rolling.md)
- [rolling torque](/process_design_simulation/rolling-torque.md)
- [rolling power](/process_design_simulation/rolling-power.md)

[^R0259]: Model T26472Z/G4011Z/T26751Z 3-in-1 Sheet Metal Machine Owner's Manual (2014), p. 15
[^R0264]: Model T25688 24" Slip Roll Owner's Manual (2013), p. 14
[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 34, 35, 377, 378
[^R0403]: Metal Forming Processes: Fundamentals (Z. Huda) (2024), p. 291, 292
