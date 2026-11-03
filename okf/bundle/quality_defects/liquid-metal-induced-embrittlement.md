---
type: Defect
title: liquid metal induced embrittlement
description: Liquid metal induced embrittlement is the loss of ductility in steel when molten zinc from a coating penetrates grain boundaries during high-temperature forming or heating.
tags:
- liquid metal embrittlement
- zinc coating
- hot stamping
- boron steel
- peritectic temperature
- galvanized steel
sources:
- id: R0434
  resource: /references/R0434.md
  title: State-of-the-Knowledge on Coating Systems for Hot Stamped Parts
- id: R0440
  resource: /references/R0440.md
  title: A data-informed review of scientific and technological developments and future trends in hot stamping
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Liquid metal induced embrittlement (LMIE) occurs when molten zinc from a zinc-based coating penetrates the steel substrate along grain boundaries at high temperature, causing cracking under stress. It is a key hazard for Zn-coated boron steels during hot stamping, where the heating cycle brings the coating into the liquid state. [^R0434][^R0440]

# Key facts

### Mechanism
- Liquid Zn penetrates steel grain boundaries during heating for hot stamping and embrittles the steel. [^R0434]
- When the Fe content of a Zn-based coating is low, the peritectic transformation temperature is lower, so liquid Zn can exist at low temperature and allows Zn penetration into steel. [^R0434]
- Liquid Zn above the peritectic temperature (about 782 C) weakens grain boundaries and wets fresh fracture surfaces of the austenitic substrate. [^R0434]
- Liquid Zn is present in the coating during the thermal cycle at around 900 C, which makes embrittlement a hazard for galvanized coatings. [^R0434]

### Observed effects
- Coated 22MnB5 deformed at 850 C with liquid Zn fractured at about 8% elongation, whereas uncoated steel under the same conditions was ductile. [^R0434]
- In ferritic IF steel at 850 C, elongation fell to about 10% with liquid Zn versus about 20% for bare IF steel. [^R0434]
- Deforming below the peritectic temperature lets liquid Zn solidify to the brittle G1 phase, restoring good ductility, though the brittle G1 coating then cracks. [^R0434]

### Process implications
- Zn-coated steels are susceptible to LMIE at high temperatures and certain stress levels, which narrows the direct hot stamping window. [^R0440]
- Indirect hot stamping was developed to separate deformation and heating so as to avoid LMIE. [^R0440]

# Practical guidance
- Zn-coated steel can be used in direct hot stamping if no liquid Zn is present during forming, for example by forming below the peritectic temperature, using a higher-melting Zn alloy, or fully converting the coating to solid alpha-Fe. [^R0434]
- Alternatively, use indirect hot stamping to separate deformation from heating. [^R0440]

# Related concepts

- [zinc coating](/quality_defects/zinc-coating.md)
- [indirect hot stamping](/hardening_microstructure/indirect-hot-stamping.md)
- [galvanized coating](/hardening_microstructure/galvanized-coating.md)
- [Fe-Zn intermetallic phase](/hardening_microstructure/fe-zn-intermetallic-phase.md)
- [peritectic transformation](/hardening_microstructure/peritectic-transformation.md)
- [direct hot stamping](/process_design_simulation/direct-hot-stamping.md)

[^R0434]: State-of-the-Knowledge on Coating Systems for Hot Stamped Parts (2012), p. 10, 11, 12, 13, 14
[^R0440]: A data-informed review of scientific and technological developments and future trends in hot stamping (2024), p. 8
