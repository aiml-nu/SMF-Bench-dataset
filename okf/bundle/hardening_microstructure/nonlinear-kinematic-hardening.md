---
type: Model
title: nonlinear kinematic hardening
description: Chaboche-type hardening model in which back stress evolves with plastic strain through constants C1 and gamma1, fitted to tensile data by gradient-based optimization.
tags: []
sources:
- id: R0364
  resource: /references/R0364.md
  title: Tensile and Fatigue Testing and Material Hardening Model Development for 508 LAS Base Metal and 316 SS Similar Metal Weld under In-air and PWR Primary Loop Water Conditions
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Chaboche-type hardening model in which back stress evolves with plastic strain through constants C1 and gamma1, fitted to tensile data by gradient-based optimization.

# Key facts

- The nonlinear kinematic hardening model was fitted to T07 tensile stress-strain data using a gradient-based optimization scheme, with parameters C1 and gamma1 estimated over iterations.[^R0364]
- Parameter estimation for the nonlinear kinematic model was repeated using different yield definitions as the start of the fit: elastic limit, 0.05% offset, 0.1% offset and 0.2% offset yield limits, each fitted up to 2% or 5% true total strain.[^R0364]
- The fitted back stress is compared against back stress derived from experiment; the comparison is used to check that the regenerated plastic strain and stress curves reproduce the measured tensile response.[^R0364]

# Equations

- $\sigma_{total}=\sigma_{back}+\sigma_{y}$ — Total stress equals back stress plus the yield-related flow stress term in the kinematic hardening decomposition (sigma_y is the yield stress; symbol inferred from the reported back stress x = sigma_total minus sigma_y)[^R0364]

# Related concepts

- [linear kinematic hardening](/hardening_microstructure/linear-kinematic-hardening.md)
- [back stress](/hardening_microstructure/back-stress.md)
- [offset yield strength](/testing_characterisation/offset-yield-strength.md)
- [tensile test](/testing_characterisation/tensile-test.md)

[^R0364]: Tensile and Fatigue Testing and Material Hardening Model Development for 508 LAS Base Metal and 316 SS Similar Metal Weld under In-air and PWR Primary Loop Water Conditions (2015), p. 109, 110, 111, 112, 113, 114, 115, 117
