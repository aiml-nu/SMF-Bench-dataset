---
type: Process
title: redrawing
description: Redrawing is a second or repeated drawing of a cup to a smaller diameter or greater depth, with forward and reverse variants that differ in bend operations and punch force.
tags:
- redrawing
- cup drawing
- deep drawing
- reverse redrawing
- punch force
- bending
sources:
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
- id: R0565
  resource: /references/R0565.md
  title: 8 Cylindrical deep drawing - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Redrawing is the repeated drawing of a cup to a smaller diameter, or to a larger depth, than a single draw can achieve. It is used when a single draw gives a height-to-diameter ratio of only about one or less. Forward and reverse redrawing differ in the number of bend and unbend operations, and therefore in the punch force.[^R0565][^R0412]

# Key facts

### Purpose and limits
- Redrawing makes cups deeper than the height-to-diameter ratio of about one achieved in a single draw.[^R0565]
- Cups with height-to-diameter ratio below 1 from one stage require redrawing to reach deeper cups.[^R0412]

### Forward redrawing
- Forward redrawing needs two bends and two unbends.[^R0412]
- In forward redrawing, force grows with larger reduction and with smaller bend ratio rho/t.[^R0565]

### Reverse redrawing
- Reverse redrawing (cup turned inside out) has one bend and one unbend, so its punch force is lower than forward redrawing.[^R0565][^R0412]
- Its bending term is about half that of forward redrawing.[^R0565]
- Reverse redrawing is advantageous when the radius change is large compared with wall thickness. For small differences the die radius ratio is small and bending load rises.[^R0565]

### Source discrepancy
- The forward redrawing force formula in [^R0412] is recorded in a different and incomplete form (it contains an unfinished term), while [^R0565] gives a closed form. The two sources are not reconciled in the notes.[^R0412][^R0565]

# Equations
- Forward redrawing force (closed form): $F = 2\pi r_2 t\sigma_f\left(\ln\frac{r_1}{r_2} + \frac{t}{\rho}\right)$, where $F$ is punch force, $r_1$ initial cup radius, $r_2$ redrawn radius, $t$ wall thickness, $\sigma_f$ flow stress, and $\rho$ die radius.[^R0565]
- Reverse redrawing force: $F = 2\pi r_2 t\sigma_f\left(\ln\frac{r_1}{r_2} + \frac{t}{2\rho}\right)$, with the same symbols. The bending term is halved relative to forward redrawing.[^R0565]
- Forward redrawing force as given in [^R0412]: $F = 2\pi r_2 \sigma_f t \ln\left(\frac{r_1}{r_2}\right) + \text{bending and unbending term}$, where $r_1, r_2$ are successive cup radii, $\sigma_f$ flow stress, $t$ thickness, and $\rho$ die corner radius. The bending term is incomplete in the source notes.[^R0412]

# Practical guidance
- Choose reverse redrawing when the radius change is large compared with wall thickness, since it lowers the punch force.[^R0565][^R0412]
- For small radius changes, avoid reverse redrawing, because the die radius ratio becomes small and bending load rises.[^R0565]

# Related concepts

- [bend ratio](/springback_residual/bend-radius-to-thickness-ratio.md)
- [deep drawing](/process_design_simulation/deep-drawing.md)
- [punch force](/process_design_simulation/punch-force.md)
- [cup height](/formability_failure/cup-height.md)
- [ironing](/plasticity/wall-ironing.md)

[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 239, 241, 242, 243
[^R0565]: 8 Cylindrical deep drawing - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 7, 8, 9
