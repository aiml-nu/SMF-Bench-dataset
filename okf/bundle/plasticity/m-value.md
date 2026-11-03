---
type: Property
title: m-value
description: The m value is the exponent in Hill's plane stress yield criterion that sets the shape of the yield locus in balanced biaxial tension.
tags:
- yield criterion
- hill criterion
- m value
- yield locus
- biaxial tension
- plane stress
sources:
- id: R0455
  resource: /references/R0455.md
  title: Friction and Lubrication in Sheet Metal Forming
- id: R0456
  resource: /references/R0456.md
  title: Drawbead Forces in Sheet Metal Forming
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The m value is the exponent in Hill's plane stress yield criterion that controls the shape of the yield locus in balanced biaxial tension. It is determined experimentally by comparing uniaxial and biaxial work-hardening curves, usually from the diaphragm (bulge) test. Hill's original criterion corresponds to m = 2.

# Key facts

### Range and effect on the yield locus
- For a convex yield locus m must be at least 2 (one source gives at least 1), and m less than 2 elongates the locus in the balanced biaxial direction; m equal to 2 gives Hill's original criterion. [^R0455][^R0456]
- The m value has its greatest effect on balanced biaxial tension. [^R0455]

### Reported values
- Steel with average r = 0.44: best correlation with biaxial tests at m = 1.5, whereas Hill's original m = 2 predicted the biaxial curve falling well below the uniaxial curves. [^R0455][^R0456]
- Soft aluminium with average r = 0.72 (one source gives 0.723): m = 1.8 gave the best correlation. [^R0455][^R0456]

### Determination
- The m value is most obviously found by comparing bulge test biaxial curves with simple tension results. [^R0455]
- It is determined by comparing uniaxial and balanced biaxial work-hardening curves, usually from the diaphragm (bulge) test. [^R0456]

# Equations
- Hill's plane stress yield criterion with exponent $m$, uniaxial yield stress $Y$ and strain ratio $r$: $\frac{|\sigma_1-\sigma_2|^m+|\sigma_1+\sigma_2|^m}{\ldots}$ (the exact form is not fully reproduced in the extracted source text). [^R0455]
- Polar stress in the diaphragm test from Hill's m-criterion: $\sigma_b = [2(1+r)]^{1/m}\,\bar{\sigma}/2$, where $\sigma_b$ is the polar stress, $r$ is the average r-value, $\bar{\sigma}$ is the average uniaxial stress, and $m$ is the new exponent. [^R0456]

# Practical guidance
- Choose m by fitting the biaxial (bulge) curve to uniaxial results; for the steel example (r = 0.44) m = 1.5 was appropriate rather than Hill's m = 2, and for soft aluminium (r about 0.72) m = 1.8 was appropriate. [^R0455][^R0456]

# Related concepts

- [r-value](/plasticity/r-value.md)
- [yield locus](/plasticity/yield-locus.md)
- [hydraulic bulge test](/testing_characterisation/hydraulic-bulge-test.md)
- [biaxial tension](/plasticity/biaxial-tension.md)

[^R0455]: Friction and Lubrication in Sheet Metal Forming (1978), p. 76, 78, 79, 86
[^R0456]: Drawbead Forces in Sheet Metal Forming (1978), p. 76, 78, 79, 86
