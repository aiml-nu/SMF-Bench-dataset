---
type: Property
title: reduction ratio
description: Reduction ratio is the ratio of initial to final cross-sectional area used mainly in extrusion, where it distinguishes large reductions better than fractional area reduction.
tags:
- extrusion
- drawing
- area reduction
- metal forming
- die design
sources:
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
The reduction ratio is the ratio of the initial cross-sectional area to the final cross-sectional area of a workpiece. It is preferred over fractional area reduction for extrusion because area reduction saturates near 1 at large reductions. Industrial practice in drawing limits it to specific values per die.

# Key facts
### Extrusion
- In industrial extrusion, reduction ratios of 20 to 200 are common, corresponding to area reductions of 95 to 99.5 percent. [^R0317]
- Area reduction saturates near 1 for large extrusion reductions, so the reduction ratio is preferred for extrusion. [^R0317]

### Drawing
- Common industrial practice limits the reduction ratio to 0.5 for a single die and 0.3 for multiple dies. [^R0403]

# Equations
- Extrusion reduction ratio: $R=\frac{A_0}{A_1}=\frac{1}{1-r}$, where $R$ is the reduction ratio, $A_0$ is the initial area, $A_1$ is the final area, and $r$ is the area reduction. [^R0317]
- Area reduction: $r = \frac{A_o - A_f}{A_o}$, where $r$ is the area reduction, $A_o$ is the original cross-sectional area, and $A_f$ is the final cross-sectional area. [^R0403]

# Practical guidance
- Use the reduction ratio rather than area reduction when describing large extrusion reductions. [^R0317]
- Limit drawing reduction to about 0.5 per single die and 0.3 per die in multi-die drawing. [^R0403]

# Related concepts

- [area reduction](/process_design_simulation/area-reduction.md)
- [extrusion](/process_design_simulation/extrusion.md)
- [rod/wire drawing](/tooling_equipment/rod-wire-drawing.md)
- [draft](/process_design_simulation/draft.md)
- [true strain](/plasticity/true-strain.md)

[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 91, 92
[^R0403]: Metal Forming Processes: Fundamentals (Z. Huda) (2024), p. 155
