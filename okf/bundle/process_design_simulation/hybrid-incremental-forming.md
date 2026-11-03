---
type: Process
title: hybrid incremental forming
description: Hybrid incremental forming combines incremental sheet forming with another process (stretch forming, hydraulic support, or electromagnetic discharges) to reduce processing time and sheet thinning.
tags:
- incremental forming
- hybrid process
- sheet thinning
- stretch forming
- hydroforming
- electromagnetic forming
sources:
- id: R0405
  resource: /references/R0405.md
  title: Handbook of Flexible and Smart Sheet Forming Techniques (ed. Ajay et al.)
- id: R0428
  resource: /references/R0428.md
  title: High-Velocity Metal Forming
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Hybrid incremental forming (HISF) modifies single-point incremental sheet forming (SPIF) by combining it with another forming action. The notes describe three variants: SPIF combined with stretch forming, SPIF with pressurised hydraulic fluid or a partial/full die replacing the solid backing, and a series of small electromagnetic discharges applied between punch advances. The main aims are shorter processing time and reduced sheet thinning.

# Key facts

### Combination with stretch forming
- Hybrid ISF combines SPIF with stretch forming; SPIF time scales with covered surface area while stretch forming time scales with part height, so the combination shortens processing time for large shallow parts [^R0405]
- A hybrid stretch and single-point ISF process reduced processing time and improved geometrical accuracy and wall thickness compared with SPIF [^R0405]
- The combination is described as giving uniform thickness with less thinning [^R0405]

### Hydraulic support and thinning
- HISF is proposed to address sheet thinning, which is a crucial issue in ISF [^R0405]
- In single point hydroforming, pressurised hydraulic fluid supports the side of the sheet opposite the single moving tool instead of a solid backing tool [^R0405]

### Electromagnetic discharges
- In the reported tests, draw depth increased by 44% (from 4.4 to 6.35 cm) using a series of small discharges, without reliance on lubricants [^R0428]
- Each discharge produces tensile strain across the part surface, and the reduced punch force after each cycle delays tearing [^R0428]

# Practical guidance
- Hybrid stretch plus single-point ISF is suggested for large shallow parts, where it reduces processing time relative to SPIF [^R0405]

# Related concepts

- [thinning](/formability_failure/sheet-thinning.md)
- [single point incremental forming](/process_design_simulation/single-point-incremental-forming.md)
- [stretch forming](/plasticity/stretch-forming.md)
- [incremental sheet forming](/process_design_simulation/incremental-sheet-forming.md)
- [two point incremental forming](/process_design_simulation/two-point-incremental-forming.md)
- [formability](/formability_failure/formability.md)
- [electromagnetic forming coil](/tooling_equipment/electromagnetic-forming-coil.md)
- [draw depth](/formability_failure/draw-depth.md)

[^R0405]: Handbook of Flexible and Smart Sheet Forming Techniques (ed. Ajay et al.) (2023), p. 28, 39, 264
[^R0428]: High-Velocity Metal Forming (2006), p. 12
