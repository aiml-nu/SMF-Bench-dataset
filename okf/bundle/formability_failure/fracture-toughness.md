---
type: Property
title: fracture toughness
description: Material resistance to crack initiation and growth, expressed as critical energy release rate Gc or stress intensity, and dependent on porosity, strain hardening, thickness and yield stress.
tags:
- fracture toughness
- ductile fracture
- crack growth
- phase field
- AHSS
- plane strain
sources:
- id: R0050
  resource: /references/R0050.md
  title: 'Failure of Metals I: Brittle and Ductile Fracture'
- id: R0056
  resource: /references/R0056.md
  title: Fracture mechanics based modelling of failure in advanced high strength steels
- id: R0113
  resource: /references/R0113.md
  title: Phase field modeling of the defect evolution and failure
- id: R0311
  resource: /references/R0311.md
  title: Residual stress and its role in failure
- id: R0374
  resource: /references/R0374.md
  title: High strain rate properties of metals and alloys
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Fracture toughness is the resistance of a material to crack initiation and crack extension. For ductile metals it is set by void nucleation, growth and coalescence near the crack tip, and by linking of the first row of voids with the crack tip. It can be expressed as a critical energy release rate Gc or as a critical stress intensity. [^R0050][^R0113]

# Key facts

### Microstructure and material
- Fracture toughness of ductile metals decreases as initial porosity increases, and the effect depends on the strain hardening exponent n. [^R0050]
- Void nucleation plays a minor role in setting the initiation toughness JIc, in contrast with its larger role in setting ductility. [^R0050]
- Toughness usually decreases with increasing yield stress, but metallurgical yield-stress increases are often accompanied by reduced strain hardening, which lowers toughness; these counteracting trends occur in precipitation-hardened aluminum alloys. [^R0050]
- Most microstructural strengthening that raises yield stress without changing strain hardening reduces fracture toughness, including the effects of higher strain rate and lower temperature. [^R0374]
- Fracture toughness of ferritic steel decreases with increasing temperature in the upper shelf region, associated with thermal softening. [^R0050]
- Resistance to crack growth decreases when yield stress rises without matching gains in fracture stress. [^R0050]

### Thickness and constraint
- Thin sheets dissipate more energy than thick specimens because of larger local plastic strains at lower triaxiality, raising apparent toughness. [^R0050]
- Toughness of thin sheets increases with the thickness-dependent near-plane-stress contribution; the plane stress steady-state toughness can be about three times the plane strain value. [^R0050]
- Plane strain fracture toughness is smaller than plane stress toughness because constraint reduces the plastic zone size. [^R0311]
- Plane strain can be assumed when B > 2.5(KIc/σy)^2. [^R0311]
- The critical energy release rate is a true material property, and the effective modulus differs between plane stress and plane strain. [^R0113]

### Crack growth criteria
- Griffith's criterion states a crack grows only when the energy release rate equals or exceeds the fracture toughness; stable crack growth occurs when the energy release rate does not exceed it. [^R0113]
- In the phase field damage model, Gc determines the energy needed during crack propagation, while the onset of propagation is set only by Gc. These two statements are both given in the notes and are consistent in the phase field context. [^R0113]
- Soda glass with toughness about 1 MPa·m^1/2 fails at 50 MPa in tension with ~0.3 mm edge cracks; -100 MPa surface residual stress raises this to 150 MPa. [^R0311]

### Calibration and values
- For PMMA calibrated by SENT tests, Gc = 418 J/m^2 with l0 = 36 micrometres, giving a stress intensity factor of about 1.07 MPa sqrt(m). [^R0113]
- In a composite interlayer study, the matrix PMMA toughness Gc = 480 J/m^2 with l0 = 0.3 micrometres was used and judged reasonable for PMMA at room temperature. [^R0113]
- Gc and l0 are calibrated from the ratio Gc/(4 l0) = 2.9 MPa from uniaxial dog-bone tests, and the SENT fit satisfies the same ratio. [^R0113]

### AHSS
- Fracture toughness controls crack propagation, so its evolution can be used to evaluate loading and deformation of AHSS components, including notched or cracked parts not captured by smooth tensile elongation. [^R0056]
- For thin ductile AHSS, toughness can be measured by essential work of fracture or J-integral. Many studies found good agreement between Jc and essential work of fracture we for thin sheets. [^R0056]
- High strength (above 800 MPa) combined with modest ductility promotes crack nucleation at edge irregularities near punched and trimmed regions. This points to a defect tolerant design approach instead of the ductile design used for conventional steels. [^R0056]

### Modelling
- Several modelling approaches exist to predict fracture toughness and simulate ductile tearing in ductile metals. [^R0050]

# Equations
- $J_{Ic}=\alpha_n \sigma_0 X_0$: simple estimate of initiation toughness, where $\alpha_n$ is the Shih factor, $\sigma_0$ the initial yield stress and $X_0$ the void spacing. [^R0050]
- $J_{Ic}=\beta_M \sigma_0 X_0 \ln\left(\frac{R}{R_0}\right)_c$: Mudry-Pineau estimate, where $(R/R_0)_c$ is the critical void growth ratio and $\beta_M$ is typically 4. [^R0050]
- $\frac{\Gamma_0}{\sigma_0 X_0}=F\left(n,\frac{\sigma_0}{E},\nu,f_0,w_0,\chi_0\right)$: dimensional scaling of toughness $\Gamma_0$ with yield stress, strain hardening exponent $n$, initial void volume fraction $f_0$ and void shape parameters. [^R0050]
- $G_c=\frac{K_{IC}^2}{E'}$: critical energy release rate from Mode I toughness $K_{IC}$ and effective modulus $E'$ (E for plane stress, $E/(1-\nu^2)$ for plane strain). [^R0113]
- $K_{Ic}=Y\sigma_\infty\sqrt{\pi a_c}$: critical stress intensity for crack growth, where $Y$ is the geometry factor (near 1), $\sigma_\infty$ the far-field stress and $a_c$ the critical crack length. [^R0311]

# Practical guidance
- For high-strength AHSS with modest ductility, use a defect tolerant design approach based on fracture toughness rather than ductile-only design, since edge irregularities near punched and trimmed regions can nucleate cracks. [^R0056]

# Related concepts

- [J-integral](/formability_failure/j-integral.md)
- [phase field damage model](/formability_failure/phase-field-damage-model.md)
- [strain hardening exponent](/hardening_microstructure/strain-hardening-exponent.md)
- [stress triaxiality](/formability_failure/stress-triaxiality.md)
- [ductile fracture by void growth and coalescence](/formability_failure/ductile-fracture-by-void-growth-and-coalescence.md)
- [crack tip opening displacement](/formability_failure/crack-tip-opening-displacement.md)
- [necking](/formability_failure/necking.md)
- [void nucleation](/formability_failure/void-nucleation.md)
- [mnS inclusion anisotropy in fracture](/hardening_microstructure/mns-inclusion-anisotropy-in-fracture.md)
- [essential work of fracture](/testing_characterisation/essential-work-of-fracture.md)
- [advanced high strength steel](/hardening_microstructure/advanced-high-strength-steel.md)
- [edge cracking](/formability_failure/edge-cracking.md)

[^R0050]: Failure of Metals I: Brittle and Ductile Fracture (2016), p. 37, 38, 70, 71, 72, 141, 142
[^R0056]: Fracture mechanics based modelling of failure in advanced high strength steels (2017), p. 1, 2, 7
[^R0113]: Phase field modeling of the defect evolution and failure (2016), p. 13, 24, 58, 91, 92, 93, 105
[^R0311]: Residual stress and its role in failure (2007), p. 32, 33, 34
[^R0374]: High strain rate properties of metals and alloys (2008), p. 12
