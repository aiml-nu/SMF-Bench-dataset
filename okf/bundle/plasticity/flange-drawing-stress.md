---
type: Model
title: flange drawing stress
description: Radial stress in the annular flange of a deep-drawn cup, which sets the drawing stress transmitted to the cup wall.
tags:
- deep drawing
- flange
- radial stress
- drawing stress
- friction
- sheet metal forming
sources:
- id: R0565
  resource: /references/R0565.md
  title: 8 Cylindrical deep drawing - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The flange drawing stress is the radial stress developed in the annular flange of a deep-drawn cup, transmitted through the cup wall to the die. It is found from a radial stress analysis of the flange with the outer edge stress-free in radial direction. The stress depends on flow stress, flange geometry, blank holder force, friction and die-radius bending losses.

# Key facts

### Stress distribution in the flange
- The outer edge of the flange is in uniaxial compression, with hoop stress equal to minus the flow stress and zero radial stress; the radial stress is maximum at the inner edge [^R0565]
- The blank thickens at the outer edge, is unchanged at the intermediate radius, and thins at the inner edge; total flange area changes little, which helps estimate blank size [^R0565]

### Material behaviour
- For a non-strain-hardening Tresca material, the radial stress at the inner radius decreases as the outer radius shrinks, so the initial increment is the most severe [^R0565]
- Strain-hardening makes the drawing stress first rise, reach a maximum, then fall as the flange shrinks [^R0565]

### Friction and losses
- Friction at the die radius increases drawing stress exponentially with friction coefficient and wrap angle [^R0565]
- Friction under the blank holder adds a stress at the flange edge proportional to blank holder force [^R0565]
- An efficiency factor eta less than unity is included because the simple model neglects energy dissipated in bending and unbending over the die radius [^R0565]

# Equations
- Inner radial stress in the flange with average flow stress: $\sigma_{ri}=(\sigma_f)_{av}\ln\frac{R}{r_i}+\frac{\mu B}{\pi R_o t}$ where $(\sigma_f)_{av}$ is average flow stress, $R$ current outer radius, $r_i$ inner radius, $B$ blank holder force, $\mu$ friction coefficient, $t$ thickness, $R_o$ initial outer radius [^R0565]
- Cup wall stress during drawing: $\sigma_\phi=\frac{1}{\eta}\left[(\sigma_f)_{av}\ln\frac{R}{r_i}+\frac{\mu B}{\pi R t}\right]\exp\left(\frac{\mu\pi}{2}\right)$ where $\eta$ is efficiency, $\exp(\mu\pi/2)$ is the die-radius friction factor [^R0565]
- Wall stress at start of drawing for constant flow stress $Y$: $\sigma_{\phi}=\frac{1}{\eta}\left[Y\ln\frac{R_o}{r_i}+\frac{\mu B}{\pi R_o t_0}\right]\exp\left(\frac{\mu\pi}{2}\right)$ where $t_0$ is initial thickness [^R0565]

# Practical guidance
- The initial increment of drawing is the most severe case for non-strain-hardening material, so it governs the check of drawing stress [^R0565]

# Related concepts

- [limiting drawing ratio](/formability_failure/limiting-drawing-ratio.md)
- [blank holder force](/tooling_equipment/blank-holder-force.md)
- [friction](/tribology/friction.md)
- [strain hardening](/hardening_microstructure/strain-hardening.md)

[^R0565]: 8 Cylindrical deep drawing - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 2, 3, 4, 5
