---
type: Operation
title: prescribed displacement
description: A boundary condition that imposes a chosen displacement or rotation component on a geometric entity while leaving other directions free.
tags:
- boundary condition
- displacement
- constraint
- dynamics
- rotation
- fixed support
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
A prescribed displacement is the most basic constraint, specifying displacement or rotation components on a geometric entity. It fixes the chosen component while leaving other degrees of freedom free. In dynamics it is preferred over prescribed velocity or acceleration because those add computational cost. [^R0077]

# Key facts

### Formulation and cost
- Prescribed velocity or acceleration in the frequency domain is equivalent to a prescribed displacement: $u_p = v_p/(i\omega)$ or $u_p = -a_p/\omega^2$. [^R0077]
- In time-dependent analysis, prescribing velocity or acceleration requires an extra ODE and extra cost, so a prescribed displacement should be used whenever the displacement history is known. [^R0077]
- Complicated measured velocity histories can be prescribed as a displacement by integrating the data over time. [^R0077]

### Directional behaviour
- Prescribing a displacement in one direction leaves the solid free to deform in the other directions. [^R0077]
- A prescribed displacement of zero in all directions is equivalent to a fixed constraint. [^R0077]
- Zero displacements in all directions equal pinned, and zero rotations in all directions equal no rotation. [^R0077]
- Zero displacements and rotations in all directions equal a fixed constraint. [^R0077]

### Rotations
- Prescribed rotations can be specified by free, rotation, or normal vector options. [^R0077]
- Under small strains, individual rotation components can be freed. [^R0077]

### Interaction with other constraints and coordinate systems
- Prescribed velocities and accelerations override other constraints on the same selection and must not use coordinate systems whose directions change with time. [^R0077]
- When individual dependent variables are selected for reaction terms, constraint forces act on global-axis degrees of freedom, so using a local coordinate system gives inconsistent results. [^R0077]

# Equations
- $u_p(t) = u_0(t_0) + \int_{t_0}^{t} v_p(\tau)\,d\tau$ gives the time-domain prescribed displacement from a prescribed velocity, where $u_p$ is the prescribed displacement, $u_0$ the initial displacement, $v_p$ the prescribed velocity, $t_0$ the initial time and $\tau$ the integration variable. [^R0077]
- $u_p = -\frac{a_p}{\omega^2}$ gives the frequency-domain displacement amplitude from a prescribed acceleration amplitude $a_p$ at angular frequency $\omega$. [^R0077]

# Practical guidance
- Use a prescribed displacement rather than a prescribed velocity or acceleration whenever the displacement history is known, to avoid the extra ODE and computational cost. [^R0077]
- Do not prescribe velocities or accelerations in coordinate systems whose directions change with time. [^R0077]
- Avoid local coordinate systems when reaction forces are requested for individual dependent variables, since results become inconsistent. [^R0077]

# Related concepts

- [fixed constraint](/process_design_simulation/fixed-constraint.md)
- [rigid connector](/process_design_simulation/rigid-connector.md)
- [rigid body mode](/process_design_simulation/rigid-body-mode.md)
- [free boundary condition](/process_design_simulation/free-boundary-condition.md)
- [rigid domain](/process_design_simulation/rigid-domain.md)
- [pinned constraint](/process_design_simulation/pinned-constraint.md)
- [symmetry condition](/process_design_simulation/symmetry-boundary-condition.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 80, 81, 510, 513, 515, 631, 632, 633
