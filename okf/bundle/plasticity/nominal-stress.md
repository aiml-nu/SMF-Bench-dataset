---
type: Property
title: nominal stress
description: Nominal (engineering) stress is the applied force divided by the original, undeformed cross-sectional area, the standard output of a tensile test.
tags:
- stress
- tensile test
- engineering stress
- nominal stress
- strain
- constitutive
sources:
- id: R0334
  resource: /references/R0334.md
  title: Necking and Fracture during Tensile Testing
- id: R0336
  resource: /references/R0336.md
  title: Analysis of necking based on a one-dimensional model
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Nominal (engineering) stress is the applied force divided by the original, undeformed cross-sectional area. It is the usual quantity reported by a tensile test. Under simple traction it equals the derivative of energy density with respect to stretch.

# Key facts
- Standard tensile stress-strain curves report nominal (engineering) values based on original area and original gauge length. [^R0334]
- Nominal strain is the change in length divided by the original length, and it differs significantly from true strain beyond a few percent. [^R0334]
- Under uniform stretch, true (Cauchy) stress equals lambda times nominal stress for plane strain, and lambda squared times nominal stress for axisymmetric bars. [^R0336]
- Under simple traction, nominal stress is the derivative of energy density with respect to stretch. [^R0336]

# Equations
- Plane strain relation between true and nominal stress: $\sigma = \lambda\, n$, where $\sigma$ is true stress, $\lambda$ is stretch, and $n$ is nominal stress. [^R0336]

# Practical guidance
- Nominal stress and strain are the values to use when comparing with standard tensile test curves, since those curves are reported on the original area and gauge length. [^R0334]

# Related concepts

- [necking](/formability_failure/necking.md)
- [true stress](/plasticity/true-stress.md)
- [ultimate tensile stress](/formability_failure/ultimate-tensile-stress.md)
- [considere criterion](/formability_failure/considere-criterion.md)

[^R0334]: Necking and Fracture during Tensile Testing (2020), p. 3
[^R0336]: Analysis of necking based on a one-dimensional model (2016), p. 3, 6
