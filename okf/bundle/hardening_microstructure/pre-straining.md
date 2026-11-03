---
type: Operation
title: pre-straining
description: Deliberate plastic deformation applied before subsequent forming, aging, or testing, which alters dislocation density, strength, ductility, and forming limits.
tags:
- pre-straining
- work hardening
- aging
- forming limit
- flow stress
- dislocations
aliases:
- pre straining
sources:
- id: R0100
  resource: /references/R0100.md
  title: Yield Surface Identification of Functional Materials and Its Evolution Reflecting Deformation History under Complex Loadings
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Pre-straining is deliberate plastic deformation applied to a material before subsequent processing, aging, or testing. It changes dislocation density, texture, and strength, and in sheet forming it shifts the forming limit curve and can be modelled as an offset in the flow stress law. Its effects depend on the strain level, the loading mode, and the alloy.

# Key facts

### Strength and ductility
- Pre-straining increases dislocation density and work hardening, raising yield strength while generally reducing ductility. [^R0100]
- In 316H stainless steel, 8% room-temperature pre-compression increased tensile yield stress at 550 C from 177 MPa to 259 MPa (about 50%), while UTS and Young's modulus were nearly unchanged and failure strain decreased. [^R0100]

### Aging response
- In AA2219, 3% tensile pre-strain raised tensile yield strength by about 39% and UTS by about 13% before aging. [^R0100]
- In AA2219, gains beyond 9% pre-strain were marginal, and 15% caused a slight decline due to precipitate-free zones and precipitate coarsening. [^R0100]
- Excessive pre-strain can create precipitate-free zones and coarsened precipitates that reduce the dislocation-pinning effect, so an optimal pre-strain level exists. [^R0100]
- In a Mg-Gd-Nd-Zr alloy, pre-stretching accelerated age hardening: peak aging time fell from 64 h (0% pre-stretch) to 24-32 h at 5-10% pre-stretch, because dislocations and twins act as heterogeneous nucleation sites. [^R0100]

### Forming limits
- Uniaxial pre-strain shifts the plane strain point and slightly raises the forming limit curve, whereas equi-biaxial pre-strain shifts the plane strain point toward the right side of the diagram. [^R0412]
- Pre-strain reduces the instability (necking) strain, since the pre-strain offset is subtracted in the hardening law. [^R0412]

# Equations
- $\sigma = K(\epsilon_0 + \bar{\epsilon})^n$, where $\sigma$ is flow stress, $K$ is the strength coefficient, $n$ is the hardening exponent, $\epsilon_0$ is the pre-strain, and $\bar{\epsilon}$ is the effective strain. [^R0412]

# Practical guidance
- Pre-strain should be limited so that some formability remains; the forming limit should not be fully exhausted before the actual forming. [^R0412]
- For aging treatments, an optimal pre-strain level exists, since gains beyond a certain level (about 9% in AA2219) are marginal and excessive values degrade response. [^R0100]

# Related concepts

- [work hardening](/hardening_microstructure/work-hardening.md)
- [dislocation density](/hardening_microstructure/dislocation-density.md)
- [yield surface](/plasticity/yield-surface.md)
- [twinning](/hardening_microstructure/twinning.md)
- [precipitation hardening](/hardening_microstructure/precipitation-hardening.md)
- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [strain hardening exponent](/hardening_microstructure/strain-hardening-exponent.md)
- [necking](/formability_failure/necking.md)

[^R0100]: Yield Surface Identification of Functional Materials and Its Evolution Reflecting Deformation History under Complex Loadings (2025), p. 56, 58, 62, 63, 64, 70
[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 172, 173, 175
