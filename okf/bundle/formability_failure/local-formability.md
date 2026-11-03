---
type: Property
title: local formability
description: Resistance of sheet metal to out-of-plane fracture under concentrated deformation at features such as stretch flanges, extruded holes and tight bends.
tags:
- formability
- fracture
- stretch flange
- edge stress
- sheet metal
- forming limit
sources:
- id: R0448
  resource: /references/R0448.md
  title: Global vs Local Formability (AHSS Application Guidelines)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Local formability describes the resistance of sheet metal to fracture out of plane under concentrated deformation at features such as stretch flanges, extruded holes and tight bends. Failures occur without observable thinning or necking and are not predicted by forming limit curves or maximum thinning criteria alone. The governing limit is the ultimate fracture limit, which lies above the necking limit.

# Key facts

### Failure character
- Local formability failures are fractures that occur without observable thinning or necking, triggered by concentrated deformation at stretch flanges, extruded holes or bends with radii too small for the grade [^R0448]
- Local formability failures occur without a localized neck, which is their characteristic trait [^R0448]
- Forming simulation using only the forming limit curve or maximum thinning as failure criterion cannot predict local formability failures [^R0448]

### Governing limit
- Local formability is governed by the ultimate fracture limit, which is higher than the necking limit [^R0448]
- The ultimate fracture limit is more often the limiting criterion in higher strength steels because the gap to the necking limit is smaller [^R0448]

### Influencing factors
- Local formability is reduced by edge stresses and cut-edge conditions from blanking and slitting, including trim steel clearance, shear angle, tool sharpness, rolling direction and part design [^R0448]
- A reduced hardness difference between microstructural phases tends to improve local formability [^R0448]
- Some grades are better at global formability, some at local formability, and some are balanced at the same tensile strength [^R0448]

# Practical guidance
- Do not rely on forming limit curve or maximum thinning criteria alone when assessing features with concentrated deformation, since they cannot predict local formability failures [^R0448]
- Control cut-edge conditions from blanking and slitting (trim steel clearance, shear angle, tool sharpness, rolling direction, part design) because they reduce local formability [^R0448]
- Select grades with a suitable balance of global and local formability for the application, since grades differ in which property they favour at the same tensile strength [^R0448]

# Related concepts

- [fracture limit curve](/formability_failure/fracture-limit-curve.md)
- [sheared edge expandability](/formability_failure/sheared-edge-expandability.md)
- [edge fracture](/quality_defects/edge-fracture.md)
- [advanced high strength steel](/hardening_microstructure/advanced-high-strength-steel.md)
- [global formability](/formability_failure/global-formability.md)

[^R0448]: Global vs Local Formability (AHSS Application Guidelines) (2021), p. 1, 2, 4
