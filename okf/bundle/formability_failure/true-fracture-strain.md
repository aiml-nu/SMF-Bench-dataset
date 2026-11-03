---
type: Property
title: true fracture strain
description: True fracture strain is the local ductility at fracture, computed from the change in cross-sectional area, and is less affected by specimen geometry than elongation.
tags:
- true fracture strain
- ductility
- tensile test
- hole expansion ratio
- formability
- sheet metal
sources:
- id: R0423
  resource: /references/R0423.md
  title: Tensile deformation behavior of aluminum alloys at warm forming temperatures
- id: R0510
  resource: /references/R0510.md
  title: Hole Expansion Testing (AHSS Guidelines)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
True fracture strain is a measure of local ductility at fracture, computed from the change in cross-sectional area of the specimen. It is less affected by specimen geometry than total elongation. It also shows a promising correlation with hole expansion ratio, unlike conventional tensile properties [^R0423][^R0510].

# Key facts

### Dependence on test conditions
- True fracture strain increases with temperature and decreases with strain rate, a trend similar to total elongation [^R0423].

### Geometry sensitivity
- True fracture strain is far less influenced by the non-standard short gauge specimen geometry than elongation, because it depends mainly on area change at fracture [^R0423].

### Correlation with formability
- Hole expansion ratio shows a promising correlation with true thinning strain at fracture [^R0510].
- Tensile yield strength, tensile strength, elongations, n-value, r-value and their ratios do not correlate suitably with hole expansion ratio [^R0510].

# Equations
- $\varepsilon_f=\ln\frac{A_0}{A_f}$, where $\varepsilon_f$ is the true fracture strain, $A_0$ is the initial cross-sectional area, and $A_f$ is the final cross-sectional area at fracture [^R0423].

# Practical guidance
- Use true fracture strain rather than elongation when specimen geometry is non-standard, since it is less affected by geometry [^R0423].

# Related concepts

- [total elongation](/formability_failure/total-elongation.md)
- [uniaxial tensile test](/testing_characterisation/uniaxial-tensile-test.md)
- [hole expansion ratio](/formability_failure/hole-expansion-ratio.md)

[^R0423]: Tensile deformation behavior of aluminum alloys at warm forming temperatures (2003), p. 7
[^R0510]: Hole Expansion Testing (AHSS Guidelines) (2026), p. 11
