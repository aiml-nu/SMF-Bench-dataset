---
type: Operation
title: contact analysis
description: Computational procedure for modelling contact between bodies using augmented Lagrangian or penalty formulations, including source/destination setup, meshing, constraints and solver practice.
tags:
- contact
- penalty method
- augmented lagrangian
- friction
- solver setup
- meshing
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
Contact analysis solves the contact state and contact forces between bodies by modelling contact between boundaries. The analysis involves setting up source and destination boundary pairs and choosing mesh and solver settings. Contact is modelled with either an augmented Lagrangian or a penalty algorithm, with optional friction and adhesion. The problem is normally solved incrementally.

# Key facts

### Pair setup and meshing
- For a contact pair, the destination boundary should be meshed at least two times finer than the source boundary, because coarse destination meshes can cause nonphysical contact pressure oscillations [^R0077]. Source: [^R0077]
- Make the source boundary the stiffer side in the normal direction, especially when the stiffness difference exceeds about ten times; a rigid part should be the source [^R0077].
- When parts have similar stiffness, make the concave boundary the source and the convex boundary the destination [^R0077].

### Constraints and solution strategy
- Bodies must be sufficiently constrained, because unconstrained rigid body motion makes the solver fail; prescribed displacements are usually preferable to prescribed forces for stability [^R0077].
- Contact problems are almost always solved incrementally, using a parametric or time-dependent solver with gradually increasing load or displacement [^R0077].
- Contact degrees of freedom should be scaled manually to values representative of the expected contact pressure and friction forces, because automatic scaling is unreliable when they are zero over parts of the simulation [^R0077].
- Adding a contact node makes all study steps geometrically nonlinear, and direct linear solvers are preferred when problem size allows [^R0077].

### Algorithms
- Two algorithms are available: augmented Lagrangian, which solves displacements and contact variables in a segregated way with an extra iteration level, and penalty, which uses a stiff spring and needs no extra degrees of freedom [^R0077].
- In the penalty method the normal contact pressure is proportional to the penetration gap, with a default of no contact pressure until some overclosure exists [^R0077].
- Contact always uses the geometric nonlinearity assumption, so contact pressure and friction represent normal and tangential nominal traction [^R0077].

### Friction
- Coulomb friction uses a frictional coefficient that decays from static to dynamic value with slip velocity via an exponential decay coefficient [^R0077].

# Equations
- Friction coefficient: $\mu = \mu_d + (\mu_s - \mu_d)\exp(-\alpha_{dcf} v_s)$ if dynamic friction, otherwise $\mu = \mu_s$, where $\mu_s$ is the static coefficient, $\mu_d$ the dynamic coefficient, $v_s$ the slip velocity and $\alpha_{dcf}$ the decay coefficient [^R0077].
- Penalty normal contact pressure: $T_n = -p_n d_g + p_0$ if $d_g < p_0/p_n$, else $T_n = 0$, where $T_n$ is the normal contact pressure, $p_n$ the penalty factor, $d_g$ the effective gap and $p_0$ the pressure at zero gap [^R0077].

# Practical guidance
- Mesh the destination boundary at least two times finer than the source boundary [^R0077].
- Choose the stiffer or rigid part as source; for similar stiffness, use concave as source and convex as destination [^R0077].
- Constrain bodies fully and prefer prescribed displacements over prescribed forces [^R0077].
- Solve incrementally and scale contact degrees of freedom manually [^R0077].
- Use direct linear solvers when problem size allows [^R0077].

# Related concepts

- [contact pressure](/tribology/contact-pressure.md)
- [friction in contact](/tribology/friction-in-contact.md)
- [penalty method](/process_design_simulation/penalty-method.md)
- [augmented lagrangian method](/process_design_simulation/augmented-lagrangian-method.md)
- [geometric nonlinearity](/process_design_simulation/geometric-nonlinearity.md)
- [friction](/tribology/friction.md)
- [adhesion](/tribology/adhesion.md)
- [thin elastic layer](/process_design_simulation/thin-elastic-layer.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 142, 144, 145, 146, 153, 154, 392, 393, 396, 397
