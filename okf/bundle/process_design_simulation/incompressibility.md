---
type: Equation
title: incompressibility
description: Constant-volume (incompressibility) constraint on plastic and viscous flow in sheet metal forming and how it is enforced numerically.
tags:
- incompressibility
- volume conservation
- locking
- finite elements
- viscoplasticity
- sheet metal forming
sources:
- id: R0551
  resource: /references/R0551.md
  title: 'Chapter 6: auxiliary equations contact friction and incompressibility - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
- id: R0582
  resource: /references/R0582.md
  title: 'Chapter 4: typical finite elements - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Incompressibility is the constant-density constraint on velocity for dense viscous or viscoplastic flow, under which plastic flow conserves volume. It is enforced through Lagrange multipliers, penalty methods, or mixed elements, and it is handled incrementally for transient processes. Because of this constraint, many elements lock or require special formulation.

# Key facts
- For steady-state viscoplastic flow the incompressibility condition is div(v)=0 and must be imposed as a constraint on the velocity field [^R0551].
- Linear triangles with constant pressure lock under incompressibility because the constraints are too many; bilinear quadrilaterals with constant pressure per element are acceptable in practice [^R0551].
- Incompressible plastic deformation makes triangles and bilinear elements prone to locking unless special formulations such as mini or bubble enrichment or reduced integration are used [^R0582].
- Explicit one-step time integration does not conserve volume exactly; in an upsetting example the surface error for n=1 was 25% and for n=10 about 4% [^R0551].
- Volume can be better conserved by enforcing the Jacobian condition det(F)=1 each increment, or by density control, which keeps the relative density at 1 with an approximate density update [^R0551].

# Equations
- $\mathrm{div}(v)=0$, the incompressibility condition for steady-state flow, where $v$ is the velocity field [^R0551].
- $\det\left(I+\Delta t\,\frac{\partial v^t}{\partial x^t}\right)-1=0$, the incremental volume conservation condition, where $\Delta t$ is the time step and $I$ is the identity tensor [^R0551].

# Practical guidance
- Use bilinear quadrilaterals with constant pressure per element rather than linear triangles with constant pressure to avoid locking [^R0551].
- Apply mini or bubble enrichment or reduced integration when using triangles or bilinear elements for incompressible plastic deformation [^R0582].
- Enforce det(F)=1 each increment or use density control to improve volume conservation in transient explicit runs [^R0551].

# Related concepts

- [mini-element](/process_design_simulation/mini-element.md)
- [lagrange multiplier method](/process_design_simulation/lagrange-multiplier-method.md)
- [penalty method](/process_design_simulation/penalty-method.md)
- [locking](/process_design_simulation/locking.md)
- [bubble element](/process_design_simulation/bubble-element.md)
- [reduced integration](/process_design_simulation/reduced-integration.md)

[^R0551]: Chapter 6: auxiliary equations contact friction and incompressibility - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 10, 11, 13, 16, 17, 18, 19
[^R0582]: Chapter 4: typical finite elements - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 2, 7
