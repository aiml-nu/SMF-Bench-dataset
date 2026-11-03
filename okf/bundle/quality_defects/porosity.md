---
type: Property
title: porosity
description: Porosity is the volume fraction of voids in a ductile metal, used as a damage measure in ductile fracture models.
tags:
- porosity
- ductile fracture
- void growth
- damage
- sheet metal
- voids
sources:
- id: R0039
  resource: /references/R0039.md
  title: Approximate yield criteria for anisotropic metals with prolate or oblate voids
- id: R0407
  resource: /references/R0407.md
  title: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic)
- id: R0443
  resource: /references/R0443.md
  title: Formability and Damage in Electromagnetically Formed AA5754 and AA6111
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Porosity is the volume fraction of voids in a material, defined as void volume divided by unit cell volume. It lowers the macroscopic yield stress and drives void growth and damage in ductile fracture models. Porosity can also be measured as an area fraction of voids on metallographic sections as a measure of damage.

# Key facts

### Definition and model
- Porosity f is defined as the void volume divided by the unit cell volume [^R0407]
- In the cell model, porosity is the ratio of cavity volume to cell volume, f = a1 b1^2/(a2 b2^2); the study uses f = 0.1 in its comparisons [^R0039]
- Unlike porosity f, the geometry parameter g has a non-zero limit when the void flattens into an elliptic crack [^R0407]

### Measured area porosity
- As-received AA5754 had 0.010% area porosity and AA6111 had 0.013% area porosity [^R0443]
- Highest damage in formed parts was 0.32% area porosity in the AA6111 saw tooth fracture, versus 0.065% in the tip fracture [^R0443]

# Equations
- Porosity in the cell model: $f = \frac{a_1 b_1^2}{a_2 b_2^2}$, where $a_1, b_1$ are the cavity semi-axes and $a_2, b_2$ are the cell semi-axes [^R0039]
- Porosity definition: $f = V_{\text{void}} / V_{\text{cell}}$, the void volume divided by the unit cell volume [^R0407]

# Related concepts

- [gurson model](/formability_failure/gurson-model.md)
- [void shape effect](/plasticity/void-shape-effect.md)
- [void growth and coalescence](/formability_failure/void-growth-and-coalescence.md)
- [metallographic analysis](/testing_characterisation/metallographic-analysis.md)

[^R0039]: Approximate yield criteria for anisotropic metals with prolate or oblate voids (2006), p. 3, 8
[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 166
[^R0443]: Formability and Damage in Electromagnetically Formed AA5754 and AA6111 (2004), p. 7
