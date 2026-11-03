---
type: Test Method
title: biaxial testing
description: Biaxial testing applies two load or displacement systems to a specimen to produce controlled in-plane strain states, such as tube combined loading or cruciform stretching, for characterising sheet metal limit strains and hardening.
tags:
- biaxial testing
- cruciform specimen
- tubular specimen
- strain ratio
- limit strain
- servo-hydraulic
sources:
- id: R0098
  resource: /references/R0098.md
  title: Experimental identification of CP-Cu yield surface and its evolution due to complex loading pre-deformation
- id: R0450
  resource: /references/R0450.md
  title: Experimental studies of necking and fracture limits of boron steel sheet under hot stamping conditions
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Biaxial testing deforms a specimen under two independent load systems to generate controllable strain states. One approach uses thin-walled tubes under combined axial load and torque, with strain gauge rosettes providing strain control. Another stretches a cruciform specimen by two orthogonal force systems to reach limit strains.

# Key facts

### Test set-up
- Thin-walled tubular specimens were tested on an MTS 858 biaxial servo-electrohydraulic machine with axial force up to ±25 kN and torque up to ±100 Nm, at 23 °C [^R0098]
- Axial and shear strains were measured with a three-element 45° rectangular rosette and hoop strain with a separate linear rosette, bonded with M-Bond 610 adhesive [^R0098]

### Strain states from displacement ratios
- Displacement ratios of 1, 0.2 and -0.17 gave equi-biaxial, plane-strain and uniaxial strain states, with achieved strain ratios of 0.45, 0.067 and -0.40 respectively [^R0450]

### Strain path behaviour
- Strain paths in the hot biaxial tests remained linear through localised necking until fracture [^R0450]

### Strain ratio
- The strain ratio beta is the minor strain increment divided by the major strain increment [^R0450]
- Reference values of beta are 0 for plane strain, -0.5 for uniaxial and 1 for equi-biaxial (isotropic) states [^R0450]
- The achieved strain ratios (0.45, 0.067, -0.40) differ from these reference values, so the nominal states are only approximated in these tests [^R0450]

# Equations
- $\beta = \frac{d\varepsilon_2}{d\varepsilon_1}$, where $\beta$ is the strain ratio, $d\varepsilon_2$ the incremental minor strain and $d\varepsilon_1$ the incremental major strain [^R0450]

# Practical guidance
- Use strain gauge rosettes to monitor strain during tube tests so that strain control is possible [^R0098]

# Related concepts

- [yield surface](/plasticity/yield-surface.md)
- [yield strength](/plasticity/yield-strength.md)
- [cruciform specimen](/testing_characterisation/cruciform-specimen.md)
- [strain path](/formability_failure/strain-path.md)
- [forming limit curve](/formability_failure/forming-limit-curve.md)
- [digital image correlation](/testing_characterisation/digital-image-correlation.md)

[^R0098]: Experimental identification of CP-Cu yield surface and its evolution due to complex loading pre-deformation (2025), p. 4
[^R0450]: Experimental studies of necking and fracture limits of boron steel sheet under hot stamping conditions (2022), p. 9, 10, 25, 28
