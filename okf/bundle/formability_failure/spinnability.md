---
type: Property
title: spinnability
description: Spinnability is the maximum thickness reduction a metal can withstand in shear spinning or flow forming before fracture, linked to tensile ductility measures.
tags:
- spinning
- shear forming
- ductility
- thickness reduction
- fracture
- formability
sources:
- id: R0411
  resource: /references/R0411.md
  title: A review of the mechanics of metal spinning
- id: R0487
  resource: /references/R0487.md
  title: A review of spinning, shear forming and flow forming processes
- id: R0492
  resource: /references/R0492.md
  title: Asymmetric Single Point Incremental Forming of Sheet Metal
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Spinnability is the maximum thickness reduction a material of a given initial thickness can achieve in shear spinning before fracture. It is used to bound forming limits in spinning operations. Kegg defined it this way and related it to tensile behaviour.[^R0492][^R0411]

# Key facts

### Test method and definition
- Kegg tested spinnability by shear spinning on an ellipsoidal mandrel whose wall angle varies from 0 to 90 degrees, i.e. thickness reduction from 0 to 100 percent.[^R0411]
- Spinnability was defined by Kegg as the maximum thickness reduction a material with initial thickness t_i can achieve.[^R0492]

### Correlation with tensile and ductility properties
- Kegg proposed an empirical relation linking the limiting thickness reduction to the reduction of area at fracture in a tensile test.[^R0411]
- For materials with a tensile reduction of 80% or less, the limiting spinning reduction is equal to or greater than the limiting tensile reduction (Kegg).[^R0487]
- Hayama later related spinnability to the strain hardening exponent (for flange wrinkling) and tensile reduction in area (for wall fracture).[^R0411]
- For metals with true fracture strain below 0.5, spinnability depends on ductility; for true fracture strain of 0.5 or greater, a maximum reduction limit exists that further ductility does not raise.[^R0411][^R0487]

### Process parameters
- Roller corner radius, roller velocity and mandrel speed do not affect spinnability, while mandrel angle has a large effect (Kalpakcioglu).[^R0487]
- Feed rate is the most important parameter for shear spinning of cones; careful feed adjustment allowed shear spinning to a wall angle of about 8 degrees.[^R0411]
- Kalpakcioglu reported that the minimum wall angle that can be spun is approximately 15 degrees.[^R0411]
- In flow forming, only feed rate among nose radius, roller angle and feed significantly influences tube spinnability.[^R0487]

# Equations
- $\%\,\text{reduction}=\frac{t_i-t_f}{t_i}\times100$, where $t_i$ is the initial thickness and $t_f$ is the final thickness; this gives the thickness reduction percentage.[^R0492]

# Practical guidance
- Careful adjustment of feed rate is the key lever for reaching low wall angles in shear spinning of cones.[^R0411]
- Mandrel angle, rather than roller radius or speeds, should be treated as the main geometric control on spinnability.[^R0487]

# Related concepts

- [fracture](/formability_failure/fracture.md)
- [reduction of area](/tooling_equipment/reduction-of-area.md)
- [strain hardening exponent](/hardening_microstructure/strain-hardening-exponent.md)
- [shear spinning](/plasticity/shear-spinning.md)
- [over-spinning](/process_design_simulation/over-spinning.md)
- [feed ratio](/process_design_simulation/feed-ratio.md)
- [wall angle](/formability_failure/wall-angle.md)
- [shear forming](/plasticity/shear-forming.md)
- [true fracture strain](/formability_failure/true-fracture-strain.md)
- [feed rate](/process_design_simulation/feed-rate.md)
- [sine law](/plasticity/sine-law.md)
- [draw angle](/formability_failure/draw-angle.md)

[^R0411]: A review of the mechanics of metal spinning (2010), p. 9, 16, 19
[^R0487]: A review of spinning, shear forming and flow forming processes (2003), p. 10, 15
[^R0492]: Asymmetric Single Point Incremental Forming of Sheet Metal (2005), p. 1, 2
