---
type: Property
title: cut edge quality
description: Cut edge quality describes the smoothness, flatness, taper and fracture/work-hardening condition of a sheared or blanked edge, which governs edge ductility and the stretchability of formed parts, especially AHSS.
tags:
- edge quality
- blanking
- fine blanking
- AHSS
- edge fracture
- work hardening
sources:
- id: R0480
  resource: /references/R0480.md
  title: 'Fine-Edge Blanking (ASM Handbook Vol. 14B, Metalworking: Sheet Forming)'
- id: R0520
  resource: /references/R0520.md
  title: Cutting, Blanking, Shearing & Trimming (AHSS Guidelines)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Cut edge quality describes the condition of a sheared or blanked edge, including its smoothness, flatness, taper, burnish and fracture zones, and work-hardened layer. Mechanical cutting work hardens the edge and reduces its ductility, so edge condition controls how far a part can be stretched without cracking. For fine-blanked parts, edge quality is the main distinguishing feature and depends on clearance, lubrication and blanking force.

# Key facts

### Work hardening and ductility
- Any mechanical cutting operation such as blanking, piercing, shearing, slitting or trimming reduces edge ductility by creating a work-hardened zone with reduced n-value.[^R0520]
- The work-hardened zone can extend about one-half metal thickness from the cut edge, so edges can fail at strains below the forming limit curve, since FLCs reflect necking rather than edge cracking.[^R0520]
- Fine-blanked sheared edge hardness can rise up to two times the base material hardness due to work hardening.[^R0480]

### Burnish and fracture zones (AHSS)
- For AHSS, a uniform burnish zone with a uniform transition to a smooth fracture zone, without voids or secondary shear, is the ideal edge for resisting local edge fracture.[^R0520]
- Tight clearance causing secondary shear, large clearance causing burrs and voids, and a non-uniform burnish-to-fracture transition all create propagation sites for edge cracks.[^R0520]
- In a DP980 rocker panel case, slit edges with secondary shear and a thick, non-uniform burnish zone fractured in every blank, while edges with uniform transitions formed successfully.[^R0520]

### Fine-blanked edge geometry
- Fine-blanked edges can reach surface roughness Ra of about 0.63 to 2.5 micrometres.[^R0480]
- The taper of a fine-blanked edge is typically less than 1 degree, compared with up to 30 degrees for a conventionally stamped edge.[^R0480]
- Fine-blanked part flatness can reach 0.025 mm per 25 mm of part length.[^R0480]
- Die roll and burr are present in fine-blanked parts but to a lesser degree than in conventional blanking; die roll width is about 5 times its height as a rule of thumb.[^R0480]

# Practical guidance
- Select clearance so that secondary shear and large burrs/voids are avoided, and aim for a uniform burnish-to-fracture transition when forming AHSS.[^R0520]
- Control edge condition on AHSS parts because edge fracture can occur even when the forming limit curve indicates safe strain.

# Related concepts

- [die clearance](/tooling_equipment/punch-die-clearance.md)
- [lubrication](/tribology/lubrication.md)
- [blanking force](/process_design_simulation/blanking-force.md)
- [die roll and burr](/quality_defects/die-roll-and-burr.md)
- [burr height](/quality_defects/burr-height.md)
- [edge stretchability](/formability_failure/edge-stretchability.md)
- [hole expansion ratio](/formability_failure/hole-expansion-ratio.md)
- [n-value](/plasticity/n-value.md)
- [work hardening](/hardening_microstructure/work-hardening.md)
- [secondary shear](/quality_defects/secondary-shear.md)

[^R0480]: Fine-Edge Blanking (ASM Handbook Vol. 14B, Metalworking: Sheet Forming) (2006), p. 3, 4, 5
[^R0520]: Cutting, Blanking, Shearing & Trimming (AHSS Guidelines) (2026), p. 1, 2, 3, 4
