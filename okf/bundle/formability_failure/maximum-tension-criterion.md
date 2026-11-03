---
type: Model
title: maximum tension criterion
description: 'Hill-type local necking criterion: necking begins when the major tension T1 = sigma1*t reaches a maximum under proportional loading.'
tags:
- necking
- forming limit
- maximum tension
- hill criterion
- strain ratio
- sheet metal
sources:
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
- id: R0562
  resource: /references/R0562.md
  title: 5 Load instability and tearing - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The maximum tension criterion is a local necking model in which necking starts when the major principal tension T1 = sigma1*t reaches a maximum under proportional (linear) loading. The condition is evaluated as a function of the strain ratio beta and, for a power law material, yields a limit-strain line in strain space. It is valid only for beta greater than minus 1.

# Key facts

### Validity
- The criterion is valid only for strain ratios beta greater than minus 1, because thinning is required for tension to reach a maximum; for beta less than minus 1 the sheet thickens and the condition does not apply [^R0412].

### Limit strains for a power law material
- Assuming a power law material, the necking strains satisfy epsilon_1* plus epsilon_2* equal to n, lying on a line of 45 degrees intercepting the minor axis at n [^R0412].
- The maximum tension line in strain space satisfies epsilon1 plus epsilon2 equal to n [^R0562].

### Agreement with experiment
- The maximum tension line agrees well with experimental necking strains for minor strain negative (second quadrant) [^R0562].
- In biaxial stretching with positive minor strain the experimental forming limit does not follow the maximum tension line, indicating stabilisation of necking [^R0562].

# Equations
- Condition for maximum major tension: $\frac{1}{\sigma_1}\frac{d\sigma_1}{d\epsilon_1}=1+\beta$, where $\sigma_1$ is the major principal stress, $\epsilon_1$ the major principal strain, and $\beta=\epsilon_2/\epsilon_1$ the strain ratio (minor to major strain increment) [^R0412][^R0562].
- Major and minor limit strains at maximum tension: $\epsilon_1^*=\frac{n}{1+\beta}$, $\epsilon_2^*=\frac{\beta n}{1+\beta}$, so $\epsilon_1^*+\epsilon_2^*=n$, where $n$ is the strain hardening exponent and $\beta$ the strain ratio [^R0412].

# Related concepts

- [forming limit curve](/formability_failure/forming-limit-curve.md)
- [maximum tension line](/formability_failure/maximum-tension-line.md)
- [strain ratio](/plasticity/strain-ratio.md)
- [strain hardening exponent](/hardening_microstructure/strain-hardening-exponent.md)
- [local necking](/formability_failure/local-necking.md)

[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 131, 132, 133
[^R0562]: 5 Load instability and tearing - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 8, 9, 10
