---
type: Equation
title: archard wear equation
description: Archard's classical linear wear law relating wear volume to sliding distance, normal load and the hardness of the softer material, valid mainly for mild adhesive wear of metals.
tags:
- wear
- adhesive wear
- archard
- tribology
- hardness
- sliding wear
sources:
- id: R0022
  resource: /references/R0022.md
  title: Friction and Wear Interdisciplinary Workshop
- id: R0023
  resource: /references/R0023.md
  title: 'Wear modeling and friction-induced noise: A review'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Archard's linear wear equation states that wear volume is proportional to sliding distance and normal load and inversely proportional to the hardness of the softer contacting material. The proportionality constant must be found experimentally and cannot yet be derived from first principles [^R0022][^R0023]. The model is a linear wear law that is applicable only under limited conditions [^R0022][^R0023].

# Key facts

### Scope and limits
- The K-equation applies only in limited conditions such as mild adhesive wear, where wear particles do not act as abrasives [^R0022].
- It is useful for interpolation but not for predicting wear under new conditions or new material pairs, and it contains no chemical effects [^R0022].
- The model is mainly effective for metals and encounters difficulties with composites, polymers and advanced alloys [^R0023].
- The classical model assumes a linear load-wear relationship, which holds only within specific load ranges; at low or high loads the relationship becomes sublinear or superlinear [^R0023].

### Contact area
- For lightly loaded sliders, real contact area is proportional to load over hardness, so wear rate is independent of apparent contact area [^R0022].

### Friction extension
- A modified Archard form extends wear to include the coefficient of friction μ [^R0023].

# Equations
- Linear form with dimensionless wear constant: $\frac{V}{L}=K\frac{W}{3H}$, where $V$ is wear volume, $L$ is sliding distance, $W$ is load, $H$ is hardness of the softer material, and $K$ is a dimensionless wear constant interpreted as the probability that a contact forms a wear particle [^R0022].
- Real-area form: $\frac{V}{L}=K A_R$, where $V$ is wear volume, $L$ is sliding length, $K$ is a constant and $A_R$ is real contact area [^R0022].
- Classical Archard law: $V = k \cdot F_n \cdot S / H$, where $V$ is wear volume, $k$ is a dimensionless wear coefficient, $F_n$ is normal load, $S$ is sliding distance and $H$ is hardness of the softer material [^R0023].
- Modified form including friction: $w = k \cdot [F_n \cdot S \cdot (1+3\mu^2)^{0.5}]/H$, where $w$ is wear, $k$ is the wear coefficient, $\mu$ is the coefficient of friction and the other symbols are as above [^R0023].
- Note: the sources give the linear-form constant with a factor of 3 in the denominator ($3H$) in one equation and without it ($H$) in another; both are reported as given [^R0022][^R0023].

# Related concepts

- [hardness](/testing_characterisation/hardness.md)
- [wear rate](/tribology/wear-rate.md)
- [adhesive wear](/tribology/adhesive-wear.md)
- [lightly loaded slider](/tribology/lightly-loaded-slider.md)
- [wear coefficient](/tribology/wear-coefficient.md)

[^R0022]: Friction and Wear Interdisciplinary Workshop (1968), p. 14, 15, 37
[^R0023]: Wear modeling and friction-induced noise: A review (2026), p. 3, 4, 5
