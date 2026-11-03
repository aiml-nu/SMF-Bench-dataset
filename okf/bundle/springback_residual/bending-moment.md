---
type: Property
title: bending moment
description: Bending moment per unit width in a sheet, obtained by integrating through-thickness stress; it governs loading, elastic unloading and springback.
tags:
- bending
- moment
- springback
- elastic-plastic
- sheet metal
- moment-curvature
sources:
- id: R0068
  resource: /references/R0068.md
  title: Springback
- id: R0151
  resource: /references/R0151.md
  title: Sheet Metal Forming (2.810 lecture 6)
- id: R0392
  resource: /references/R0392.md
  title: Analytical Method for Elastic Recovery Prediction of Air Bending Sheet
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
- id: R0550
  resource: /references/R0550.md
  title: Tube and Sheet Metal Forming Processes and Applications (ed. G. Centeno)
- id: R0572
  resource: /references/R0572.md
  title: Index - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The bending moment is the moment carried by a sheet section during bending, found by integrating the through-thickness stress about the mid-plane. It governs the moment-curvature response, including loading into yield and plastic flow and the elastic unloading that follows. Its magnitude depends on flow stress, thickness, bend radius and applied tension.

# Key facts

### Definition and integration
- The bending moment per unit width is found by integrating stress times distance from the mid-plane through the thickness.[^R0068] Bending moments are computed from the stress distribution across the sheet thickness.[^R0572]
- Moment per unit length is integrated from the circumferential stress.[^R0068][^R0550]

### Moment-curvature response
- The response is linear elastic up to yield at curvature 1/rho_Y, then nonlinear as the section yields, with the fully plastic moment giving a limit.[^R0151]
- Unloading from the loaded curvature follows an elastic line of slope EI, leaving a permanent curvature offset.[^R0151]
- For a rectangular section, the elastic moment after unloading equals E times the second moment of area times the change in curvature.[^R0392]

### Elastic recovery
- A larger maximum bending moment increases the elastic recovery of the bent sheet.[^R0392]

### Initial moment and tension
- The initial moment with zero tension is M0 = E' t^3/(12 rho0), and it stays constant until the outer fibre begins to yield at stage C.[^R0412]
- Applying tension lowers the required bending moment; at the elastic-plastic limit the moment drops as tension approaches the yield tension.[^R0412]

### Rigid perfectly plastic and dimensionless moment
- For a rigid perfectly plastic material the bending moment per unit width is independent of the original bend radius.[^R0068]
- For a rigid perfectly plastic material with no tensile force, the dimensionless bending moment equals 1.[^R0550]
- In the numerical example the dimensionless bending moment is nearly constant for a given loading-speed parameter gamma as deformation proceeds.[^R0550]
- The dimensionless moment increases with the loading-speed parameter.[^R0550]

# Equations
- Bending moment per unit width: $\frac{M}{w}=2\int_0^{t/2}\sigma_x z\,dz$, where $\sigma_x$ is the circumferential stress, $z$ the distance from the mid-plane and $t$ the thickness.[^R0068]
- Loading moment versus curvature: $M=\frac{3}{2}M_Y\left[1-\frac{1}{3}\left(\frac{(1/\rho)_Y}{1/\rho}\right)^2\right]$, where $M_Y$ is the yield moment and $(1/\rho)_Y$ the yield curvature.[^R0151]
- Elastic unloading moment: $M=\frac{M_Y}{(1/\rho)_Y}\left[\frac{1}{\rho}-\frac{1}{R_1}\right]$, where $R_1$ is the unloaded radius.[^R0151]
- Yield curvature: $\frac{1}{\rho_Y}=\frac{2\varepsilon_Y}{h}$, equivalently $(1/\rho)_Y=2Y/(hE)$, for thickness $h$ and yield strain $\varepsilon_Y=Y/E$.[^R0151]
- Rectangular section moment: $M = E\frac{bt^3}{12}\left(\frac{1}{R}-\frac{1}{R_f}\right)$, where $b$ is width, $t$ thickness, and $R$ and $R_f$ the curvature radii before and after unloading.[^R0392]
- Initial moment with no tension: $M_0 = \frac{E' t^3}{12 \rho_0}$, where $E'$ is the plate modulus, $t$ the thickness and $\rho_0$ the original bend radius.[^R0412]
- Dimensionless moment: $m=\frac{2\sqrt{3}M}{\sigma_0 H^2}=\sqrt{3}\int_{-1}^{a}\left(\frac{\sigma_\theta}{\sigma_0}-\frac{fH}{h}\right)d\zeta$, where $\sigma_0$ is the reference stress, $H$ the initial thickness, $\sigma_\theta$ the circumferential stress, $f$ the dimensionless tensile force and $h$ the current thickness.[^R0550]

# Practical guidance
- Applying tension reduces the bending moment needed to bend the sheet.[^R0412]

# Related concepts

- [springback](/springback_residual/springback.md)
- [yield stress](/plasticity/yield-stress.md)
- [yield strength](/plasticity/yield-strength.md)
- [elastic modulus](/plasticity/elastic-modulus.md)
- [sheet thickness](/quality_defects/sheet-thickness.md)
- [radius of curvature](/springback_residual/radius-of-curvature.md)
- [modulus of elasticity](/plasticity/modulus-of-elasticity.md)
- [yield tension](/plasticity/yield-tension.md)
- [plane strain flow stress](/plasticity/plane-strain-flow-stress.md)
- [plane strain bending under tension](/formability_failure/plane-strain-bending-under-tension.md)
- [strain-hardening viscoplasticity](/rate_temperature/strain-hardening-viscoplasticity.md)
- [bending](/plasticity/bending.md)

[^R0068]: Springback (2006), p. 2, 3
[^R0151]: Sheet Metal Forming (2.810 lecture 6) (2015), p. 61, 62, 63
[^R0392]: Analytical Method for Elastic Recovery Prediction of Air Bending Sheet (2023), p. 2, 5
[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 220, 221, 223
[^R0550]: Tube and Sheet Metal Forming Processes and Applications (ed. G. Centeno) (2022), p. 29, 32
[^R0572]: Index - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 1
