---
type: Test Method
title: channel die test
description: Plane-strain compression test in a channel die that constrains lateral strain, used to identify active deformation modes and calibrate crystal plasticity parameters for hcp Mg single crystals and polycrystals.
tags:
- channel die
- plane strain
- magnesium
- crystal plasticity
- hcp
- calibration
sources:
- id: R0131
  resource: /references/R0131.md
  title: Micromechanical Modeling of the Deformation of HCP Metals
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The channel die test compresses a small sample in one direction while a rigid die constrains a second direction, leaving the third free, so that lateral strain is restricted. It is applied to Mg single crystals and polycrystals to reveal which slip and twinning systems are active. The results are used to calibrate crystal plasticity model parameters for hcp materials.

# Key facts

### Test setup
- Small cuboid samples of about 6 x 10 x 13 mm are compressed in one direction, a second direction is constrained by a rigid die, and the third direction is free [^R0131]
- The simulated channel die tests used a Coulomb friction coefficient of 0.05 and a friction correction factor of 0.89 for true stress [^R0131]

### Purpose and deformation modes
- Channel die experiments on Mg single crystals were used to identify the active slip and twinning systems, with the aim of avoiding basal slip and tensile twinning [^R0131]
- Single crystal channel die tests activate different deformation modes depending on crystal orientation, allowing selective identification of hardening parameters for each mode family [^R0131]

### Calibration and simulation
- Channel die tests on Mg single crystals of orientations A to G and on textured rolled plate specimens (LT, LS, TL, TS, SL, ST) were used to calibrate hardening and latent hardening parameters [^R0131]
- Latent hardening parameters cannot be determined from single crystal tests alone; polycrystal test results are needed to calibrate them [^R0131]
- The channel die tests of Kelley and Hosford on single crystals and polycrystalline magnesium were successfully simulated with a crystal plasticity model, reproducing strong anisotropy and different stress-strain curves depending on initial sample orientation [^R0131]
- Identifying active deformation modes with channel die tests and then extending to biaxial simulations was found to be a successful approach for hcp materials [^R0131]

# Practical guidance
- Identify active deformation modes with channel die tests first, then extend the model to biaxial simulations [^R0131]
- Use polycrystal channel die results in addition to single crystal results when calibrating latent hardening parameters [^R0131]

# Related concepts

- [crystal plasticity](/plasticity/crystal-plasticity.md)
- [anisotropy](/plasticity/anisotropy.md)
- [hcp metal deformation modes](/hardening_microstructure/hcp-metal-deformation-modes.md)
- [slip system](/plasticity/slip-system.md)
- [mechanical twinning](/hardening_microstructure/mechanical-twinning.md)
- [crystal plasticity model](/plasticity/crystal-plasticity-model.md)
- [latent hardening](/hardening_microstructure/latent-hardening.md)
- [critical resolved shear stress](/plasticity/critical-resolved-shear-stress.md)
- [texture](/hardening_microstructure/texture.md)

[^R0131]: Micromechanical Modeling of the Deformation of HCP Metals (2008), p. 17, 21, 32, 35, 37, 93, 94
