---
type: Model
title: elastic isotropic hardening model
description: Phenomenological model that uses one monotonic tensile stress-strain curve plus Young's modulus to predict strain under any loading and unloading history in tension and compression.
tags: []
sources:
- id: R0377
  resource: /references/R0377.md
  title: Strain Hardening (Plasticity course notes)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Phenomenological model that uses one monotonic tensile stress-strain curve plus Young's modulus to predict strain under any loading and unloading history in tension and compression.

# Key facts

- The model needs only a monotonic tensile test record of stress versus strain, and Young's modulus, to predict strain for any stress history including unloading, reloading, tension and compression.[^R0377]
- Strain hardening is assumed isotropic: the metal yields in compression at the current yield strength set by prior deformation, and the compressive curve equals the tensile curve.[^R0377]
- Within the elastic range or on unloading, the yield strength is unchanged and strain changes by dσ/E.[^R0377]
- During plastic loading the yield strength increases by dY equal to dσ and the strain increases by dσ divided by the tangent modulus.[^R0377]

# Equations

- $d\varepsilon = \frac{d\sigma}{E}$ — Elastic strain increment; sigma is stress and E is Young's modulus; applies when unloading or below yield.[^R0377]
- $dY = d\sigma,\quad d\varepsilon = \frac{d\sigma}{E_t(Y)}$ — Plastic loading rule: yield strength Y grows with stress increment and strain follows the tangent modulus E_t evaluated at the current yield strength.[^R0377]

# Related concepts

- [strain hardening](/hardening_microstructure/strain-hardening.md)
- [tangent modulus](/hardening_microstructure/tangent-modulus.md)
- [yield strength](/plasticity/yield-strength.md)
- [young's modulus](/plasticity/young-s-modulus.md)
- [plastic strain](/plasticity/plastic-strain.md)

[^R0377]: Strain Hardening (Plasticity course notes) (2014), p. 3, 4, 5
