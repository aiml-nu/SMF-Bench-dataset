---
type: Property
title: springback ratio
description: Springback ratio is the die radius divided by the final radius after unloading, Ro/Rf, used as the measure of springback in bending.
tags:
- springback
- bending
- springback ratio
- elastic recovery
- sheet metal
- strain hardening
sources:
- id: R0399
  resource: /references/R0399.md
  title: Springback Analysis in Sheet Metal Forming Using Modified Ludwik Stress-Strain Relation
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The springback ratio is defined as the die radius Ro divided by the final radius Rf after load removal [^R0399]. Values below 1 indicate springback [^R0399]. It is used as the measure of springback in bending [^R0399].

# Key facts

### Geometry and thickness
- Springback ratio decreases as the Ro/t ratio increases, meaning springback grows for tighter bends relative to thickness [^R0399].
- Springback ratio increases with increasing sheet thickness, rising rapidly between 0 and about 2 mm and then leveling off [^R0399].

### Material properties
- Springback ratio increases with decreasing yield stress to Young's modulus ratio (Y/E), i.e. stiffer elastic response relative to yield gives more springback [^R0399].
- Springback ratio increases with increasing Poisson's ratio [^R0399].
- Springback ratio decreases with increasing strain hardening index n; lower n makes the material behave more like elastic-ideally plastic with greater elastic recovery [^R0399].

### Yield criterion
- For Ro/t below about 20 the Tresca and von Mises predictions differ negligibly; above 20 the difference grows [^R0399].

# Equations
$\frac{R_o}{R_f}=1-\frac{3(1-\nu^2)}{(n+2)\left(\frac{3}{4}\right)^{(n+1)/2}}\left(\frac{\sigma_o}{E}\right)^{1-n}\left(\frac{2R_o}{t}\right)^{1-n}$ gives the approximate springback ratio for the modified Ludwik law in pure bending [^R0399], where $R_o$ is the die radius, $R_f$ the final radius, $\nu$ Poisson's ratio, $n$ the strain hardening index, $\sigma_o$ the yield stress, $E$ Young's modulus, and $t$ the sheet thickness.

# Practical guidance
- Notes give no explicit recommendations beyond the trends above.

# Related concepts

- [springback](/springback_residual/springback.md)
- [strain hardening index](/hardening_microstructure/strain-hardening-index.md)
- [yield stress](/plasticity/yield-stress.md)
- [young's modulus](/plasticity/young-s-modulus.md)
- [poisson's ratio](/plasticity/poisson-s-ratio.md)
- [sheet thickness](/quality_defects/sheet-thickness.md)

[^R0399]: Springback Analysis in Sheet Metal Forming Using Modified Ludwik Stress-Strain Relation (2013), p. 4, 8, 9, 10
