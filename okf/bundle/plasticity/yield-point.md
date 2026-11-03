---
type: Property
title: yield point
description: The stress at which a material transitions from elastic to plastic deformation, marked by a sharp strain increase with little stress change, most distinctly in low-carbon steel.
tags:
- yield point
- yield stress
- low-carbon steel
- yield drop
- offset strain
- stress-strain curve
sources:
- id: R0064
  resource: /references/R0064.md
  title: 'Deformation and Fracture Lab Course: Anisotropic and heterogeneous behaviour during plastic deformation'
- id: R0100
  resource: /references/R0100.md
  title: Yield Surface Identification of Functional Materials and Its Evolution Reflecting Deformation History under Complex Loadings
- id: R0376
  resource: /references/R0376.md
  title: 'MMSM 1 - Handout: Plasticity and Hardening'
- id: R0417
  resource: /references/R0417.md
  title: Yield-Point Phenomenon and Plastic Bands in Ferrite–Pearlite Steels
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The yield point is the stress at which a localised transition from elastic to plastic deformation occurs, so that strain increases sharply with little or no increase in stress [^R0064][^R0376]. Among common structural materials only steel shows this distinct behaviour [^R0376]. In discontinuously yielding steels it appears as an upper yield stress peak followed by a lower yield stress, and the upper yield point is conventionally taken as the start of plastic band formation [^R0100]. Because several definitions of the onset of yielding exist and results differ, the definition used must always be stated [^R0100].

# Key facts

### Definitions
- Several definitions exist for the onset of yielding: upper and lower yield point, offset strain, double secant, thermoelastic and K-S entropy [^R0100].
- Low-carbon steel shows a physical yield point with an upper yield stress peak followed by a lower steady stress; either may be taken as the yield point depending on application [^R0100].
- The upper and lower yield stresses appear as a peak and drop in the stress-strain curve of discontinuously yielding steels [^R0100].
- Many low-carbon steels show a localised elastic-to-plastic transition producing a yield point, rather than a gradual transition [^R0064].
- Some Al-Mg alloys show serrated zig-zag flow instead of a smooth stress-strain curve [^R0064].

### Mechanisms
- Interstitial atoms such as C or N form Cottrell atmospheres around dislocations; yielding was attributed to dislocation unpinning from these atmospheres, while rapid dislocation multiplication can also produce a yield point [^R0417].
- Higher pearlite fraction provides more ferrite/cementite interfaces that emit dislocations, which reduces the yield drop [^R0417].

### Microstructure effects
- The degree of yield drop decreases as pearlite fraction increases; in the studied steels the yield drop ranged from 8.6 MPa down to 0 MPa, and the upper yield point disappeared in the 0.3C steel with 32% pearlite [^R0417].
- Decreasing ferrite grain size favours the yield drop, but pearlite (cementite) effects were strong enough to suppress the upper yield point despite the finest grain size [^R0417].

### Measurement methods
- The thermoelastic method defines yield at the stress where specimen temperature change is minimal; it is non-contact, full-field, run under adiabatic conditions, and only applicable to materials with positive thermal expansion coefficient [^R0100].
- In one thesis the offset strain method was used because it was found most reliable [^R0100].

# Equations
- Inelastic (offset) strain: $\varepsilon_{offset}=\varepsilon_{total}-\frac{\sigma}{E}$, where $\varepsilon_{total}$ is total strain, $\sigma$ is stress and $E$ is Young's modulus [^R0100].

# Practical guidance
- State the yield definition used, since results differ between methods [^R0100].
- The thesis used a 0.2% offset for uniaxial tension, and 0.001%, 0.005% and 0.01% offsets for complex stress tests on single specimens [^R0100].

# Related concepts

- [yield strength](/plasticity/yield-strength.md)
- [luders bands](/plasticity/l-ders-band.md)
- [offset strain method](/testing_characterisation/offset-strain-method.md)
- [bauschinger effect](/hardening_microstructure/bauschinger-effect.md)
- [stress strain curve](/plasticity/stress-strain-curve.md)
- [lüders phenomenon](/plasticity/l-ders-phenomenon.md)
- [pearlite](/hardening_microstructure/pearlite.md)
- [plastic band](/plasticity/plastic-band.md)
- [grain size](/hardening_microstructure/grain-size.md)

[^R0064]: Deformation and Fracture Lab Course: Anisotropic and heterogeneous behaviour during plastic deformation (2013), p. 5
[^R0100]: Yield Surface Identification of Functional Materials and Its Evolution Reflecting Deformation History under Complex Loadings (2025), p. 74, 75, 76, 77
[^R0376]: MMSM 1 - Handout: Plasticity and Hardening (), p. 1
[^R0417]: Yield-Point Phenomenon and Plastic Bands in Ferrite–Pearlite Steels (2022), p. 1, 5, 6
