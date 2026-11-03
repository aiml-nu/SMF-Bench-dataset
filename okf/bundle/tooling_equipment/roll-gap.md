---
type: Property
title: roll gap
description: Clearance between the top and bottom rolls of a roll forming station, set to accommodate the maximum material thickness including tolerance, coating and embossing.
tags:
- roll forming
- tooling
- roll gap
- clearance
- springforward
- sheet metal
sources:
- id: R0490
  resource: /references/R0490.md
  title: Roll Forming Handbook
- id: R0491
  resource: /references/R0491.md
  title: Roll Forming Handbook
- id: R0513
  resource: /references/R0513.md
  title: The effect of process and geometric parameters on longitudinal edge strain and product defects in cold roll forming
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The roll gap is the clearance between the top and bottom rolls of a forming station. It is set so the maximum material build-up passes without thinning or damaging the rolls. Industrially it is set slightly larger than the material thickness to avoid springforward. The gap must match the designed maximum thickness plus tolerance.

# Key facts

### Sizing
- Rolls are designed for maximum material thickness plus tolerance; for a 0.060 in. maximum with 0.003 in. tolerance the roll gap is 0.063 in. (1.6 mm). [^R0491]
- Roll gap equals maximum specified thickness plus maximum thickness tolerance plus maximum coating thickness plus maximum embossing depth. [^R0490]
- Coated material must fit the gap: 0.060 in. steel with 0.010 in. vinyl gives 0.070 in. total, which will not fit a 0.063 in. gap and the coating is chewed off. [^R0491]

### Consequences of incorrect gap
- Forming material thicker than the roll design gives inferior product, waviness, broken tooling and bent shafts. [^R0491]
- Attempting to roll form material thicker than the specified maximum can break rolls, damage equipment, and cause waviness or scratches. [^R0490]

### Springforward allowance
- In industrial roll forming the roll gap is generally set as a fraction larger than the material thickness to avoid springforward; in this study it was set equal to thickness. The two sources therefore describe different practice: industrial practice uses a gap larger than thickness, while this study used a gap equal to thickness. [^R0513]

# Equations
- $g_{roll} = t_{max} + \Delta t_{tol,max} + t_{coat,max} + d_{emboss,max}$, where $g_{roll}$ is the roll gap, $t_{max}$ is the maximum nominal material thickness, $\Delta t_{tol,max}$ is the maximum thickness tolerance, $t_{coat,max}$ is the maximum coating thickness and $d_{emboss,max}$ is the maximum embossing depth. [^R0490]

# Practical guidance
- Set the roll gap from maximum thickness plus tolerance, adding coating and embossing allowances where present, so that the maximum build-up passes without thinning or damage. [^R0491][^R0490]
- Keep material thickness within the specified maximum; do not roll form thicker stock. [^R0490]
- Industrially, set the gap slightly larger than material thickness to avoid springforward. [^R0513]

# Related concepts

- [springback](/springback_residual/springback.md)
- [material thickness tolerance](/quality_defects/material-thickness-tolerance.md)
- [blank size](/process_design_simulation/blank-size.md)
- [hem](/plasticity/hem.md)
- [bearing block](/tooling_equipment/bearing-block.md)
- [shoulder alignment](/tooling_equipment/shoulder-alignment.md)
- [springforward](/springback_residual/springforward.md)

[^R0490]: Roll Forming Handbook (2005), p. 72
[^R0491]: Roll Forming Handbook (2005), p. 120
[^R0513]: The effect of process and geometric parameters on longitudinal edge strain and product defects in cold roll forming (2017), p. 9
