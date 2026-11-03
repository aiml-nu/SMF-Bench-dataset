---
type: Property
title: overbending factor
description: The multiplier applied to the intended deviation or springback to over-compensate tool geometry, whose required value varies across a product.
tags:
- overbending
- springback
- tool compensation
- stretch bending
- sheet metal forming
- compensation factor
sources:
- id: R0085
  resource: /references/R0085.md
  title: 'Numerical Product Design: Springback Prediction, Compensation and Optimization'
- id: R0091
  resource: /references/R0091.md
  title: The development of a finite elements based springback compensation tool for sheet metal products
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The overbending factor is a multiplier on the springback or intended deviation, used to over-compensate tool geometry. The notes describe it as a factor whose optimal value varies over a product. It depends strongly on product geometry, material and forming process. [^R0085][^R0091]

# Key facts
### Dependence on load and curvature
- In a stretch-bending model, the optimal compensation factor is larger than 1.0 when tensile force is low, with elastic and plastic bands both present. It is about 1.0 when the bar is fully plastic. [^R0085]
- A larger target radius relative to thickness gives a smaller compensation factor. [^R0085]
- In an industrial part, the local overbending factor varied strongly over the product, and shallowly curved areas needed a much lower factor. [^R0085]

### Dependence on product and process
- The overbending factor depends strongly on product geometry, material and forming process. [^R0091]

### Reported values
- A factor of 250% was used in the case study. This is larger than the 130% industry rule of thumb cited in the same source. [^R0091]

# Practical guidance
- The overbending factor must be found for each product, because it depends on product geometry, material and forming process. [^R0091]

# Related concepts

- [springback compensation](/springback_residual/springback-compensation.md)
- [displacement adjustment method](/springback_residual/displacement-adjustment-method.md)
- [surface controlled overbending](/springback_residual/surface-controlled-overbending.md)

[^R0085]: Numerical Product Design: Springback Prediction, Compensation and Optimization (2008), p. 7, 8
[^R0091]: The development of a finite elements based springback compensation tool for sheet metal products (2005), p. 10, 14
