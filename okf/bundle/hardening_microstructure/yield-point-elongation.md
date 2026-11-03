---
type: Phenomenon
title: yield point elongation
description: Strain plateau at near-constant stress following the yield point drop in discontinuously yielding steels, governed by localized deformation and carbon pinning of dislocations.
tags:
- yield point elongation
- discontinuous yielding
- luders bands
- strain ageing
- low-carbon steel
- bauschinger effect
sources:
- id: R0137
  resource: /references/R0137.md
  title: Deformation Behavior of a Double Soaked Medium Manganese Steel with Varied Martensite Strength
- id: R0327
  resource: /references/R0327.md
  title: Mechanical Metallurgy of Flat-Rolled Metal Products (Chapter 1) in Handbook of Metalforming Processes
- id: R0345
  resource: /references/R0345.md
  title: Effect of Strain and Strain Rate on the Bauschinger Effect Response of Three Different Steels
- id: R0556
  resource: /references/R0556.md
  title: 1 Material properties - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Yield point elongation is the plateau of nearly constant flow stress that follows the yield point drop in discontinuously yielding steels. It arises from localized deformation propagating through the specimen. In strain-aged steels it produces Luders bands and stretcher strains.

# Key facts
### Magnitude and controlling factors
- Yield point elongation increases with deformation speed and decreases as grain size coarsens [^R0327]
- Fine precipitates generally increase both yield stress and yield point elongation [^R0327]
- Yield point elongation reaches up to 3 pct in the LC steel and up to 2 pct in the HSLA steel, while the DP steel showed continuous yielding [^R0345]
- Carbon pinning of dislocations by carbide precipitation during tempering is consistent with load drop and yield-point-elongation-like behaviour [^R0137]

### Strain ageing and forming
- Strain ageing in hot-dipped galvanized and bake-hardenable autobody steels raises the upper yield stress and causes discontinuous yielding at a lower yield stress [^R0556]
- Steels with yield point elongation more than about 1% are usually unsuitable for forming because they deform unevenly and leave stretcher strain markings [^R0556]

### Bauschinger relation
- The minimum prestrain needed to establish the Bauschinger trend increases as yield point elongation increases [^R0345]

### Transformation
- In the DS-T condition about 12 vol% of austenite transformed during the yield point elongation, the fastest transformation stage [^R0137]

# Equations
- Yield point elongation: $e_y = \frac{k_y d^{-1/2}}{\alpha}$ [^R0327], where $e_y$ is yield point elongation (%), $d$ is grain size, $k_y$ is a material constant and $\alpha$ is a test constant.

# Practical guidance
- Steels with yield point elongation more than about 1% are usually unsuitable for forming [^R0556]

# Related concepts

- [discontinuous yielding](/plasticity/discontinuous-yielding.md)
- [strain-induced transformation](/hardening_microstructure/strain-induced-transformation.md)
- [tempering](/hardening_microstructure/tempering.md)
- [luders bands](/plasticity/l-ders-band.md)
- [grain size](/hardening_microstructure/grain-size.md)
- [strain aging](/hardening_microstructure/strain-aging.md)
- [bauschinger effect](/hardening_microstructure/bauschinger-effect.md)
- [bauschinger effect parameter](/hardening_microstructure/bauschinger-effect-parameter.md)
- [stretcher strain](/quality_defects/stretcher-strain.md)
- [yield stress](/plasticity/yield-stress.md)

[^R0137]: Deformation Behavior of a Double Soaked Medium Manganese Steel with Varied Martensite Strength (2019), p. 6, 7, 9
[^R0327]: Mechanical Metallurgy of Flat-Rolled Metal Products (Chapter 1) in Handbook of Metalforming Processes (1999), p. 41, 42
[^R0345]: Effect of Strain and Strain Rate on the Bauschinger Effect Response of Three Different Steels (2005), p. 3, 6
[^R0556]: 1 Material properties - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 5
