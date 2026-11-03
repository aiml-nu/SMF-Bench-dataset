---
type: Material
title: ultra-high-strength steel
description: Ultra high strength steels are steels with very high yield or tensile strength, used for safety-critical and structural parts, which trade formability for strength.
tags:
- uhss
- high strength steel
- formability
- springback
- weldability
- s1100
sources:
- id: R0212
  resource: /references/R0212.md
  title: Work Hardening of Ultra-High-Strength Steels and Influence of Temperature on Their Strain Hardening Behaviour (S960MC and S1100)
- id: R0440
  resource: /references/R0440.md
  title: A data-informed review of scientific and technological developments and future trends in hot stamping
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Ultra high strength steels (UHSS) are steels with very high strength, commonly defined by an ultimate tensile strength above 980 MPa [^R0440]. The notes describe a toughened low-alloy class with yield strength of about 1.4 GPa or more, used in automotive, construction and defence applications [^R0212]. The thesis studies two grades, S960MC and S1100 [^R0212].

# Key facts

### Grades studied
- S1100 was developed for the automotive industry; it is a multi-phase steel containing martensite, bainite and retained austenite, produced by quenching and tempering from 8 mm hot rolled strip [^R0212].
- S960MC is a thermo-mechanically rolled high strength steel used in mechanical engineering and automotive applications; its strength comes from grain boundary, dislocation and precipitation strengthening [^R0212].
- Substituting S960MC for regular S355 mill steel can reduce structural weight by up to 60% [^R0212].

### Formability and weldability
- Increased strength reduces formability, requiring high forming forces and causing severe springback [^R0440].
- Carbon equivalent (CEV) of S1100 (0.83) is higher than that of S960 (0.30) based on the nominal compositions given in the thesis, indicating S1100 is harder to weld [^R0212].

# Equations
- $CEV=\frac{Mn}{6}+\frac{Cr+Mo+V}{5}+\frac{Ni+Cu}{15}$ gives the carbon equivalent from alloying element weight percentages (Mn, Cr, Mo, V, Ni, Cu), used to judge weldability [^R0212].

# Practical guidance
- Use the CEV from nominal composition to judge weldability; S1100 with CEV 0.83 is harder to weld than S960 with CEV 0.30 [^R0212].

# Related concepts

- [work hardening](/hardening_microstructure/work-hardening.md)
- [carbon equivalent](/quality_defects/carbon-equivalent.md)
- [tensile test](/testing_characterisation/tensile-test.md)
- [heat affected zone softening](/quality_defects/heat-affected-zone-softening.md)
- [springback](/springback_residual/springback.md)
- [hot stamping](/hardening_microstructure/hot-stamping.md)

[^R0212]: Work Hardening of Ultra-High-Strength Steels and Influence of Temperature on Their Strain Hardening Behaviour (S960MC and S1100) (2023), p. 10, 11, 19, 20, 21, 22
[^R0440]: A data-informed review of scientific and technological developments and future trends in hot stamping (2024), p. 1
