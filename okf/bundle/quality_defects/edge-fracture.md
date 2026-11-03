---
type: Defect
title: edge fracture
description: Fracture that starts at a cut, punched or trimmed sheet edge and propagates into the formed part, typically driven by local formability and edge damage.
tags:
- edge fracture
- stretch flanging
- hole expansion
- trimming
- dp steel
- formability
sources:
- id: R0289
  resource: /references/R0289.md
  title: Deformation mode and strain path dependence of martensite phase transformation in a medium manganese TRIP steel
- id: R0297
  resource: /references/R0297.md
  title: Nonlinear Strain Paths (A/SP 061, Project LM064)
- id: R0448
  resource: /references/R0448.md
  title: Global vs Local Formability (AHSS Application Guidelines)
- id: R0454
  resource: /references/R0454.md
  title: Tooling and Die Wear (AHSS Application Guidelines)
- id: R0509
  resource: /references/R0509.md
  title: Uncertainty quantification for conical hole expansion test of DP800 sheet metal
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Edge fracture is cracking that initiates at punched, milled, water jet cut or otherwise trimmed sheet edges and can propagate into the formed part. It is generally treated as a local formability failure, often without thinning or necking [^R0297][^R0448]. The fracture is governed by the trimming process and the resulting reduced edge formability [^R0509]. Edge damage may also alter local martensite transformation during stamping [^R0289].

# Key facts

### Occurrence and mechanism
- Edge fracture is a failure in which splits start from an edge and propagate inside the formed part during sheet metal forming [^R0509].
- A DP980 rocker panel showed edge fractures in embossments along the part edge with no necking, a classic local formability failure [^R0448].
- Hole edge pre-damage from punching in the shear affected zone is the dominant driver of hole expansion variation in one study [^R0509].

### Trimming and edge quality
- Edge fracture was studied for DP780 with punched (three clearances), milled and water jet cut trim edges using hole expansion and central hole specimen tension tests [^R0297].
- Burr and non-uniform cut edges from a worn, chipped tool caused edge fractures in DP590 parts during forming and flanging [^R0454].

### Stretch flanging and material
- Stretch flanging a cut edge significantly increases edge fracture risk in DP steel, which work hardens more than HSLA [^R0454].
- Splitting of a cut edge during stretch flanging is worsened by work hardening in DP steels and poor blank edge quality [^R0454].

### Modelling
- Trimming damage was modelled with solid-element simulation, and subsequent edge formability with shell-element simulation [^R0297].

### Open questions
- The effect of edge fracture and hole punching on martensite transformation in T-shape stamping is recommended for future study, with RAVF measured before and after hole creation [^R0289].

# Practical guidance
- Process and die solutions differ depending on whether the root cause is global or local formability, so the fracture zone must be examined [^R0448].
- A metal gainer in the draw die limits flanging to bending and straightening, reducing edge fracture risk when stretch flanging DP steel [^R0454].

# Related concepts

- [hole expansion test](/testing_characterisation/hole-expansion-test.md)
- [retained austenite](/hardening_microstructure/retained-austenite.md)
- [strain induced martensite transformation](/hardening_microstructure/strain-induced-martensite-transformation.md)
- [local formability](/formability_failure/local-formability.md)
- [sheared edge expandability](/formability_failure/sheared-edge-expandability.md)
- [blanking](/tooling_equipment/blanking.md)
- [die clearance](/tooling_equipment/punch-die-clearance.md)
- [work hardening](/hardening_microstructure/work-hardening.md)
- [chipping](/tooling_equipment/chipping.md)
- [shear affected zone](/formability_failure/shear-affected-zone.md)
- [hole edge quality](/quality_defects/hole-edge-quality.md)

[^R0289]: Deformation mode and strain path dependence of martensite phase transformation in a medium manganese TRIP steel (2018), p. 12
[^R0297]: Nonlinear Strain Paths (A/SP 061, Project LM064) (2012), p. 9, 16
[^R0448]: Global vs Local Formability (AHSS Application Guidelines) (2021), p. 2
[^R0454]: Tooling and Die Wear (AHSS Application Guidelines) (), p. 7, 8
[^R0509]: Uncertainty quantification for conical hole expansion test of DP800 sheet metal (2024), p. 1, 12
