---
type: Equation
title: coulomb friction law
description: Classical Coulomb friction law relates the friction force at a sliding contact to the normal force through a constant friction coefficient, independent of apparent contact area.
tags:
- friction
- coulomb
- contact mechanics
- sheet metal forming
- stick-slip
- friction coefficient
sources:
- id: R0023
  resource: /references/R0023.md
  title: 'Wear modeling and friction-induced noise: A review'
- id: R0073
  resource: /references/R0073.md
  title: 'ANSYS Mechanical Advanced Connections, Module 02: Interface Treatment (Release 17.0)'
- id: R0455
  resource: /references/R0455.md
  title: Friction and Lubrication in Sheet Metal Forming
- id: R0578
  resource: /references/R0578.md
  title: 'Chapter 11: sheetforming analysis - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The Coulomb friction law is a classical rule stating that the tangential friction force that can be sustained at a contact is proportional to the normal force, through a constant coefficient of friction. Sliding begins when the tangential force exceeds this threshold. The law is independent of apparent contact area and is valid over the pressure range where friction is insensitive to pressure [^R0023][^R0073][^R0455].

# Key facts

### Basic statement
- Friction force is directly proportional to normal force and independent of apparent contact area [^R0023].
- Friction stress is proportional to normal stress, except at very high pressure where real contact approaches apparent contact [^R0455].
- Sliding occurs only when the tangential force exceeds the static friction coefficient times the normal force [^R0073].
- A friction coefficient of 0.0 gives the same behaviour as frictionless contact [^R0073].

### Limitations
- Classical Coulomb friction does not capture presliding, velocity-dependent friction, frictional lag and stick-slip, so dynamic friction models were developed [^R0023].

### Experimental support
- Drawbead tests supported Coulomb's law: friction coefficients from two methods agreed reasonably well, and drawing load versus friction coefficient matched a Coulomb-based calculation. The author stated this only indicated the law applies [^R0455].

### Finite element implementation
- In the FE contact model, the external force combines normal and friction parts, with frictional force proportional to contact pressure times the friction coefficient [^R0578].
- A smoothed Coulomb law using a hyperbolic tangent of slip distance removes the discontinuous derivative at the stick-slip transition and improves numerical stability [^R0578].

# Equations
- Friction force: $F_f = \mu F_n$, where $F_f$ is the friction force, $\mu$ the coefficient of friction and $F_n$ the normal force [^R0023].
- Sliding threshold: $F_{tangential} > \mu F_{normal}$, where $\mu$ is the coefficient of static friction, $F_{normal}$ the contact normal force and $F_{tangential}$ the tangential force [^R0073].
- External contact force per node: $F_E = (n - \mu t)P$, where $n$ is the mesh normal, $t$ the tangent vector, $\mu$ the friction coefficient and $P$ the contact pressure [^R0578].
- Slip smoothing: $\phi(\delta u_t) = \tanh\left(\frac{3|\delta u_t|}{\delta}\right)$, where $\delta$ is a very small number (about 0.0001) controlling the transition width [^R0578].

# Practical guidance
- Smooth the Coulomb law in finite element models to avoid the stick-slip discontinuity and improve numerical stability [^R0578].

# Related concepts

- [coefficient of friction](/tribology/coefficient-of-friction.md)
- [stick-slip](/tribology/stick-slip.md)
- [frictional contact](/tribology/frictional-contact.md)
- [friction coefficient](/tribology/friction-coefficient.md)
- [friction](/tribology/friction.md)
- [contact algorithm](/process_design_simulation/contact-algorithm.md)

[^R0023]: Wear modeling and friction-induced noise: A review (2026), p. 2
[^R0073]: ANSYS Mechanical Advanced Connections, Module 02: Interface Treatment (Release 17.0) (2016), p. 30, 33
[^R0455]: Friction and Lubrication in Sheet Metal Forming (1978), p. 199, 203, 212
[^R0578]: Chapter 11: sheetforming analysis - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 21, 22
