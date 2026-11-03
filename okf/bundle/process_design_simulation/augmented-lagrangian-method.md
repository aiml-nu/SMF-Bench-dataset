---
type: Model
title: augmented lagrangian method
description: The augmented Lagrangian method is one of two contact enforcement algorithms, offering higher accuracy than the penalty method at greater computational cost and lower convergence stability.
tags:
- contact
- augmented lagrangian
- penalty method
- non-penetration
- convergence
- solid mechanics
aliases:
- augmented Lagrangian method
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
The augmented Lagrangian method is one of two contact algorithms available in the Solid Mechanics interface and is the default contact algorithm there [^R0077]. It enforces non-penetration with higher accuracy than the penalty method but at greater computational cost [^R0077]. It is used to enforce contact between boundaries in a well converged solution [^R0077].

# Key facts

### Accuracy and cost
- The method gives better accuracy than the penalty method [^R0077].
- It needs extra degrees of freedom and is less stable for convergence [^R0077].
- It requires at least one lumped step in the segregated solver per contact node [^R0077].

### Contact behavior
- A well converged solution ensures no penetration [^R0077].
- The contact pair is asymmetric: the destination boundary cannot penetrate the source, but the reverse is not enforced, so small node penetration into the source can remain [^R0077].

### Penalty factor
- The penalty factor is a numerical parameter in this method that affects convergence speed and stability, not the accuracy of the final solution [^R0077].

# Practical guidance
- Expect extra degrees of freedom and reduced convergence stability compared with the penalty method, and plan for the greater computational cost [^R0077].
- Include at least one lumped step in the segregated solver per contact node when using this method [^R0077].
- Tune the penalty factor for convergence speed and stability, since it does not change the accuracy of the final solution [^R0077].
- Check the source and destination roles of the contact pair, since penetration of the source by destination nodes is prevented but the reverse is not [^R0077].

# Related concepts

- [penalty method](/process_design_simulation/penalty-method.md)
- [contact](/tribology/contact.md)
- [penalty factor](/process_design_simulation/penalty-factor.md)
- [contact pressure](/tribology/contact-pressure.md)
- [contact analysis](/process_design_simulation/contact-analysis.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 21, 143, 144, 147, 154
