---
type: Test Method
title: uniaxial tension test
description: Uniaxial tension test measures stress-strain response of sheet or bar specimens to obtain yield, hardening, strength, ductility and anisotropy data.
tags:
- tensile test
- uniaxial tension
- stress-strain
- anisotropy
- formability
- sheet metal
sources:
- id: R0040
  resource: /references/R0040.md
  title: 'Parameter Estimation and Application of Anisotropic Yield Criteria for Cylindrical Aluminum Extrusions: Theoretical Developments and Stereo DIC Measurements'
- id: R0046
  resource: /references/R0046.md
  title: An Evolutionary Yield Function Model Based on Plastic Work and Non-Associated Flow Rule
- id: R0100
  resource: /references/R0100.md
  title: Yield Surface Identification of Functional Materials and Its Evolution Reflecting Deformation History under Complex Loadings
- id: R0126
  resource: /references/R0126.md
  title: A plane stress anisotropic plastic flow theory for orthotropic sheet metals
- id: R0327
  resource: /references/R0327.md
  title: Mechanical Metallurgy of Flat-Rolled Metal Products (Chapter 1) in Handbook of Metalforming Processes
- id: R0502
  resource: /references/R0502.md
  title: 'Thermo-mechanical sheet metal forming of aero engine components in Ti-6Al-4V, Part 1: Material characterisation'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The uniaxial tension test pulls a specimen at a controlled strain rate until fracture and records force and elongation. Engineering stress and strain are computed from the initial cross-section and gauge length, and can be converted to true stress and strain. Tests at several angles to the rolling direction characterise sheet anisotropy. [^R0100][^R0327][^R0040]

# Key facts

### Specimen and test conditions
- Standard tensile specimens with a 6 mm gauge diameter were tested at a constant strain rate of 0.005 s-1 at room temperature (23 °C), each test repeated three times. [^R0100]
- Dog-bone specimens with a reduced gauge section concentrate deformation and failure in the gauge length and keep stress uniform. [^R0100]
- The standard flat specimen has a 2.000 in (50.8 mm) gauge length and 0.500 in (12.7 mm) width and is pulled at constant strain rate to fracture. [^R0327]
- Radial dog-bone specimens had a 10 mm gage length due to the small bar diameter. [^R0040]
- Specimens were extracted at 0, 45 and 90 degrees to the radial reference direction and along the longitudinal direction to determine orientation-dependent yield stresses. [^R0040]
- Q&P 980 steel was tested to ASTM E8M at 10 mm/min grip speed (about 0.0024/s engineering strain rate) at 0 to 90 degrees to the rolling direction, with DIC strain measurement. [^R0046]
- Niobium sheet was tested to ASTM E517 at 0.25 mm/s grip speed (about 0.01/s engineering strain rate) at 0, 22.5, 45, 67.5 and 90 degrees to the rolling direction. [^R0046]
- Room temperature tension tests were run at 0.003 s-1 to 0.2% strain, then at 0.009 s-1 until rupture, with strain measured optically by ARAMIS, sampling at 6 Hz. [^R0502]
- Hot tension tests at 250, 400 and 560 °C were run at 0.05 s-1 after heating to target within 30 s and holding 10 s. [^R0502]

### Stress and strain definitions
- Engineering stress and strain are computed from the initial cross-section and gauge length to remove the effect of changing specimen geometry. [^R0100]
- True stress is engineering stress times (1 + engineering strain), and true strain is ln(1 + engineering strain); true stress exceeds engineering stress increasingly with plastic strain. [^R0327]
- At large strains (above about 10%) the difference between true and engineering stress is large, while below about 1% it is negligible. [^R0327]

### Rate and anisotropy
- Strain rate sensitivity is indicated: tension at 0.009 s-1 and 0.05 s-1 at room temperature gave different curves. [^R0502]
- Uniaxial tests at 0, 45 and 90 degrees from the rolling direction are the most commonly used because they are simple and accurate for determining anisotropic parameters. [^R0126]
- Power-law hardening constants are determined by least-square fitting of stress-strain data at plastic strains of a few percent and above. [^R0126]

# Equations
- Engineering to true conversion: $\sigma = \sigma_{eng}(1+\varepsilon_{eng})$ and $\varepsilon = \ln(1+\varepsilon_{eng})$, where $\sigma$ is true stress, $\sigma_{eng}$ engineering stress, $\varepsilon$ true strain and $\varepsilon_{eng}$ engineering strain. [^R0040]
- Engineering stress: $\sigma_{eng}=\frac{F}{A_0}$ with $A_0=\frac{\pi D_0^2}{4}$, where $F$ is axial force, $A_0$ initial gauge area and $D_0$ initial diameter. [^R0100]
- Engineering strain: $\varepsilon_{eng}=\frac{\delta}{l_0}$ with $\delta=l-l_0$, where $\delta$ is elongation, $l_0$ initial gauge length and $l$ current length. [^R0100]
- True strain: $e = \ln\frac{l}{l_0} = \ln(1+e_n)$, where $l$ is instantaneous gauge length and $e_n$ engineering strain. [^R0327]
- True stress: $\sigma = s\,(1+e)$, where $s$ is engineering stress and $e$ engineering strain, assuming volume conservation. [^R0327]

# Practical guidance
- Use the engineering-to-true conversion when plastic strain is large; below about 1% strain the difference is negligible. [^R0327]
- Test at 0, 45 and 90 degrees to the rolling direction to obtain anisotropy parameters. [^R0126]

# Related concepts

- [anisotropy](/plasticity/anisotropy.md)
- [stereo digital image correlation](/testing_characterisation/stereo-digital-image-correlation.md)
- [power law hardening](/hardening_microstructure/power-law-hardening.md)
- [r-value](/plasticity/r-value.md)
- [yield stress](/plasticity/yield-stress.md)
- [yield strength](/plasticity/yield-strength.md)
- [stress strain curve](/plasticity/stress-strain-curve.md)
- [engineering stress](/plasticity/engineering-stress.md)
- [plastic strain ratio](/plasticity/anisotropy-coefficient-r.md)
- [equal biaxial tension test](/testing_characterisation/equal-biaxial-tension-test.md)
- [engineering strain](/plasticity/engineering-strain.md)
- [true stress](/plasticity/true-stress.md)

[^R0040]: Parameter Estimation and Application of Anisotropic Yield Criteria for Cylindrical Aluminum Extrusions: Theoretical Developments and Stereo DIC Measurements (2021), p. 8, 14
[^R0046]: An Evolutionary Yield Function Model Based on Plastic Work and Non-Associated Flow Rule (2019), p. 4
[^R0100]: Yield Surface Identification of Functional Materials and Its Evolution Reflecting Deformation History under Complex Loadings (2025), p. 77, 78, 79
[^R0126]: A plane stress anisotropic plastic flow theory for orthotropic sheet metals (2006), p. 9, 10, 11
[^R0327]: Mechanical Metallurgy of Flat-Rolled Metal Products (Chapter 1) in Handbook of Metalforming Processes (1999), p. 36, 37, 38
[^R0502]: Thermo-mechanical sheet metal forming of aero engine components in Ti-6Al-4V, Part 1: Material characterisation (2013), p. 4, 8
