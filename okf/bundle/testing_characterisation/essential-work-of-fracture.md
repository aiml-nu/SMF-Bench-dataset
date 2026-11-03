---
type: Test Method
title: essential work of fracture
description: Method that separates the fracture work of thin ductile sheets into an essential crack-surface part and a non-essential plastic part using ligament-length tests.
tags:
- fracture toughness
- essential work of fracture
- thin sheet
- DENT specimen
- plane stress
- ligament length
sources:
- id: R0050
  resource: /references/R0050.md
  title: 'Failure of Metals I: Brittle and Ductile Fracture'
- id: R0056
  resource: /references/R0056.md
  title: Fracture mechanics based modelling of failure in advanced high strength steels
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The essential work of fracture is a method for measuring the fracture toughness of thin ductile sheets. It splits the total work of fracture into an essential part spent in the fracture process zone, which scales with fractured area, and a non-essential plastic part dissipated in the outer plastic zone, which scales with plastic volume [^R0056]. The method is mainly applied to thin sheets using self-similar pre-cracked specimens with varying ligament length [^R0056][^R0050].

# Key facts

### Separation of work terms
- Essential work is proportional to fractured area; non-essential plastic work is proportional to plastic volume [^R0056].
- Essential work We (J/m2) scales with ligament length l, while plastic work Wp (J/m3) scales with l squared, which allows the two to be separated [^R0050].
- Total work of fracture comprises intrinsic process zone work, crack tip necking work and gross plastic dissipation [^R0050].

### Evaluation
- The specific essential work of fracture is obtained by plotting specific total work of fracture against ligament length and taking the intercept of the straight-line fit with positive intercept [^R0056].

### Specimens
- Double edge notched tensile (DENT) specimens suit thin sheets because the transverse stress between notches is tensile, so no buckling occurs [^R0056].
- In the study, the 1.5 mm sheet gave a shortest ligament of 6 mm, and a 45 mm wide specimen allowed four ligament lengths up to 15 mm [^R0056].

### Validity
- The ligament must be fully yielded before crack initiation and be in plane stress [^R0056].
- Ligament length should be between 3 and 5 sheet thicknesses and not larger than the smaller of one third of specimen width and twice the plastic zone radius [^R0056].
- The method is adapted mainly to near plane-stress states and is of limited use in structural analysis unless We is related to JIc [^R0050].

### Reported result
- The measured essential work of fracture for a low alloy boron steel in fully hardened martensitic condition was 159.4 kJ/m2 [^R0056].

# Equations
- Total work of fracture: $W_f = w_e L t + w_p \beta L^2 t$, where $w_e$ is essential specific work, $w_p$ is non-essential plastic work density, $\beta$ is the plastic zone shape factor, $L$ is ligament length and $t$ is sheet thickness [^R0056].
- Work per unit ligament area: $w_f = w_e + w_p \beta L$, linear in $L$ with intercept $w_e$ [^R0056].
- Total work of fracture as function of crack extension: $\Gamma(\Delta a)=\Gamma_0+\Gamma_n+\Gamma_p$, where $\Gamma_0$ is intrinsic process zone work, $\Gamma_n$ crack tip necking work and $\Gamma_p$ gross plastic dissipation [^R0050].
- Validity range: $3t \le L \le \min(W/3, 2r_p)$, where $W$ is specimen width and $r_p$ is plastic zone radius in plane stress [^R0056].

# Related concepts

- [ductile fracture](/formability_failure/ductile-fracture.md)
- [crack growth resistance curve](/testing_characterisation/crack-growth-resistance-curve.md)
- [fracture toughness](/formability_failure/fracture-toughness.md)
- [J-integral](/formability_failure/j-integral.md)
- [plane stress](/plasticity/plane-stress.md)

[^R0050]: Failure of Metals I: Brittle and Ductile Fracture (2016), p. 24
[^R0056]: Fracture mechanics based modelling of failure in advanced high strength steels (2017), p. 3, 7
