---
type: Model
title: penalty method
description: Penalty method enforces contact or incompressibility by adding a large stiffness-based penalty term to the functional or stiffness matrix.
tags:
- penalty method
- contact mechanics
- penalty factor
- conditioning
- volumetric locking
- sheet metal forming
sources:
- id: R0024
  resource: /references/R0024.md
  title: A variational method to wear with embedded roughness
- id: R0077
  resource: /references/R0077.md
  title: Structural Mechanics Module User's Guide
- id: R0551
  resource: /references/R0551.md
  title: 'Chapter 6: auxiliary equations contact friction and incompressibility - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
- id: R0578
  resource: /references/R0578.md
  title: 'Chapter 11: sheetforming analysis - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The penalty method is a numerical technique that enforces unilateral contact or incompressibility by adding a large penalty term to the functional. For contact, it acts as a stiff spring that carries load only in compression between the contacting boundaries, with stiffness proportional to gap penetration. It is one of two contact enforcement algorithms in the Solid Mechanics interface [^R0077][^R0077]. It allows velocity-only formulations at the cost of conditioning [^R0551].

# Key facts

### Robustness and use cases
- The penalty method is simple and robust and needs no special solver, which makes multiphysics and time-dependent contact setups easier [^R0077].
- It is required when modeling adhesion and is usually the better choice in time-dependent contact models [^R0077].

### Accuracy and conditioning
- A higher penalty factor reduces unphysical penetration but can worsen the conditioning of the stiffness matrix [^R0077].
- The penalty method uses fewer degrees of freedom than mixed methods but yields badly conditioned linear systems, so iterative solvers cannot be used [^R0551].
- Gap elements and penalty function methods introduce unknown parameters affecting accuracy, and can be tuned for stability or accuracy but not reliably both [^R0578].

### Penalty factor values
- By default the penalty factor is based on the equivalent Young's modulus of the destination-side material; for linear elastic isotropic materials this equals the actual Young's modulus [^R0077].
- The penalty parameter used for the substrate simulations was 1e6 N/mm^3 [^R0024].
- For incompressibility with a Norton-Hoff material, a reasonable practical range for the penalty factor is 10^5 K to 10^7 K [^R0551].

### Contact and incompressibility formulation
- For contact, a penalty term proportional to the square of the penetration displacement is added to the functional only for nodes that may contact the tool, approximating the constraint [^R0551].
- For incompressibility, a penalty factor kappa times the squared divergence is added; a large kappa gives nearly incompressible flow [^R0551].
- The penalty method needs reduced integration of the penalty term (e.g. one integration point for bilinear quadrilaterals) to avoid volumetric locking [^R0551].

# Equations
- Incompressibility penalty contribution: $\int_\Omega \kappa\,\mathrm{div}(v)\,\mathrm{div}(v^*)\,dV$, where $\kappa$ is the penalty factor, $v$ is the velocity, $v^*$ is a virtual velocity, and $\Omega$ is the domain [^R0551].

# Practical guidance
- Choose the penalty factor to balance penetration against conditioning; a higher factor reduces penetration but worsens conditioning [^R0077].
- Use reduced integration for the penalty term to avoid volumetric locking [^R0551].
- Use the penalty method for adhesion and time-dependent contact models [^R0077].

# Related concepts

- [contact pressure](/tribology/contact-pressure.md)
- [augmented lagrangian method](/process_design_simulation/augmented-lagrangian-method.md)
- [contact](/tribology/contact.md)
- [penalty factor](/process_design_simulation/penalty-factor.md)
- [contact analysis](/process_design_simulation/contact-analysis.md)
- [incompressibility](/process_design_simulation/incompressibility.md)
- [contact condition](/tribology/contact-condition.md)
- [locking](/process_design_simulation/locking.md)
- [contact algorithm](/process_design_simulation/contact-algorithm.md)
- [dynamic explicit finite element analysis](/process_design_simulation/dynamic-explicit-finite-element-analysis.md)

[^R0024]: A variational method to wear with embedded roughness (2025), p. 6, 9
[^R0077]: Structural Mechanics Module User's Guide (2017), p. 21, 144, 147, 152
[^R0551]: Chapter 6: auxiliary equations contact friction and incompressibility - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 6, 13, 14
[^R0578]: Chapter 11: sheetforming analysis - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 20
