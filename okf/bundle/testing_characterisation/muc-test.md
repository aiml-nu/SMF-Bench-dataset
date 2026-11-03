---
type: Test Method
title: MUC-test
description: Butterfly-shaped tool test (MUC-Test) that produces complex biaxial strain states to validate material models, including yield locus behaviour, under proportional loading.
tags:
- muc test
- biaxial testing
- yield locus
- digital image correlation
- material validation
- sheet metal
sources:
- id: R0278
  resource: /references/R0278.md
  title: Innovative experimental setup for the investigation of material models with regard to strain hardening behavior
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The MUC-Test is a butterfly-shaped tool test that generates complex biaxial strain states in a sheet specimen. It is used to validate material models, including yield locus behaviour, under proportional loading. The test uses a butterfly-shaped drawing bead and punch geometry to produce complex strain distributions in a second forming step [^R0278].

# Key facts

### Geometry and strain range
- Three specimen widths (70 mm, 110 mm, 230 mm) cover predominantly uniaxial, plane strain and biaxial strain ranges [^R0278].
- Testing specimens in three rolling directions with three widths allows a full validation of the yield locus with few geometries [^R0278].

### Measurement and validation
- Strains are measured by digital image correlation on the upper sheet surface at 10 Hz [^R0278].
- Validation compares major and minor strain over the full punch stroke and punch force between experiment and FEM digital twin [^R0278].

### Test conditions
- The punch moves at 1.0 mm/s, with a blank holder force of 400 kN and a draw bead to prevent slippage [^R0278].
- Deep-drawing foil (two layers) and lanolin (three layers) on the punch reduce friction [^R0278].

# Practical guidance
- Test specimens in three rolling directions with three widths to validate the full yield locus with few geometries [^R0278].
- Use deep-drawing foil (two layers) and lanolin (three layers) on the punch to reduce friction [^R0278].
- Use a draw bead and a blank holder force of 400 kN to prevent slippage, with the punch moving at 1.0 mm/s [^R0278].

# Related concepts

- [digital image correlation](/testing_characterisation/digital-image-correlation.md)
- [material card validation](/process_design_simulation/material-card-validation.md)
- [yield locus](/plasticity/yield-locus.md)
- [prestrain](/hardening_microstructure/prestrain.md)
- [friction](/tribology/friction.md)

[^R0278]: Innovative experimental setup for the investigation of material models with regard to strain hardening behavior (2023), p. 1, 3, 4
