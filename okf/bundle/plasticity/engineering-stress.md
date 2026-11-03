---
type: Property
title: engineering stress
description: Engineering stress is the applied load divided by the original (initial) cross-sectional area of a test piece.
tags:
- stress
- tensile test
- engineering stress
- true stress
- necking
- strength
sources:
- id: R0124
  resource: /references/R0124.md
  title: 'Plane Stress vs Plane Strain: What They Are & When to Use'
- id: R0128
  resource: /references/R0128.md
  title: 'Mechanical Performance: States of Stress (Unit 4)'
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
- id: R0504
  resource: /references/R0504.md
  title: 'ISO 6892-1:2019 Metallic materials — Tensile testing — Part 1: Method of test at room temperature'
- id: R0556
  resource: /references/R0556.md
  title: 1 Material properties - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Engineering stress is the applied load divided by the original cross-sectional area of the specimen. It is simple to compute and is sufficient for small strains in the linear elastic range. Because the area is held constant at its initial value, it does not account for area change during straining. All stress values in ISO 6892-1 are engineering stress.[^R0124][^R0128][^R0504]

# Key facts

### Definition and use
- Engineering stress is computed as load divided by the original cross-sectional area, sigma_eng = F/A_0.[^R0124][^R0128]
- Because it is simpler to compute, it is often used in initial design.[^R0124]
- For the EDDQ sheet tensile test, engineering stress is computed from load divided by the initial cross-sectional area (0.8 mm times 12.5 mm).[^R0412]

### Behaviour during necking and large deformation
- Engineering stress becomes less accurate at large deformation and necking.[^R0124]
- In a tensile test, engineering stress decreases after necking because the calculation keeps the constant original area.[^R0124]
- Engineering stress underestimates the true stress during a tensile test because the cross-sectional area shrinks as the strip extends.[^R0556]

### Tensile strength
- Tensile strength is the maximum engineering stress, i.e. maximum load divided by initial area.[^R0556][^R0556]
- Tensile strength is not the true stress at maximum load.[^R0556]

# Equations
- $\sigma_{eng} = \frac{F}{A_0}$: engineering stress, where $F$ is the applied load and $A_0$ is the original cross-sectional area.[^R0124]
- $\sigma_E = P/A_0$: engineering stress, where $P$ is the applied load and $A_0$ the original cross-sectional area.[^R0128]
- $\sigma_{eng.} = P/A_0$ with $A_0 = w_0 t_0$: load $P$ divided by initial cross-sectional area (width times thickness).[^R0556]
- $R = F/S_0$: $R$ is engineering stress, $F$ the force at a given moment, $S_0$ the original cross-sectional area.[^R0504]
- $\varepsilon_{eng} = \Delta L/L_0$: engineering strain, where $\Delta L$ is change in length and $L_0$ the original length.[^R0124]
- $TS = P_{max}/A_0$: tensile strength, where $P_{max}$ is the maximum load and $A_0$ the initial area.[^R0556]

# Practical guidance
- Engineering stress is suitable for initial design calculations.[^R0124]
- Do not rely on engineering stress for large deformation or necking analysis, where it becomes less accurate.[^R0124]

# Related concepts

- [true stress](/plasticity/true-stress.md)
- [engineering strain](/plasticity/engineering-strain.md)
- [tensile test](/testing_characterisation/tensile-test.md)
- [tensile strength](/plasticity/tensile-strength.md)
- [true strain](/plasticity/true-strain.md)
- [necking](/formability_failure/necking.md)
- [yield strength](/plasticity/yield-strength.md)

[^R0124]: Plane Stress vs Plane Strain: What They Are & When to Use (2025), p. 7, 8
[^R0128]: Mechanical Performance: States of Stress (Unit 4) (), p. 9
[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 34
[^R0504]: ISO 6892-1:2019 Metallic materials — Tensile testing — Part 1: Method of test at room temperature (2019), p. 5
[^R0556]: 1 Material properties - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 3, 8
