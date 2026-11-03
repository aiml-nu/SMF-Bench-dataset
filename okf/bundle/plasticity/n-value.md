---
type: Property
title: n-value
description: The strain-hardening exponent (n-value), measured in tensile tests, that characterises work hardening and sheet formability, notably stretchability and instability strain.
tags:
- n-value
- strain hardening
- formability
- tensile test
- instability
- edge stretchability
sources:
- id: R0416
  resource: /references/R0416.md
  title: 'Superior light metals by texture engineering: Optimized aluminum and magnesium alloys for automotive applications'
- id: R0455
  resource: /references/R0455.md
  title: Friction and Lubrication in Sheet Metal Forming
- id: R0456
  resource: /references/R0456.md
  title: Drawbead Forces in Sheet Metal Forming
- id: R0520
  resource: /references/R0520.md
  title: Cutting, Blanking, Shearing & Trimming (AHSS Guidelines)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The n-value is the strain-hardening exponent describing the work-hardening behaviour of sheet metal. It is measurable in simple tensile tests and is used to characterise formability. It strongly influences the polar thickness strain at instability and is used to predict instability strain in stretching.

# Key facts

### Instability and theory
- Theoretical polar thickness strains at instability for isotropic sheet were plotted against the strain hardening exponent n, over the range 0.0 to 0.5 [^R0455][^R0456].
- The theoretical instability strains of Wang and Shammamy appear to overestimate the actual instability strain achieved in practice [^R0455].

### Material dependence
- For titanium 115, the n-value in simple tension varied strongly with orientation, but balanced biaxial prediction still correlated reasonably [^R0456].

### Edge effects
- Mechanical shearing cold works the steel and reduces the work hardening exponent, leading to less edge stretchability [^R0520].
- Each mechanical cutting process generates a zone of high work hardening and reduced n-value near the cut edge [^R0520].

### Formability measures
- Formability of sheet is often expressed by the strain-hardening n-value together with the anisotropy r-value, both measurable in simple tensile tests [^R0416].

# Practical guidance
- Expect reduced stretchability at sheared edges, since the cold-worked zone has a lower n-value [^R0520].

# Related concepts

- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [work hardening](/hardening_microstructure/work-hardening.md)
- [r-value](/plasticity/r-value.md)
- [instability strain](/formability_failure/instability-strain.md)
- [limit strain](/formability_failure/limit-strain.md)
- [cut edge quality](/quality_defects/cut-edge-quality.md)
- [edge stretchability](/formability_failure/edge-stretchability.md)

[^R0416]: Superior light metals by texture engineering: Optimized aluminum and magnesium alloys for automotive applications (2013), p. 16
[^R0455]: Friction and Lubrication in Sheet Metal Forming (1978), p. 63, 72
[^R0456]: Drawbead Forces in Sheet Metal Forming (1978), p. 72, 75
[^R0520]: Cutting, Blanking, Shearing & Trimming (AHSS Guidelines) (2026), p. 1, 13
