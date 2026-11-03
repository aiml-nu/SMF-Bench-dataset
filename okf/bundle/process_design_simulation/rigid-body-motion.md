---
type: Defect
title: rigid body motion
description: Unrestrained movement of a body at the start of a static analysis, caused by poorly established initial contact, which makes the stiffness matrix singular and stops the solver.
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

Unrestrained movement of a body at the start of a static analysis, caused by poorly established initial contact, which makes the stiffness matrix singular and stops the solver.

# Key facts

- Rigid body motion at the start of a static analysis can occur when initial contact conditions are not well established, making the system stiffness matrix singular and causing the static solver to fail.[^R0073]
- With nonlinear contact (frictional, rough or frictionless), an initial gap is not automatically ignored, unlike linear bonded or no-separation contact where a large enough pinball radius can ignore it.[^R0073]

# Related concepts

- [contact surface offset](/process_design_simulation/contact-surface-offset.md)
- [contact stabilization damping](/process_design_simulation/contact-stabilization-damping.md)
- [frictional contact](/tribology/frictional-contact.md)

[^R0073]: ANSYS Mechanical Advanced Connections, Module 02: Interface Treatment (Release 17.0) (2016), p. 3, 4
