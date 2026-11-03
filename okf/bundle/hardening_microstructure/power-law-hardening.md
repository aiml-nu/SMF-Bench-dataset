---
type: Model
title: power law hardening
description: Power law hardening models flow stress as a power of effective plastic strain, sigma = K epsilon^n, with K and n fitted from tensile data.
tags:
- hardening
- power law
- flow stress
- strain hardening exponent
- sheet forming
- tensile test
aliases:
- power-law hardening
- power-law work hardening
sources:
- id: R0040
  resource: /references/R0040.md
  title: 'Parameter Estimation and Application of Anisotropic Yield Criteria for Cylindrical Aluminum Extrusions: Theoretical Developments and Stereo DIC Measurements'
- id: R0106
  resource: /references/R0106.md
  title: A Method for Direct Measurement of Multiaxial Stress-Strain Curves in Sheet Metal
- id: R0132
  resource: /references/R0132.md
  title: 'Mechanics of Sheet Metal Forming, Week 3 Lecture 6: Sheet Deformation in Plane Stress'
- id: R0330
  resource: /references/R0330.md
  title: Localized necking in thin sheets
- id: R0377
  resource: /references/R0377.md
  title: Strain Hardening (Plasticity course notes)
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
- id: R0550
  resource: /references/R0550.md
  title: Tube and Sheet Metal Forming Processes and Applications (ed. G. Centeno)
- id: R0560
  resource: /references/R0560.md
  title: 3 Deformation of sheet in plane stres - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Power law hardening is an isotropic strain hardening model that relates flow stress to equivalent (effective) plastic strain through a strength coefficient K and a hardening exponent n. It is fitted from uniaxial tension data and is widely used in sheet forming calculations. The pure form predicts zero stress at zero strain, so variants with a pre-strain offset or other simple laws are used in some cases.[^R0412][^R0560][^R0132]

# Key facts

### Definition and use
- The power law is the predominant hardening law in sheet forming calculations.[^R0412]
- It fits many annealed sheets well but predicts zero stress at zero strain and does not give the initial yield stress.[^R0560]
- The pure power law gives zero strength at zero strain and so misses the initial yield stress and prior hardening.[^R0132]
- Adding a pre-strain constant epsilon0 fits materials with a definite yield stress and represents prior hardening as a shift along the strain axis.[^R0560][^R0132]
- Post-yield hardening was assumed isotropic and fitted to longitudinal tension data by taking logarithms of stress and strain.[^R0040]

### Parameter fitting
- K and n are obtained from the slope and intercept of the natural log of stress versus natural log of strain from a tensile test; n is the slope and K the intercept of that plot.[^R0132][^R0412]
- For isotropic material, effective and uniaxial curves coincide.[^R0412]
- Example fit used in the lecture: sigma = 200 eps^0.25 (MPa).[^R0132]
- For AA5182 uniaxial in-situ tests, the fit gave K about 514 to 536 MPa and n about 0.289 to 0.293 in the 0 and 90 degree orientations.[^R0106]
- Copper fit: K = 531.78 MPa with n = 0.3935; aluminum fit: K = 266.25 MPa with n = 0.3515; R2 of 0.9816 and 0.9893 respectively.[^R0550]
- Hardening parameter n was 13.51 for MB1 and 16.47 for MB2 in the power-law model (Poisson ratio 0.33, modulus 69 GPa).[^R0040]

### Typical values
- Typical strain hardening exponent N is 0.15 to 0.25 for aluminum, 0.3 to 0.35 for copper, and 0.45 to 0.55 for stainless steel.[^R0377]
- The strength coefficient K has stress units and is the true stress at natural strain of 1; representative values are 100 MPa to 1 GPa.[^R0377]
- A higher strain hardening exponent indicates material that hardens more quickly with deformation; copper's K is about 99.7% larger than aluminum's, which affects layer thickness differences.[^R0550]

### Hardening behaviour
- For power-law hardening, the tangent modulus h equals N times the secant modulus, so the work-hardening rate decreases monotonically with equivalent plastic strain.[^R0330]
- The hardening index N controls the strain at which necking starts, and forming limit strains increase with N in predicted curves.[^R0560][^R0330]

### Limitations
- Equivalent-stress scaling of the uniaxial power law changes only K, not the exponent, so it cannot predict the biaxial hardening exponent change. Models overpredict biaxial hardening, more so at higher strain.[^R0106]
- Over the fitted ranges (2 to 15 pct uniaxial and 2 to 25 pct biaxial strain), the model cannot capture biaxial hardening changes.[^R0106]

### Related simple laws
- Linear law: sigma bar = Y + P epsilon bar.[^R0412][^R0132]
- Rigid perfectly plastic model: sigma bar = Y, with no hardening; Y can be chosen so the area under the approximate curve equals the real work.[^R0412][^R0132][^R0560]
- Worked example: an aluminium alloy with sigma = 500 e^0.26 has stress 394 MPa at strain 0.40, and an equal-work flow stress Y of about 313 MPa.[^R0560]

# Equations
- Power law flow stress: $\bar{\sigma}=K\bar{\varepsilon}^{\,n}$, where $\bar{\sigma}$ is effective flow stress, $K$ is the strength coefficient (MPa), $\bar{\varepsilon}$ is effective strain and $n$ is the strain hardening exponent.[^R0412][^R0132]
- Power law in true stress form: $\sigma = K\varepsilon^n$, with $\sigma$ true stress and $\varepsilon$ true strain.[^R0106][^R0550]
- Power-law hardening with initial yield: $\sigma(\varepsilon^p) = \sigma_0 \left(\frac{\varepsilon}{\varepsilon_0}\right)^{1/n}$, where $\sigma_0$ is initial yield stress, $\varepsilon_0$ the corresponding strain and $n$ the hardening parameter.[^R0040]
- Pre-strain law: $\sigma = K(\varepsilon_0+\varepsilon)^n$, where $\varepsilon_0$ is the offset strain.[^R0560]
- Linear hardening: $\bar{\sigma}=Y+P\bar{\varepsilon}$, where $Y$ is yield strength and $P$ a hardening slope.[^R0132]
- Rigid perfectly plastic: $\bar{\sigma}=Y$, constant flow stress equal to yield strength $Y$.[^R0132]
- Equal-work constant flow stress: $Y = \frac{K\varepsilon^n}{1+n}$, evaluated at the final strain.[^R0560]

# Practical guidance
- Use the pre-strain form $\sigma = K(\varepsilon_0+\varepsilon)^n$ when the material has a definite yield stress and prior hardening must be represented.[^R0560][^R0132]
- Do not rely on equivalent-stress scaling of the uniaxial power law for biaxial hardening, since it changes only K and overpredicts biaxial hardening.[^R0106]

# Related concepts

- [effective strain](/plasticity/effective-strain.md)
- [strain hardening](/hardening_microstructure/strain-hardening.md)
- [flow stress](/plasticity/flow-stress.md)
- [prestrain](/hardening_microstructure/prestrain.md)
- [effective stress](/plasticity/effective-stress.md)
- [incremental plasticity](/plasticity/incremental-plasticity.md)
- [hardening exponent](/hardening_microstructure/hardening-exponent.md)
- [balanced biaxial tension](/plasticity/balanced-biaxial-tension.md)
- [yield stress](/plasticity/yield-stress.md)
- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [localized necking](/formability_failure/localized-necking.md)
- [deformation theory of plasticity](/plasticity/deformation-theory-of-plasticity.md)

[^R0040]: Parameter Estimation and Application of Anisotropic Yield Criteria for Cylindrical Aluminum Extrusions: Theoretical Developments and Stereo DIC Measurements (2021), p. 3, 5, 9, 17
[^R0106]: A Method for Direct Measurement of Multiaxial Stress-Strain Curves in Sheet Metal (2007), p. 4, 7
[^R0132]: Mechanics of Sheet Metal Forming, Week 3 Lecture 6: Sheet Deformation in Plane Stress (), p. 10, 11
[^R0330]: Localized necking in thin sheets (1975), p. 6, 11, 12, 13
[^R0377]: Strain Hardening (Plasticity course notes) (2014), p. 7, 8
[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 92, 93, 94
[^R0550]: Tube and Sheet Metal Forming Processes and Applications (ed. G. Centeno) (2022), p. 142, 152
[^R0560]: 3 Deformation of sheet in plane stres - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 8, 9
