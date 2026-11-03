---
type: Phenomenon
title: longitudinal bow
description: Longitudinal bow is out-of-plane permanent curvature along the length of a roll formed section or coil, arising from uneven longitudinal residual strain between edge and web.
tags:
- longitudinal bow
- roll forming
- residual strain
- springback
- coil set
- flattening
sources:
- id: R0490
  resource: /references/R0490.md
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
Longitudinal bow is permanent out-of-plane curvature along the length of a part, measured as the vertical height deviation of the web over the part length relative to the target shape. It is considered to result from uneven longitudinal residual strain distribution, with magnitude depending on the mismatch between longitudinal strain in the edge and in the web [^R0513]. In thick, higher strength coils, a related permanent longitudinal curvature develops during coiling [^R0490].

# Key facts

### Dependence on geometry and thickness
- Bow increases with material thickness: at 1.5 mm bow was low for all materials, while at 2 mm significant bow was observed for all materials [^R0513].
- Bow decreases with increasing flange length, because permanent longitudinal strain at the edge is lower at longer flanges [^R0513].
- Bow decreases with increasing inter-station distance, most strongly for DP600, although peak edge strain is unaffected [^R0513].

### Dependence on material
- DP600, with the lowest yield strength, showed the highest bow for both thicknesses despite having the lowest peak edge strain, because lower yield strength gives less resistance to permanent deformation [^R0513].
- Strain hardening close to yield appears to reduce bow: DP1000 (hardening exponent 0.12) showed less bow than MS900 (hardening exponent 0.06) despite lower yield strength at 2 mm [^R0513].

### Coil curvature
- Thick, higher strength coils are permanently curved longitudinally during coiling, and the bow magnitude is larger closer to the coil center [^R0490].

# Equations
No equations are given in the source notes.

# Practical guidance
- A flattener is required to feed bowed coil into the mill, and also where coil ends are welded or the product is prepunched [^R0490].
- A finish product straightener may compensate for residual stresses [^R0490].

# Related concepts

- [cross-bow](/quality_defects/cross-bow.md)
- [flattener](/tooling_equipment/flattener.md)
- [longitudinal edge strain](/formability_failure/longitudinal-edge-strain.md)
- [yield strength](/plasticity/yield-strength.md)
- [strain hardening](/hardening_microstructure/strain-hardening.md)
- [inter-station distance](/process_design_simulation/inter-station-distance.md)
- [flange length](/process_design_simulation/flange-length.md)

[^R0490]: Roll Forming Handbook (2005), p. 75, 76
[^R0513]: The effect of process and geometric parameters on longitudinal edge strain and product defects in cold roll forming (2017), p. 2, 7, 8, 9, 10, 11
