---
type: Phenomenon
title: shear affected zone
description: A narrow band of work-hardened, pre-deformed and microstructurally damaged material adjacent to a sheared or punched edge that lowers the stretchability and hole expandability of the edge.
tags:
- sheared edge
- stretchability
- hole expansion
- damage
- work hardening
- advanced high strength steel
sources:
- id: R0055
  resource: /references/R0055.md
  title: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings
- id: R0449
  resource: /references/R0449.md
  title: Shear Affected Zone (AHSS Application Guidelines)
- id: R0509
  resource: /references/R0509.md
  title: Uncertainty quantification for conical hole expansion test of DP800 sheet metal
- id: R0510
  resource: /references/R0510.md
  title: Hole Expansion Testing (AHSS Guidelines)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The shear affected zone is a narrow band of work-hardened and microstructurally damaged material lying next to a sheared or punched edge, behind the cut face itself. Its plastic deformation and damage are a key contributor to sheared edge stretching failures and it governs hole expandability. Its depth and properties depend on the cutting process and on the steel microstructure and strength.[^R0449][^R0509][^R0510]

# Key facts

### Formation and extent
- The zone is formed by the cutting process in addition to the cut face, and its depth and influence depend on the cutting process (shearing, water jet, laser, etc.) and on steel microstructure and strength.[^R0449]
- Hole punching pre-deforms the material near the hole edge, forming a shear affected zone where strain is concentrated.[^R0509]
- Wu et al. reported peak strain in the zone can exceed 3 and that the zone extends about 0.5 mm or 31% of the thickness.[^R0509]
- For DP780 (initial thickness 1.56 mm) the zone depth is about 41% of sheet thickness; for CP800 (initial thickness 2.90 mm) it is about 20% of sheet thickness.[^R0449]
- Depth can be measured with a hardness profile starting at the edge; the zone ends where hardness levels off to bulk hardness.[^R0449]
- Grain rotation within the zone increases with proximity to the sheared edge, visible in an etched cross-section.[^R0449]

### Effect on edge stretchability
- Many studies conclude that plastic deformation within the zone is a key contributor to sheared edge stretching failures.[^R0449]
- A larger zone promotes nucleation, growth and coalescence of voids, lowering edge stretchability.[^R0449]
- Edge damage from punching lowers hole expansion capability and forms the core of what is called the shear affected zone (SAZ).[^R0510]
- A larger scaling factor k gives a steeper pre-strain decay and a smaller zone, which increases hole expansion ratio (HER); a smaller zone is therefore desirable for higher HER.[^R0509]

### Modelling
- The zone affects the strain path during early stretching of a sheared edge, so it must be included in finite element analysis of sheared edge stretching to model the final forming limit correctly.[^R0055]
- Lacking knowledge of zone properties makes finite element predictions of sheared hole expansion uncertain.[^R0055]

# Equations
- Pre-strain in the zone: $\bar{\varepsilon}_{pre} = \bar{\varepsilon}_m \exp(-k d)$[^R0509], where $\bar{\varepsilon}_m$ is the maximum pre-strain at the hole edge, $k$ is the scaling factor and $d$ is the distance from the hole edge.

# Practical guidance
- A beveled punch face improves zone characteristics by minimizing hardness increases in the zone, leading to better sheared edge expandability.[^R0510]

# Related concepts

- [hole expansion ratio](/formability_failure/hole-expansion-ratio.md)
- [hole expansion test of sheared edges](/testing_characterisation/hole-expansion-test-of-sheared-edges.md)
- [edge cracking](/formability_failure/edge-cracking.md)
- [advanced high strength steel](/hardening_microstructure/advanced-high-strength-steel.md)
- [cut edge](/formability_failure/cut-edge.md)
- [void nucleation](/formability_failure/void-nucleation.md)
- [edge stretchability](/formability_failure/edge-stretchability.md)
- [prestrain](/hardening_microstructure/prestrain.md)
- [hole edge quality](/quality_defects/hole-edge-quality.md)
- [punching](/tooling_equipment/punching.md)
- [edge quality](/quality_defects/edge-quality.md)
- [beveled punch](/quality_defects/beveled-punch.md)

[^R0055]: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings (2012), p. 121
[^R0449]: Shear Affected Zone (AHSS Application Guidelines) (2021), p. 1, 2
[^R0509]: Uncertainty quantification for conical hole expansion test of DP800 sheet metal (2024), p. 4, 7, 13
[^R0510]: Hole Expansion Testing (AHSS Guidelines) (2026), p. 3, 10
