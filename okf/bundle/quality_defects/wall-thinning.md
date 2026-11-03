---
type: Defect
title: wall thinning
description: Reduction of sheet thickness in the walls of formed parts, which limits steep-wall formability in incremental forming and arises from bending and unbending under tension in deep drawing.
tags:
- wall thinning
- incremental forming
- sheet thickness
- formability
- deep drawing
- bending under tension
sources:
- id: R0492
  resource: /references/R0492.md
  title: Asymmetric Single Point Incremental Forming of Sheet Metal
- id: R0494
  resource: /references/R0494.md
  title: 'The technology of Incremental Sheet Forming: A brief review of the history'
- id: R0565
  resource: /references/R0565.md
  title: 8 Cylindrical deep drawing - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Wall thinning is the reduction of sheet thickness in the walls of formed parts. In incremental sheet forming it is a characteristic band at high draw angles that limits steep-wall formability and precedes failure. In deep drawing of cups it arises from bending and unbending under tension over die and punch corners.

# Key facts

### Incremental forming
- Nonuniform wall thinning has been observed; for 30 and 70 degree cones in AA 3003-0 of 1.21 mm initial thickness, the sheet thins to about 1.00 mm and stays there over most of the cone wall [^R0492]
- Thinning is dramatic at high draw angles and is a precursor to failure just after the maximum draw angle; the thinning band is a property of the process rather than the geometry [^R0492]
- Wall thickness reduces considerably in incremental sheet forming; the thinning is a normal feature of the process [^R0494]
- Systematic thinning can make dimensional errors of the same order as the tolerances [^R0492]
- Allowing the flange edge to move inwards (stretch-drawing a rough shape before incremental finishing) was patented to overcome the thinning and improve steep walls [^R0494]
- A counter punch moving synchronously with the forming punch allows material to be drawn inwards, so the wall has less thinning and is claimed to be wrinkle free [^R0494]

### Bending under tension in drawing
- Thickness reduction at each bend or unbend under tension depends on the tension ratio T/T_y and the bend ratio rho/t, with small bend ratios giving larger thinning [^R0565]
- The thinnest region of a drawn cup is near the base at the punch corner radius [^R0565]

# Equations
- Thickness change at a bend or unbend under tension: $\frac{\Delta t}{t}=-\frac{1}{2(\rho/t)}\,\frac{T}{T_y}$, where $\Delta t$ is thickness change, $t$ is sheet thickness, $\rho$ is die radius, $T$ is wall tension, and $T_y$ is the tension to yield the sheet [^R0565]

# Practical guidance
- Toolpaths should compensate for expected thinning on the convex or concave face [^R0492]
- Multi-pass preforming can reduce the thinning band [^R0492]

# Related concepts

- [sine law](/plasticity/sine-law.md)
- [maximum draw angle](/formability_failure/maximum-draw-angle.md)
- [multi pass asymmetric single point incremental forming](/process_design_simulation/multi-pass-asymmetric-single-point-incremental-forming.md)
- [incremental sheet forming](/process_design_simulation/incremental-sheet-forming.md)
- [stretch forming](/plasticity/stretch-forming.md)
- [formability](/formability_failure/formability.md)
- [bend ratio](/springback_residual/bend-radius-to-thickness-ratio.md)
- [limiting drawing ratio](/formability_failure/limiting-drawing-ratio.md)
- [cup height](/formability_failure/cup-height.md)

[^R0492]: Asymmetric Single Point Incremental Forming of Sheet Metal (2005), p. 13, 19
[^R0494]: The technology of Incremental Sheet Forming: A brief review of the history (2010), p. 3, 7, 10, 12
[^R0565]: 8 Cylindrical deep drawing - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 6, 7
