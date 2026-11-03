---
type: Phenomenon
title: friction in contact
description: Friction in contact is the tangential resistance between contacting surfaces, producing sticking or sliding states and a history-dependent tangential force.
tags:
- friction
- contact mechanics
- sticking
- sliding
- incremental solution
- tangential force
sources:
- id: R0077
  resource: /references/R0077.md
  title: Structural Mechanics Module User's Guide
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Friction in contact is the tangential resistance between contacting surfaces. With friction included, the relative tangential displacement in a contact can be in one of two states, sticking or sliding, and the tangential force vector becomes an additional force variable [^R0077]. Because the friction force evolution depends on history, contact problems with friction must be solved incrementally [^R0077].

# Key facts

### States and forces
- Relative tangential displacement in contact is either sticking or sliding [^R0077].
- The tangential force vector is an additional force variable when friction is included [^R0077].
- The friction force evolution depends on history, so friction problems must be solved incrementally [^R0077].

### Why friction is often ignored
- Friction is often ignored because normal forces dominate the force distribution [^R0077].
- Friction coefficients are hard to obtain [^R0077].
- Friction can vary strongly unless assembly is well controlled [^R0077].

### When friction cannot be avoided
- Friction cannot be avoided when a significant part of the load is carried by shear in the contact boundaries [^R0077].
- Friction cannot be avoided when frictional dissipation matters in dynamics or as a thermal heat source [^R0077].

### Computational cost
- Adding friction often greatly increases computation time or causes convergence problems [^R0077].

# Practical guidance
- A good practice is to first solve the contact problem without friction [^R0077].
- Include friction only when shear load transfer or frictional dissipation is significant, since friction adds cost and convergence risk [^R0077][^R0077].

# Related concepts

- [contact analysis](/process_design_simulation/contact-analysis.md)
- [contact pressure](/tribology/contact-pressure.md)
- [augmented lagrangian method](/process_design_simulation/augmented-lagrangian-method.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 141, 142, 143, 154, 155
