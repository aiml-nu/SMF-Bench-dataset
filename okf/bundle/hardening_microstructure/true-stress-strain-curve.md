---
type: Property
title: true stress-strain curve
description: A plot of true stress against true strain, using instantaneous dimensions, used to describe elastic and plastic behaviour and extract the n-value and flow behaviour.
tags:
- true stress
- true strain
- stress-strain
- strain hardening
- flow curve
- sheet metal
aliases:
- true stress strain curve
sources:
- id: R0369
  resource: /references/R0369.md
  title: Determination of Strain-hardening Exponent, n-value (Practical 5)
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The true stress-strain curve plots true stress against true strain, with stress and strain based on instantaneous dimensions rather than initial dimensions. It is obtained from engineering data up to uniform elongation (UTS) and shows an elastic region and a plastic region. It is used to extract the n-value and flow behaviour of the material.

# Key facts

### Basis and derivation
- Engineering stress-strain data are based on initial dimensions and do not represent the actual deformation state; true stress-strain uses instantaneous dimensions. [^R0412]
- Because metals deform plastically at nearly constant volume, true stress can be computed from the load-extension curve between first yielding and maximum load. [^R0412]

### Shape and range of validity
- The true stress-strain curve always shows an increasing trend, unlike the engineering curve, which falls after necking begins. [^R0412]
- The true stress-strain curve is normally used only up to uniform elongation. [^R0412]
- On log scales, the curve consists of two approximately straight lines: an elastic line where Hooke's law holds with constant modulus, and a plastic line describing strain hardening. [^R0369]

### Plastic fitting
- A power-law fit describes the plastic portion well when the elastic region is ignored. [^R0369]

# Equations
- Elastic region (Hooke's law): $\sigma = E\varepsilon$, where $\sigma$ is true stress, $E$ is the elastic modulus and $\varepsilon$ is true strain. [^R0369]
- True stress: $\sigma = \frac{P\,l}{A_0\,l_0} = S(1+e)$, where $\sigma$ is true stress, $P$ is load, $A_0$ is initial area, $l_0$ is initial gauge length, $l$ is instantaneous gauge length, $S$ is engineering stress and $e$ is engineering strain; this includes the constant-volume area correction. [^R0412]
- True strain: $\varepsilon = \ln\frac{l}{l_0} = \ln(1+e)$, where $\varepsilon$ is true strain, $l$ is instantaneous gauge length, $l_0$ is initial gauge length and $e$ is engineering strain. [^R0412]

# Related concepts

- [strain hardening exponent](/hardening_microstructure/strain-hardening-exponent.md)
- [elastic modulus](/plasticity/elastic-modulus.md)
- [strength coefficient](/hardening_microstructure/strength-coefficient.md)

[^R0369]: Determination of Strain-hardening Exponent, n-value (Practical 5) (), p. 2, 3
[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 18, 19, 20
