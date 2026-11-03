---
type: Operation
title: time step controls
description: Settings that let the automatic time stepping bisect or adjust the time step when contact status changes, improving convergence in nonlinear contact.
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

Settings that let the automatic time stepping bisect or adjust the time step when contact status changes, improving convergence in nonlinear contact.

# Key facts

- By default, contact status changes do not influence the automatic time step size, which is appropriate for most analyses because bisections caused by contact status changes can waste computing effort.[^R0073]
- Automatic Bisection reviews contact at the end of each substep for excessive penetration or significant status change and re-evaluates the substep with a smaller step if triggered.[^R0073]
- The Predict for Impact option adds prediction of the time increment needed to capture future contact status changes in transient dynamic impact analyses, at a possibly significant computational cost.[^R0073]

# Related concepts

- [frictional contact](/tribology/frictional-contact.md)
- [rigid body motion](/process_design_simulation/rigid-body-motion.md)

[^R0073]: ANSYS Mechanical Advanced Connections, Module 02: Interface Treatment (Release 17.0) (2016), p. 23, 24, 25
