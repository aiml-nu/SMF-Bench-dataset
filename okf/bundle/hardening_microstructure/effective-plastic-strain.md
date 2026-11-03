---
type: Property
title: effective plastic strain
description: Scalar measure of accumulated inelastic deformation, defined from the plastic strain rate tensor and used for failure assessment and die-design constraints.
tags:
- effective plastic strain
- plasticity
- strain measure
- failure
- forming limit
- die design
sources:
- id: R0077
  resource: /references/R0077.md
  title: Structural Mechanics Module User's Guide
- id: R0153
  resource: /references/R0153.md
  title: Die shape design optimization of sheet metal stamping process using meshfree method
- id: R0303
  resource: /references/R0303.md
  title: Path independent forming limits in strain and stress spaces
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Effective plastic strain is a scalar measure of inelastic deformation, obtained from the plastic strain rate tensor and integrated over time. It is used as a measure of accumulated plastic deformation to assess failure risk and as a constraint in die design. [^R0077][^R0153]

# Key facts
### Definition and relations
- The effective plastic strain rate is the square root of two-thirds times the double contraction of the plastic strain rate tensor with itself. [^R0077]
- The volumetric plastic strain rate is the trace of the plastic strain rate and is nonzero only when the plastic potential depends on the first stress invariant. [^R0077]
- Effective plastic strain is not directly linked to the principal strain components, but is uniquely linked to the stress state through the yield function and stress-strain relation, so it behaves as a stress metric. [^R0303]

### Use in forming assessment
- Effective plastic strain scales with the magnitude of strain, so safety margins near the necking limit are easier to visualize than in the stress forming limit diagram. [^R0303]
- Effective plastic strain at integration zones was used as a performance measure and as a constraint; the constraint limit was about 0.13 in the example. [^R0153]

# Equations
- $\dot{\varepsilon}^{pe}=\sqrt{\tfrac{2}{3}\dot{\varepsilon}^p:\dot{\varepsilon}^p}$, where $\dot{\varepsilon}^{pe}$ is the effective plastic strain rate and $\dot{\varepsilon}^p$ is the plastic strain rate tensor. [^R0077]
- $\bar{\varepsilon}_p=\int_0^t \dot{\bar{\varepsilon}}_p\,dt$, where $\bar{\varepsilon}_p$ is the effective plastic strain, $\dot{\bar{\varepsilon}}_p$ its rate, and $t$ time. [^R0303]

# Practical guidance
- Use effective plastic strain as a constraint in die design, with a limit of about 0.13 in the reported example. [^R0153]

# Related concepts

- [von mises yield criterion](/plasticity/von-mises-yield-criterion.md)
- [necking](/formability_failure/necking.md)
- [design sensitivity analysis](/process_design_simulation/design-sensitivity-analysis.md)
- [polar effective plastic strain diagram](/formability_failure/polar-effective-plastic-strain-diagram.md)
- [stress-based forming limit curve](/formability_failure/stress-based-forming-limit-curve.md)
- [hardening law](/hardening_microstructure/hardening-law.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 283
[^R0153]: Die shape design optimization of sheet metal stamping process using meshfree method (2001), p. 16, 18
[^R0303]: Path independent forming limits in strain and stress spaces (2012), p. 3, 5, 8, 9
