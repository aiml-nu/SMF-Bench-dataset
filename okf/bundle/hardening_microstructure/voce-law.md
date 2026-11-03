---
type: Model
title: Voce hardening law
description: The Voce law is a saturating hardening law that describes flow stress as a function of strain, approaching a saturation stress as strain increases.
tags:
- hardening
- voce law
- flow stress
- saturation
- constitutive model
- sheet metal
aliases:
- voce hardening law
- voce law
sources:
- id: R0291
  resource: /references/R0291.md
  title: Crystal plasticity analysis of constitutive behavior of 5754 aluminum sheet deformed along bi-linear strain paths
- id: R0295
  resource: /references/R0295.md
  title: Hardening behavior and texture evolution of TWIP steel during strain path change
- id: R0334
  resource: /references/R0334.md
  title: Necking and Fracture during Tensile Testing
- id: R0436
  resource: /references/R0436.md
  title: 'Hot stamping of boron steel sheets with tailored properties: A review'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The Voce law is a saturating hardening law that describes true stress against plastic strain, in which the work hardening rate progressively decreases toward a saturation stress. It is used to fit flow curves and, in some models, the strength contribution from dislocation generation and patterning. Extensions add a small residual term for Stage IV hardening, strain rate sensitivity and phase fraction terms.

# Key facts

### Form and behaviour
- The Voce law describes true stress-strain curves in which the work hardening rate progressively decreases, which is more common in practice than linear work hardening.[^R0334]
- In the worked example, yield stress sY = 740 MPa, saturation stress sS = 1035 MPa and characteristic strain e0 = 10%.[^R0334]
- A small residual hardening rate h1 allows Stage IV hardening, the small but finite constant hardening seen at very large strains in most metals at low homologous temperatures.[^R0291]

### Fitted parameters
- Fitted Voce parameters for AA5754-O were tau0 about 36 MPa and h0 about 307 MPa for isotropic hardening.[^R0291]
- Fitted Voce parameters for AA5754-O were tau0 about 41 MPa and h0 about 318 MPa with latent hardening.[^R0291]

### Use in crystal plasticity
- In the critical resolved shear stress model, the strength term from dislocation generation and patterning is calculated with the Voce law, and its parameters were fitted to the monotonic tension curve along the rolling direction.[^R0295]

### Extensions for hot stamped boron steel
- The Voce model was modified by adding a multiplicative strain rate sensitive term to capture hardening of 22MnB5 as a function of strain rate and Vickers hardness; this is called the Tailored Crash Model.[^R0436]
- A later extension added a term for ferrite area fraction so the model could describe multiphase microstructures formed during tailored tempering.[^R0436]

# Equations
- Voce hardening law for true flow stress: $s = s_S - (s_S - s_Y)\exp\left(-\frac{e}{e_0}\right)$, where $s$ is true flow stress, $e$ is true plastic strain, $s_S$ is the saturation stress, $s_Y$ is the yield stress and $e_0$ is a characteristic strain.[^R0334]
- Critical resolved shear stress decomposition: $\tau_c = \tau_h + \tau_{rec} + \tau_B$, where $\tau_c$ is the critical resolved shear stress, $\tau_h$ is the Voce hardening term, $\tau_{rec}$ is the dislocation recombination term and $\tau_B$ is the Bauschinger term.[^R0295]

# Related concepts

- [critical resolved shear stress](/plasticity/critical-resolved-shear-stress.md)
- [viscoplastic self-consistent model](/process_design_simulation/viscoplastic-self-consistent-model.md)
- [constitutive law](/plasticity/constitutive-law.md)
- [true stress](/plasticity/true-stress.md)
- [necking](/formability_failure/necking.md)
- [strain rate sensitivity](/rate_temperature/strain-rate-sensitivity.md)
- [hardness prediction](/hardening_microstructure/hardness-prediction.md)

[^R0291]: Crystal plasticity analysis of constitutive behavior of 5754 aluminum sheet deformed along bi-linear strain paths (2012), p. 5
[^R0295]: Hardening behavior and texture evolution of TWIP steel during strain path change (2015), p. 3, 4
[^R0334]: Necking and Fracture during Tensile Testing (2020), p. 3
[^R0436]: Hot stamping of boron steel sheets with tailored properties: A review (2016), p. 11
