---
type: Equation
title: sine law of thickness
description: Approximate rule relating post-forming wall thickness in incremental sheet forming (SPIF) to initial thickness and wall angle, valid only up to a limit.
tags:
- sine law
- incremental forming
- spif
- wall thickness
- wall angle
- thinning
aliases:
- sine law thickness
sources:
- id: R0405
  resource: /references/R0405.md
  title: Handbook of Flexible and Smart Sheet Forming Techniques (ed. Ajay et al.)
- id: R0447
  resource: /references/R0447.md
  title: 'Single point incremental forming: state-of-the-art and prospects'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The sine law of thickness is an approximate rule for estimating the wall thickness of a sheet after incremental forming from the initial thickness and the wall angle. It is applied in single-step single point incremental forming (SPIF). The rule holds only up to a limit, and it predicts that thinning concentrates at steep walls.

# Key facts

### Validity and deviation
- The thickness distribution follows the sine law only up to a point. Early in forming, the final thickness exceeds the sine-law value, and later it falls below it [^R0405].

### Wall angle and thinning location
- Steep walls cause thinning at the edges or at the start of forming, while shallow walls thin toward the end of forming [^R0405].
- For single-step SPIF, high wall angles thin the material extremely, while low wall angles leave thicker regions [^R0447].

### Source of the approximation
- For single-step SPIF, the final thickness can be approximated by the sine law of Jeswiet et al. [^R0447].

### Disagreement on angle convention
- The two sources write the sine law differently. One gives $t_1 = t_0 \sin\alpha$ [^R0405]. The other gives $t_f = t_0 \sin(90^\circ - \alpha)$, with the angle measured from horizontal [^R0447]. These are equivalent only if the wall angle is defined differently in each. The second form is an assumed reconstruction, since the source text does not write it out [^R0447].

# Equations
- $t_1 = t_0 \sin\alpha$, where $t_1$ is the wall thickness after forming, $t_0$ is the initial sheet thickness, and $\alpha$ is the wall angle [^R0405].
- $t_f = t_0 \sin(90^\circ - \alpha)$, where $t_f$ is the approximate final thickness after single-step forming, $t_0$ is the initial thickness, and $\alpha$ is the wall angle measured from horizontal. This is an assumed reconstruction [^R0447].

# Practical guidance
- Multistage forming with an increasing wall angle reduces the concentration of thinning at steep walls [^R0405].

# Related concepts

- [thickness distribution](/quality_defects/thickness-distribution.md)
- [wall angle](/formability_failure/wall-angle.md)
- [formability](/formability_failure/formability.md)
- [maximum forming angle](/formability_failure/maximum-forming-angle.md)
- [multi-stage forming](/process_design_simulation/multi-stage-forming.md)
- [work plane orientation](/process_design_simulation/work-plane-orientation.md)

[^R0405]: Handbook of Flexible and Smart Sheet Forming Techniques (ed. Ajay et al.) (2023), p. 61
[^R0447]: Single point incremental forming: state-of-the-art and prospects (2018), p. 10, 11
