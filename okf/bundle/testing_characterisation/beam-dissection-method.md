---
type: Test Method
title: beam dissection method
description: Residual stress measurement technique that removes thin surface layers from a slender beam cut from a bar and back-calculates the original stress from measured curvature changes.
tags:
- residual stress
- beam dissection
- curvature
- grinding
- measurement
- sheet metal
sources:
- id: R0348
  resource: /references/R0348.md
  title: Residual Stresses and the Bauschinger Effect
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The beam dissection method is a residual stress measurement technique in which slender beams are cut from a bar and thin layers are progressively removed by light grinding. The change in deflection and curvature is measured after each removal and used to back-calculate the original residual stress distribution [^R0348]. It relies on the basic beam equation relating curvature to bending moment [^R0348].

# Key facts

### Principle
- Layers are removed from the specimen and the curvature of the bar after each removal is used to back-calculate the original residual stress distribution [^R0348].
- Slender beams are cut from the bar and the change in deflection and curvature is measured as layers with their stresses are removed by light grinding [^R0348].

### Measurement
- Curvature is measured with a curvature gauge; measurements are taken with the specimen in normal and inverted positions and a correction for the weight of the specimen ends is applied [^R0348].
- Averaging deflection readings from both sides of the beam cancels self-correcting errors such as overhang weight and burrs [^R0348].

### Data processing
- Curve fitting of measured curvature versus cut distance is done with polynomials of chosen order, using a least squares matrix inversion [^R0348].

### Grinding limits
- Grinding cuts of 0.0005 in or more may introduce residual stresses, so cuts were kept below this depth; the mill cuts were limited to 0.015 in [^R0348].

# Equations
- Basic beam equation: $\frac{1}{R}=\frac{M}{EI}$, where $1/R$ is curvature, $R$ is radius of curvature, $M$ is bending moment and $EI$ is flexural rigidity [^R0348].
- Curvature from mid-span deflection: $C=\frac{2A}{1+A^{2}}$, where $C$ is curvature (in$^{-1}$) and $A$ is mid-span deflection (in); this simplifies to $C \approx 2A$ for $A$ up to 0.0075 in [^R0348].

# Practical guidance
- Keep grinding cuts below 0.0005 in to avoid introducing residual stresses [^R0348].
- Measure in both normal and inverted positions and average readings from both sides of the beam to cancel overhang weight and burr errors [^R0348].

# Related concepts

- [residual stress](/springback_residual/residual-stress.md)
- [equilibrium curvature](/springback_residual/equilibrium-curvature.md)
- [stress grinding](/quality_defects/stress-grinding.md)
- [x-ray diffraction](/testing_characterisation/x-ray-diffraction.md)
- [curve fitting](/process_design_simulation/curve-fitting.md)

[^R0348]: Residual Stresses and the Bauschinger Effect (1965), p. 9, 25, 26, 28, 29, 32, 56, 57, 65, 66, 67, 68, 76, 79
