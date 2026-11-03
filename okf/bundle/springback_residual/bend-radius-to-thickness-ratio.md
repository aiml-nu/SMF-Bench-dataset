---
type: Property
title: bend ratio
description: Ratio of bend (tool or mid-plane) radius to sheet thickness, R/t, which governs strain level, springback, thinning, contact pressure and drawing limits.
tags:
- sheet metal
- bending
- springback
- bend ratio
- thinning
- forming severity
aliases:
- bend radius to thickness ratio
sources:
- id: R0068
  resource: /references/R0068.md
  title: Springback
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
- id: R0463
  resource: /references/R0463.md
  title: Contact pressure evolution and its relation to wear in sheet metal forming
- id: R0563
  resource: /references/R0563.md
  title: 6 Bending of sheet - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
- id: R0565
  resource: /references/R0565.md
  title: 8 Cylindrical deep drawing - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The bend radius to thickness ratio compares the radius of curvature of the tool or blank mid-plane to the sheet thickness. It indicates how severe the bend is and which simplifying assumptions are valid. Typical automotive press forming lies between 5 and 25 [^R0068]. The ratio is defined in several slightly different ways across sources, as die or punch corner radius, mid-plane radius, or radius of curvature, divided by thickness [^R0463][^R0563][^R0412].

# Key facts

### Assumptions and stress state
- Typical R/t ratios for automotive press forming lie in the range of 5 to 25 [^R0068].
- Neglecting the elastic core gives small moment errors of about 1 to 10% for R/t in typical sheet forming; for low-strength steel the maximum R/t for 5% error is about 190, and for high-strength steel about 57 [^R0068].
- Bending to R/t below about 5 produces significant through-thickness stresses and moves the stress-free axis away from the zero-extension fiber [^R0068].
- For bend ratios of about 50 or more, strain hardening may be neglected and an elastic, perfectly plastic model used [^R0563].

### Springback
- A smaller radius to thickness ratio causes more plastic strain, which suppresses the elastic part and yields less springback; a larger ratio gives more springback [^R0412].
- Springback is larger when thin high-strength sheet is bent to a gentle curvature, i.e. at large bend ratio [^R0563].

### Thinning
- Thickness change during bending and unbending under tension is approximately -(1/2)(rho/t)(T/Ty), so a small rho/t gives more thinning [^R0412].
- A small bend ratio increases thinning during bending and unbending under tension in deep drawing [^R0412].

### Contact pressure and tribology
- Contact pressure is inversely proportional to the bend ratio R/t [^R0412].
- Decreasing the bend ratio strongly increases the maximum tribological stresses on the die radius; cases with equal bend ratio gave approximately equal peak pressures [^R0463].
- Bend ratio and blank material ultimate tensile strength had the largest influence on peak contact pressures [^R0463].

### Drawing limits
- A larger bend ratio rho/t reduces the bending-induced tension increase and thus raises the limiting drawing ratio [^R0565].

# Equations
- $\frac{\Delta t}{t} = -\frac{1}{2}\frac{\rho}{t}\frac{T}{T_y}$, where $\Delta t/t$ is fractional thickness change, $\rho$ die radius, $t$ sheet thickness, $T$ tension, $T_y$ yield tension [^R0412].
- $T_\phi \approx \frac{\sigma_f t^2}{4\rho}$, where $T_\phi$ is the approximate tension increase per bend or unbend, $\sigma_f$ flow stress, $t$ thickness, $\rho$ die radius [^R0565].

# Practical guidance
- Use a more elastic, perfectly plastic model when the bend ratio is about 50 or more, and neglect the elastic core only where the R/t range keeps moment errors small [^R0563][^R0068].
- Expect more springback at large bend ratios and more thinning at small ones, so account for both when setting tool radii [^R0412][^R0563].

# Related concepts

- [springback](/springback_residual/springback.md)
- [contact pressure](/tribology/contact-pressure.md)
- [limiting drawing ratio](/formability_failure/limiting-drawing-ratio.md)
- [elastic core](/springback_residual/elastic-core.md)
- [anticlastic curvature](/springback_residual/anticlastic-curvature.md)
- [over bending](/springback_residual/over-bending.md)
- [deep drawing](/process_design_simulation/deep-drawing.md)
- [die radius](/tooling_equipment/die-radius.md)
- [blank thickness](/process_design_simulation/blank-thickness.md)
- [redrawing](/process_design_simulation/redrawing.md)
- [wall thinning](/quality_defects/wall-thinning.md)

[^R0068]: Springback (2006), p. 4, 7
[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 108, 109, 206, 236
[^R0463]: Contact pressure evolution and its relation to wear in sheet metal forming (2008), p. 8, 9, 12
[^R0563]: 6 Bending of sheet - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 4, 12
[^R0565]: 8 Cylindrical deep drawing - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 6, 8
