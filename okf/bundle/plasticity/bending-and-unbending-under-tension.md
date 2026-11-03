---
type: Process
title: bending and unbending under tension
description: Sheet dragged over a die radius under tension is bent and unbent, causing tension rises and thickness reductions at each bend, with friction between.
tags: []
sources:
- id: R0557
  resource: /references/R0557.md
  title: 10 Combined bending and tension of she - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Sheet dragged over a die radius under tension is bent and unbent, causing tension rises and thickness reductions at each bend, with friction between.

# Key facts

- At each bend or unbend the tension increases suddenly and the thickness decreases, reducing the load-carrying capacity of the side wall.[^R0557]
- Tension increase at a bend is inversely proportional to the bend ratio and increases with back tension.[^R0557]
- Thickness reduction at a bend increases linearly with tension and is greater for small bend ratios.[^R0557]
- Friction over the radius increases tension exponentially: TB = TA exp(mu pi/2) for a quarter wrap.[^R0557]

# Equations

- $\Delta T = \frac{1}{4\eta}\frac{T_y}{\rho/t}\left[1+\left(\frac{T}{T_y}\right)^2\right]$ — tension increment at a bend; eta efficiency factor (<1), rho/t bend ratio, T back tension, Ty yield tension[^R0557]
- $\frac{\Delta t}{t}=-\frac{1}{2(\rho/t)}\frac{T}{T_y}$ — relative thickness change at a bend, thinning with tension and small bend ratio[^R0557]
- $T_B = T_A \exp\left(\frac{\mu\pi}{2}\right)$ — tension after sliding over a quarter-circle radius with friction coefficient mu[^R0557]

# Related concepts

- [draw bead](/tooling_equipment/draw-bead.md)
- [friction](/tribology/friction.md)
- [strain hardening](/hardening_microstructure/strain-hardening.md)
- [thinning](/formability_failure/sheet-thinning.md)

[^R0557]: 10 Combined bending and tension of she - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 10, 11, 12, 13, 14, 16
