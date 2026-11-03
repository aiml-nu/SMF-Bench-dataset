---
type: Test Method
title: strip drawing test
description: A strip drawing test draws a sheet strip over a punch and die radius, used either as a springback benchmark for hardening models or as a friction test against counter-samples.
tags:
- strip drawing
- springback
- friction
- sheet metal testing
- benchmark
- counter-sample
sources:
- id: R0288
  resource: /references/R0288.md
  title: Investigation of advanced strain-path dependent material models for sheet metal forming simulations
- id: R0473
  resource: /references/R0473.md
  title: Recent Developments and Trends in the Friction Testing for Conventional Sheet Metal Forming and Incremental Sheet Forming
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The strip drawing test is a benchmark geometry in which a sheet strip is drawn over a punch and die radius with a blank holder, then unloaded, to assess springback predictions with different hardening models [^R0288]. The same name is also used for a friction test in which a strip is drawn between two pressed counter-samples (flat or cylindrical) to model punch-die wall friction [^R0473]. The notes describe these as two uses of the term, and they are kept separate below.

# Key facts

### Springback benchmark
- Proposed as a springback benchmark at NUMISHEET'93 and governed by the ratios L/W, D/W and T/R, where W is punch width, L strip length, D drawing stroke, T thickness and R punch/die radius [^R0288].
- Geometry is defined by die width W, punch radius R and die radius. The smooth variant has L/W 4.4 and D/W 0.9; the sharp variant has L/W 6.4 and D/W 1.7 [^R0288].
- Maximum equivalent pre-strain in the sharp geometry ranged from 0.13 to 0.32, about three times larger than in the smooth geometry [^R0288].

### Friction test
- Friction is affected by normal pressure, lubrication, drawing speed, counter-sample roughness and temperature [^R0473].
- The friction coefficient was found to increase with strain level in sheet metal tests [^R0473].
- With ridges oriented perpendicular to the drawing direction, the friction force was 30% lower when drawing inversely oriented specimens [^R0473].
- Test stand stiffness and contact area both influence the measured mean coefficient of friction over contact pressure [^R0473].
- Hot strip drawing tests outside a furnace are not exactly isothermal; an isothermal rig was later developed to address this [^R0473].

# Equations
- Hertz line-contact mean pressure estimate for pin on strip with smooth elastic surfaces, as printed in the source: $p_n = \frac{\pi}{4}\sqrt{\frac{F_n}{b E^*}\cdot\frac{2\pi R^*}{}}$ [^R0473], where $p_n$ is mean pressure, $F_n$ applied load, $b$ specimen width, $E^*$ combined modulus and $R^*$ combined radius.
- Combined elastic modulus of two bodies in contact, as printed in the source: $E^* = \frac{2E_1E_2}{E_2(1-\nu_1^2)+E_2(1-\nu_2^2)}$ [^R0473], where $E_i$ are Young's moduli and $\nu_i$ are Poisson ratios.
- Combined radius of two contacting bodies: $R^* = \frac{R_1R_2}{R_1+R_2}$ [^R0473], where $R_1$ and $R_2$ are the radii of the bodies.

# Related concepts

- [springback](/springback_residual/springback.md)
- [blank holder force](/tooling_equipment/blank-holder-force.md)
- [bending](/plasticity/bending.md)
- [coefficient of friction](/tribology/coefficient-of-friction.md)
- [galling](/tribology/galling.md)
- [lubrication](/tribology/lubrication.md)

[^R0288]: Investigation of advanced strain-path dependent material models for sheet metal forming simulations (2007), p. 18, 20, 33, 42
[^R0473]: Recent Developments and Trends in the Friction Testing for Conventional Sheet Metal Forming and Incremental Sheet Forming (2020), p. 6, 7, 8
