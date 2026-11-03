---
type: Property
title: material thickness tolerance
description: Variation in strip thickness that directly changes roll-formed section dimensions and blank size, and must be considered when setting roll gap and tolerances.
tags:
- sheet metal
- roll forming
- thickness tolerance
- roll gap
- springback
- blank size
sources:
- id: R0490
  resource: /references/R0490.md
  title: Roll Forming Handbook
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Material thickness tolerance is the permitted variation in strip thickness around its nominal value. Thickness variation changes the dimensions of a roll-formed section when the roll gap is not adjusted, and blanks are calculated for mean thickness. Tight product dimensional tolerances require correspondingly tight thickness tolerances [^R0490].

# Key facts

### Dimensional effects
- With nominal 0.100 in. plus or minus 0.006 in. thickness and fixed rolls, the outside lip dimension a changes by about 0.050 in. per side between thickness extremes in the cited example [^R0490].
- Blank size is calculated for mean thickness, so at maximum thickness some dimensions are smaller and at minimum thickness some are larger [^R0490].
- A thickness change alters section dimensions; feeding material thicker than the roll gap can break rolls or produce unacceptable product, while thinner material changes shape and coverage [^R0490].

### Tolerance levels
- Loose thickness tolerance makes tight sectional tolerances difficult or impossible [^R0490].
- Standard North American steel thickness tolerance can exceed plus or minus 10 percent of nominal thickness [^R0490].
- Steel mills can supply half-standard tolerances (e.g. plus or minus 0.002 in. instead of 0.004 in.) on request [^R0490].

### Thickness ratio effects
- Rolls designed for a thickest-to-thinnest thickness ratio of 2 form a thin material with ratio 12 when used at the thin end [^R0490].
- Larger thickness ratios cause larger springback and can reduce web crippling resistance [^R0490].

# Equations
- Lip dimension change example: $\Delta a \approx 0.050$ in. per side, where $a$ is the outside lip dimension, for a nominal thickness $t = 0.100$ in. with tolerance $\pm 0.006$ in. and fixed rolls [^R0490].
- Thickness ratio: $R_t = t_{max}/t_{min}$, where $t_{max}$ and $t_{min}$ are the thickest and thinnest strip; design ratio example $R_t = 2$, thin-end usage ratio $12$ [^R0490].

# Practical guidance
- Set the roll gap and tolerances with the thickness variation in mind, since the roll gap is fixed and thickness changes shift section dimensions [^R0490].
- Specify half-standard thickness tolerances from the steel mill when tight product dimensions are required [^R0490].
- Avoid large thickness ratios, since they increase springback and can reduce web crippling resistance [^R0490].

# Related concepts

- [roll gap](/tooling_equipment/roll-gap.md)
- [blank size](/process_design_simulation/blank-size.md)
- [flare](/springback_residual/flare.md)
- [springback](/springback_residual/springback.md)
- [web crippling](/formability_failure/web-crippling.md)

[^R0490]: Roll Forming Handbook (2005), p. 72, 73
