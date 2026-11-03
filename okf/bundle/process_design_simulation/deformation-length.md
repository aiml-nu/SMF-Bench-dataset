---
type: Property
title: deformation length
description: Length of strip ahead of each forming roll station over which bending deformation occurs, governed mainly by flange length, fold angle and thickness.
tags:
- roll forming
- deformation length
- strain
- station spacing
- bending
- flange
sources:
- id: R0408
  resource: /references/R0408.md
  title: The prediction of deformation length in cold roll-forming
- id: R0513
  resource: /references/R0513.md
  title: The effect of process and geometric parameters on longitudinal edge strain and product defects in cold roll forming
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Deformation length is the distance of strip, on the entry side of each forming roll station, over which bending deformation takes place. It is a theoretical length used to judge how strain is calculated and whether the spacing of subsequent roll stations influences the edge strain. It is set by the geometry of the flange and the fold rather than by the material's mechanical properties.

# Key facts

### Role in roll forming
- Deformation extends only a limited distance preceding each forming roll, and this length affects strain calculation and the positioning of subsequent rolls [^R0408]
- For most conditions studied, the deformation length was lower than the inter-station distance, which explains the small effect of station distance on edge strain [^R0513]

### Dependencies
- Deformation length depends strongly on flange length, prescribed fold angle and material thickness [^R0408]
- It is practically independent of material mechanical properties for the cases studied [^R0408]

### Validation
- Predicted deformation length agreed with experiment for mild steel and aluminium 0.6 mm strip, with most errors within plus or minus 6 percent [^R0408]

# Equations
- $L = a\sqrt{\frac{8 a \theta_p}{3 t}}$, where $L$ is the predicted deformation length, $a$ is the flange length, $\theta_p$ is the prescribed fold angle (in radians in the derivation), and $t$ is the strip thickness; obtained by minimizing total plastic work [^R0408]
- $L = \sqrt{\frac{8 a^{3} \Delta\theta}{3t}}$, where $L$ is the deformation length, $a$ is the flange length, $\Delta\theta$ is the forming angle increment, and $t$ is the thickness (Bhattacharyya model) [^R0513]

# Practical guidance
- Compare the deformation length with the inter-station distance to judge whether station spacing affects edge strain [^R0513]

# Related concepts

- [plastic work minimization](/process_design_simulation/plastic-work-minimization.md)
- [rigid perfectly plastic model](/plasticity/rigid-perfectly-plastic-model.md)
- [flange length](/process_design_simulation/flange-length.md)
- [sheet thickness](/quality_defects/sheet-thickness.md)
- [forming angle method](/process_design_simulation/forming-angle-method.md)
- [inter-station distance](/process_design_simulation/inter-station-distance.md)
- [longitudinal edge strain](/formability_failure/longitudinal-edge-strain.md)

[^R0408]: The prediction of deformation length in cold roll-forming (1984), p. 2, 3, 5, 9, 10
[^R0513]: The effect of process and geometric parameters on longitudinal edge strain and product defects in cold roll forming (2017), p. 6, 7
