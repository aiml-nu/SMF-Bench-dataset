---
type: Test Method
title: notched tensile test
description: Tensile test on notched round bars used to produce multiaxial stress states, plane-strain data for the FLC, and validation of pressure-dependent plasticity models.
tags:
- notched tensile test
- multiaxial stress
- plane strain
- FLC
- notch geometry
- formability testing
sources:
- id: R0049
  resource: /references/R0049.md
  title: Some applications of Burzynski yield condition in metal plasticity
- id: R0293
  resource: /references/R0293.md
  title: Determination of Forming Limit Curves - Strain Path and Failure Analysis
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The notched tensile test uses tensile specimens with notches to create multiaxial stress states within the gauge region. It is used to validate pressure-dependent plasticity models. It also serves as an alternative to Nakajima tests for generating plane-strain data points for the forming limit curve (FLC) [^R0049][^R0293].

# Key facts

### Specimen geometry
- The notched 2024-T351 specimens had a nominal diameter of 12.7 mm and a neck diameter of 6.35 mm, a neck-to-nominal ratio of 0.5 [^R0049].
- The notches had a 45 degree flank angle and notch root radii of 0.127, 0.254 and 0.508 mm [^R0049].

### Role in FLC determination
- Notched tensile specimens are used in the alternative FLC method to provide the plane-strain support point [^R0293].

### Simulation setup
- Simulations used about 5700 axisymmetric 8-node reduced-integration elements with a refined mesh near the notch [^R0049].
- Symmetry was used to model a quarter of the specimen [^R0049].

# Practical guidance
- Use a refined mesh near the notch and symmetry to model a quarter of the specimen to reduce computational cost in axisymmetric simulations [^R0049].

# Related concepts

- [burzynski yield condition](/plasticity/burzynski-yield-condition.md)
- [strength differential effect](/plasticity/strength-differential-effect.md)
- [forming limit curve](/formability_failure/forming-limit-curve.md)
- [plane strain](/plasticity/plane-strain.md)

[^R0049]: Some applications of Burzynski yield condition in metal plasticity (2011), p. 4
[^R0293]: Determination of Forming Limit Curves - Strain Path and Failure Analysis (2022), p. 7
