---
type: Operation
title: contact stabilization damping
description: Viscous damping traction added between contact surfaces to stabilise open contact with penetration, aiding convergence at the cost of artificial energy.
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

Viscous damping traction added between contact surfaces to stabilise open contact with penetration, aiding convergence at the cost of artificial energy.

# Key facts

- It applies a viscous damping traction opposing the relative pseudo-velocities of the two surfaces in the normal and tangential directions; the default normal scaling factor is 1.0 and the default tangential factor is 0.001.[^R0073]
- It is inactive by default and activates automatically only when the contact is open across the whole pair yet geometric penetration is detected at a contact node, which can happen on curved surfaces with tight clearance and a coarse mesh.[^R0073]
- It introduces artificial energy into the model, which can improve convergence but reduce accuracy if too large, so the stabilization energy should be compared with strain energy during validation.[^R0073]
- Compared with Adjust to Touch, it captures localized stress around a pin in a hole with initial clearance more accurately but can be harder to converge.[^R0073]

# Related concepts

- [rigid body motion](/process_design_simulation/rigid-body-motion.md)
- [contact surface offset](/process_design_simulation/contact-surface-offset.md)
- [frictional contact](/tribology/frictional-contact.md)

[^R0073]: ANSYS Mechanical Advanced Connections, Module 02: Interface Treatment (Release 17.0) (2016), p. 9, 10, 12, 13, 14
