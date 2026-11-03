---
type: Operation
title: contact surface offset
description: Mathematical shift of the contact surface inside the contact elements to close or open a small gap or to model an interference, without changing the mesh or geometry.
tags: []
sources:
- id: R0073
  resource: /references/R0073.md
  title: 'ANSYS Mechanical Advanced Connections, Module 02: Interface Treatment (Release 17.0)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Mathematical shift of the contact surface inside the contact elements to close or open a small gap or to model an interference, without changing the mesh or geometry.

# Key facts

- The offset is a mathematical adjustment internal to the contact elements; the mesh and geometry are not altered, but the offset adds an effective rigid region at the interface.[^R0073]
- The Add Offset option takes a positive value to close a gap or model interference and a negative value to open a gap; Adjust to Touch computes the offset needed to make the contact just touching, but only works if the gap lies within the pinball region.[^R0073]
- Ramped Add Offset spreads the interference linearly over all substeps of the load step, which helps convergence for difficult interference problems; No Ramping applies it all in the first substep.[^R0073]
- The technique is intended only where the adjustment is small enough to have a negligible effect on the results of interest.[^R0073]

# Related concepts

- [rigid body motion](/process_design_simulation/rigid-body-motion.md)
- [contact stabilization damping](/process_design_simulation/contact-stabilization-damping.md)

[^R0073]: ANSYS Mechanical Advanced Connections, Module 02: Interface Treatment (Release 17.0) (2016), p. 6, 7, 8
