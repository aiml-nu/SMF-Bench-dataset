---
type: Operation
title: nodal contact algorithm
description: Methods that impose contact conditions at mesh nodes, either by projecting nodes onto the tool surface, reducing the time step, or iterating the velocity.
tags: []
sources:
- id: R0551
  resource: /references/R0551.md
  title: 'Chapter 6: auxiliary equations contact friction and incompressibility - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Methods that impose contact conditions at mesh nodes, either by projecting nodes onto the tool surface, reducing the time step, or iterating the velocity.

# Key facts

- Simple projection of the predicted nodal position onto the tool surface is cheap but violates the mechanical equations and can cause volume conservation errors when many contact events occur.[^R0551]
- Reducing the time increment so that a node exactly reaches the tool surface is more accurate; the smallest such increment is used so only one node contacts per step.[^R0551]
- An iterative implicit scheme modifies the velocity at each iteration so the updated nodal position lies on the tool surface, applying the tangential-plane condition.[^R0551]

# Equations

- $g(X^t + \Delta t^* V^t, t+\Delta t^*)=0$ — Time increment reduced so that the node reaches the tool surface exactly; g is the tool surface function.[^R0551]

# Related concepts

- [contact condition](/tribology/contact-condition.md)
- [time step](/process_design_simulation/time-step.md)

[^R0551]: Chapter 6: auxiliary equations contact friction and incompressibility - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 5, 6
