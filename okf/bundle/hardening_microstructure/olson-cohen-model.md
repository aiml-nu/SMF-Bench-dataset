---
type: Model
title: olson-cohen model
description: The Olson-Cohen model is a phenomenological kinetics model for strain-induced alpha-prime martensite formation, and a geometric nucleation model based on partial dislocation shears at slip band intersections.
tags:
- olson-cohen
- martensite
- kinetics
- strain-induced transformation
- stress triaxiality
- fcc-bcc
aliases:
- Olson-Cohen model
sources:
- id: R0357
  resource: /references/R0357.md
  title: Prediction of the influence of strain magnitude and strain path on the resulting microstructure and post-forming mechanical behavior of RA containing high formability steels
- id: R0373
  resource: /references/R0373.md
  title: Phase Transformation and Strain Hardening Mechanisms in Advanced Engineering Steels
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The Olson-Cohen model describes the normalised fraction of strain-induced martensite as a function of equivalent strain, using a phenomenological kinetics form. It is also associated with a geometric picture in which alpha-prime martensite nucleates at intersections of slip bands through partial dislocation shears on FCC planes. The kinetics depend on stress triaxiality through fitted parameters.

# Key facts

### Kinetics and stress triaxiality
- Fitting the Olson-Cohen kinetics with exponent n=1.6 describes transformation well for positive stress triaxiality, while n=4 is required for negative triaxiality.[^R0357]
- The Olson-Cohen parameters alpha and beta were fitted as functions of stress triaxiality and used in a reduced order model implemented as an Abaqus VUMAT for component simulations.[^R0357]

### Geometric nucleation mechanism
- In the Olson-Cohen model, the FCC to BCC shear is split into a one-third twinning shear and a one-half twinning shear, produced by Shockley partial dislocations on successive close-packed planes.[^R0373]
- Martensite nucleates where the 3T partial pile-up meets the 2T shear, most often at intersections of two epsilon martensite laths.[^R0373]

# Equations
- Normalised new martensite fraction: $\bar{f}_{\alpha'} = 1 - e^{-\beta(1-e^{-\alpha\varepsilon})^{n}}[^R0357]$, where $\bar{f}_{\alpha'}$ is the normalised martensite fraction, $\alpha$ and $\beta$ are fitted parameters depending on stress triaxiality, $\varepsilon$ is equivalent strain, and $n$ is the exponent (1.6 for positive triaxiality, 4 for negative).
- Fitted beta for positive triaxiality: $\beta = 0.64311 + 4.5252\eta + 5.57354\eta^{2}$, for $\eta \ge 0$[^R0357], where $\eta$ is stress triaxiality.
- Fitted alpha for negative triaxiality: $\alpha = 10.4434 + 12.4528\eta$[^R0357], where $\eta$ is stress triaxiality.

# Related concepts

- [stress triaxiality](/formability_failure/stress-triaxiality.md)
- [martensite](/hardening_microstructure/martensite.md)
- [state variable reduced order model](/process_design_simulation/state-variable-reduced-order-model.md)
- [strain-induced martensite](/hardening_microstructure/strain-induced-martensite.md)
- [stacking fault energy](/hardening_microstructure/stacking-fault-energy.md)

[^R0357]: Prediction of the influence of strain magnitude and strain path on the resulting microstructure and post-forming mechanical behavior of RA containing high formability steels (2023), p. 38, 39
[^R0373]: Phase Transformation and Strain Hardening Mechanisms in Advanced Engineering Steels (2021), p. 28, 29
