---
type: Model
title: modified Williamson-Hall analysis
description: Method separating size and dislocation contributions to X-ray peak broadening by plotting K versus K C^(1/2) to extract dislocation density.
tags: []
sources:
- id: R0110
  resource: /references/R0110.md
  title: Static Recovery of a Clad Aluminum Alloy After Cold Rolling
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Method separating size and dislocation contributions to X-ray peak broadening by plotting K versus K C^(1/2) to extract dislocation density.

# Key facts

- Assuming equal edge and screw dislocation fractions and M=2, the slope of the modified Williamson-Hall plot gives an upper-bound apparent dislocation density.[^R0110]

# Equations

- $\Delta K \approx \frac{0.9}{D} + \frac{\pi M^2 b^2}{2}\rho\,K C^{1/2}$ — Approximate modified Williamson-Hall relation: broadening contribution from size (D apparent size, factor 0.9 for FWHM) plus dislocation term with M cut-off constant, b Burgers vector, rho dislocation density and C contrast factor; K is the diffraction vector magnitude. Reconstructed from garbled source text, indicative only.[^R0110]
- $\Delta\tau = \alpha \mu b (\sqrt{\rho_2} - \sqrt{\rho_1})$ — Shear strength change from recovery of dislocation density: alpha obstacle strength factor (0.5 for Al), mu shear modulus (26 GPa), b Burgers vector, rho_1 and rho_2 dislocation densities before and after recovery.[^R0110]

# Related concepts

- [x-ray peak broadening](/testing_characterisation/x-ray-peak-broadening.md)
- [dislocation density](/hardening_microstructure/dislocation-density.md)
- [hardness](/testing_characterisation/hardness.md)

[^R0110]: Static Recovery of a Clad Aluminum Alloy After Cold Rolling (2011), p. 90, 91, 92
