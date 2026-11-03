---
type: Equation
title: archard wear law
description: Archard wear law is an empirical local wear model in which wear depth or volume rate scales with contact pressure and sliding distance or velocity through a wear coefficient.
tags:
- wear
- archard law
- contact pressure
- sliding
- wear coefficient
- tribology
sources:
- id: R0021
  resource: /references/R0021.md
  title: Slip and wear at a corner with Coulomb friction and an interfacial strength
- id: R0024
  resource: /references/R0024.md
  title: A variational method to wear with embedded roughness
- id: R0029
  resource: /references/R0029.md
  title: 'Interface modeling: friction and wear'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Archard's wear law is an empirical linear wear law stating that wear volume is proportional to normal load and sliding distance and inversely proportional to hardness. In the reviewed models it is applied locally, so wear depth or wear rate at a point or contact node scales with local contact pressure and sliding distance or velocity through a wear coefficient. It is the basis of the local wear simulations described in the notes.[^R0024][^R0029][^R0021]

# Key facts

### Formulation
- The classical form gives wear volume proportional to normal traction, a dimensionless wear coefficient and sliding distance, and inversely proportional to hardness.[^R0024]
- The proposed framework postulates a local (microscopic) Archard wear law with a local wear coefficient treated as a true material property.[^R0024]
- A common generalization assumes wear rate at a point is proportional to local contact pressure and relative sliding velocity.[^R0029]
- Wear increment is computed from a wear coefficient times the nodal pressure and nodal slip distance.[^R0021]
- In the MPJR model, the local wear depth rate is the local wear coefficient times normal contact pressure times the absolute sliding rate, applied pointwise at the microscale.[^R0024]
- The wear coefficient is contact-state dependent in one formulation.[^R0029]

### Wear coefficient
- The wear coefficient k_w has units of MPa^-1 in the reported simulations.[^R0024]
- The law assumes a constant wear coefficient, so material properties other than hardness (friction, sliding speed, lubrication) are neglected.[^R0024]
- Most wear simulations use this law with different wear coefficient values for different wear mechanisms.[^R0029]

### Context
- Archard's linear wear law is the most commonly used wear prediction.[^R0029]

# Equations
- Wear increment in nodal form: $w = A\,p\,\delta$, where $w$ is wear, $A$ is the wear coefficient, $p$ is nodal normal pressure and $\delta$ is nodal slip distance.[^R0021]
- Classical Archard volume form: $W = \frac{K P_n S}{H}$, where $W$ is wear volume, $K$ is the dimensionless wear coefficient, $P_n$ is normal traction, $S$ is sliding distance and $H$ is hardness.[^R0024]
- Dimensional wear depth: $w = k_w P_n S$, where $k_w$ is the dimensional wear coefficient, a material property.[^R0024]
- Local wear rate (MPJR): $\dot{w} = k_w P_n^- |\dot{g}_t|$, where $k_w$ is the wear coefficient, $P_n^-$ is compressive normal pressure and $\dot{g}_t$ is the tangential gap rate (sliding).[^R0024]
- Generalized local rate: $\frac{dh}{dt} = k\,p\,v$, where $h$ is wear depth at a point, $t$ is time, $k$ is the contact-state dependent wear coefficient, $p$ is local contact pressure and $v$ is relative sliding velocity.[^R0029]

# Practical guidance
- Use different wear coefficient values for different wear mechanisms.[^R0029]
- Be aware that the constant-coefficient assumption neglects friction, sliding speed and lubrication effects.[^R0024]

# Related concepts

- [wear coefficient](/tribology/wear-coefficient.md)
- [wear scar](/quality_defects/wear-scar.md)
- [fretting wear](/quality_defects/fretting-wear.md)
- [wear rate](/tribology/wear-rate.md)
- [adhesive wear](/tribology/adhesive-wear.md)
- [contact pressure](/tribology/contact-pressure.md)
- [sliding distance](/tribology/sliding-distance.md)
- [hardness](/testing_characterisation/hardness.md)
- [wear](/tribology/wear.md)
- [contact pressure distribution](/process_design_simulation/contact-pressure-distribution.md)
- [finite element method](/process_design_simulation/finite-element-method.md)

[^R0021]: Slip and wear at a corner with Coulomb friction and an interfacial strength (2015), p. 8, 9
[^R0024]: A variational method to wear with embedded roughness (2025), p. 3, 4, 5, 18, 19
[^R0029]: Interface modeling: friction and wear (2009), p. 26, 27
