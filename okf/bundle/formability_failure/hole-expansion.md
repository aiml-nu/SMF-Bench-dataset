---
type: Operation
title: hole expansion
description: Stretching a pre-punched hole outward over a domed or conical tool, where tension is zero at the hole edge and rises with radius.
tags:
- hole expansion
- stretching
- conical punch
- membrane tension
- aluminium
- forming limit
sources:
- id: R0486
  resource: /references/R0486.md
  title: 'Aluminium Automotive Manual - Manufacturing: 3 Forming'
- id: R0564
  resource: /references/R0564.md
  title: 7 Simplified analysis of circular shel - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
- id: R0576
  resource: /references/R0576.md
  title: Solutions to exercises - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Hole expansion is the enlargement of a pre-punched or central hole by stretching the sheet around the hole edge with a domed or conical punch. The meridional tension is zero at the hole edge, producing uniaxial hoop tension there, and the tension increases outward toward the outer radius. The membrane tension distribution follows from equilibrium of the stretched annulus.

# Key facts
- At the edge of the hole the meridional tension is zero, giving uniaxial hoop tension, and meridional tension grows towards the outer edge [^R0564].
- With zero meridional tension at the hole radius r_i, the tension distribution is T_phi = T(1 - r_i/r), so the meridional tension reaches T at the outer edge for large r [^R0564].
- Equilibrium in hole expansion gives circumferential tension T_phi = T(1 - r_i/r); requiring a 2T/3 ratio gives r0/ri equal to 3 [^R0576].
- For high hole expansion ratios in aluminium, a conical punch similar to the JFS standard is recommended [^R0486].
- Hole enlargement with high expansion ratios in aluminium is achieved using a conical punch [^R0486].

# Equations
- $T_\phi = T\left(1 - \frac{r_i}{r}\right)$, where $T_\phi$ is the meridional (circumferential) membrane tension in hole expansion [^R0564][^R0576], $T$ is the effective tension, $r_i$ is the hole radius, and $r$ is the current radius.
- $r_0/r_i = 3$ corresponds to the condition $T_\phi = 2T/3$, where $r_0$ is the outer radius of the stretched zone [^R0576].

# Practical guidance
- For high hole expansion ratios in aluminium, use a conical punch similar to the JFS standard [^R0486].

# Related concepts

- [stretch flanging](/formability_failure/stretch-flanging.md)
- [effective tension](/plasticity/effective-tension.md)
- [axisymmetric shell](/process_design_simulation/axisymmetric-shell.md)
- [membrane tension in deep drawing](/process_design_simulation/membrane-tension-in-deep-drawing.md)

[^R0486]: Aluminium Automotive Manual - Manufacturing: 3 Forming (2002), p. 12
[^R0564]: 7 Simplified analysis of circular shel - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 5, 6
[^R0576]: Solutions to exercises - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 17
