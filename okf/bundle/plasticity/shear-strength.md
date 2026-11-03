---
type: Property
title: shear strength
description: Shear strength is the stress at which sheet metal fractures in shear, and it sets the force needed for shearing, blanking and piercing.
tags:
- shear strength
- blanking
- piercing
- material property
- rivet
- tonnage
sources:
- id: R0192
  resource: /references/R0192.md
  title: 'Chapter 4: Aircraft Metal Structural Repair (Aviation Maintenance Technician Handbook - Airframe)'
- id: R0403
  resource: /references/R0403.md
  title: 'Metal Forming Processes: Fundamentals (Z. Huda)'
- id: R0410
  resource: /references/R0410.md
  title: 'Principles of Shearing, Blanking, and Piercing (ASM Handbook Vol. 14B, Metalworking: Sheet Forming)'
- id: R0483
  resource: /references/R0483.md
  title: Press Tonnage Predictions (AHSS Application Guidelines)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Shear strength is the stress at which a material fractures in shear, and it is the material resistance to sliding of one layer over another. It is used to compute shearing, blanking and piercing (trim and pierce) forces. It governs failure of rivets and bolts in sheet metal joints.[^R0192][^R0403][^R0410]

# Key facts

### General behaviour
- Shear strength of a material is usually equal to or less than its tensile or compressive strength.[^R0192]
- If a rivet in shear fails, the joined parts are pushed sideways, so shear stress is chiefly a concern for rivet and bolt applications.[^R0192]
- Shear strength is not a fixed fraction of tensile strength and should be measured per grade.[^R0410][^R0483]
- A typical estimate is 60% of tensile strength, but the actual ratio varies with steel grade and microstructure.[^R0483]

### Example values
- Cold-rolled mild steel has a shear strength of 315 MPa in blanking examples.[^R0403]
- Annealed C20 steel is listed at 294 MPa and un-annealed C20 at 390 MPa.[^R0403]
- Aluminum 6061-T6 has a chart multiplier of 0.58, so its shear strength is 58 percent of mild steel.[^R0410]

### Measurement and tabulation
- Shear strength is tabulated relative to mild steel through a chart multiplier used in blanking and punching force calculations.[^R0410]
- If shear strength is unknown, it can be determined by punching a hole on a hydraulic press and measuring the force.[^R0410]

# Equations
- Shearing force scales with shear strength $\tau$, cut length $L$ and thickness $t$: $F \approx \tau \cdot L \cdot t$, where $F$ is force, $\tau$ is shear strength, $L$ is cut length and $t$ is sheet thickness.[^R0403]

# Practical guidance
- Measure shear strength per grade rather than assuming a fixed fraction of tensile strength.[^R0410][^R0483]
- When shear strength is unknown, determine it by punching a hole on a hydraulic press and measuring the force.[^R0410]
- Use the chart multiplier relative to mild steel to scale tonnage for other materials.[^R0410]

# Related concepts

- [tensile strength](/plasticity/tensile-strength.md)
- [shearing force](/tooling_equipment/shearing-force.md)
- [bearing stress](/plasticity/bearing-stress.md)
- [shearing](/tooling_equipment/shearing.md)
- [trim tonnage](/process_design_simulation/trim-tonnage.md)
- [AHSS](/hardening_microstructure/ahss.md)

[^R0192]: Chapter 4: Aircraft Metal Structural Repair (Aviation Maintenance Technician Handbook - Airframe) (), p. 3
[^R0403]: Metal Forming Processes: Fundamentals (Z. Huda) (2024), p. 202, 204, 205
[^R0410]: Principles of Shearing, Blanking, and Piercing (ASM Handbook Vol. 14B, Metalworking: Sheet Forming) (2006), p. 3
[^R0483]: Press Tonnage Predictions (AHSS Application Guidelines) (2021), p. 2, 3
