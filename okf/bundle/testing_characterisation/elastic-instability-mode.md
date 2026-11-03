---
type: Model
title: elastic instability mode
description: Dynamical eigenmodes of the elastic response, obtained by SVD/Arnoldi analysis of surface strain image sequences at small strain, used as microstructural fingerprints of inelastic (plastic/damage) tendencies.
tags: []
sources:
- id: R0002
  resource: /references/R0002.md
  title: Microstructural Inelastic Fingerprints and Data-Rich Predictions of Plasticity and Damage in Solids
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Dynamical eigenmodes of the elastic response, obtained by SVD/Arnoldi analysis of surface strain image sequences at small strain, used as microstructural fingerprints of inelastic (plastic/damage) tendencies.

# Key facts

- Elastic instability modes (EIMs) are computed from surface strain image sequences recorded at small total strain (up to about 2%) and represent the physically predominant perturbations to the elastic response.[^R0002]
- EIMs are obtained by reduced singular value decomposition of the snapshot matrix followed by eigen-decomposition, with rank r = 8 kept in the work; the dominant singular mode usually captures the instability (e.g. damage at the notch).[^R0002]
- Eigenvalues with positive real part of the logarithm indicate a finite instability growth rate, while an imaginary part indicates an additional oscillatory response.[^R0002]

# Equations

- $\tilde{J}_N = Y X^{\dagger}$ — Least-squares, minimum-norm estimate of the one-step evolution operator from snapshot matrices X (current strain step) and Y (next step); X^dagger is the Moore-Penrose pseudo-inverse.[^R0002]
- $\tilde{\phi}(\epsilon)=\sum_{k=1}^{r} b_k(0)\psi_k(\epsilon)e^{\ln\mu_k \epsilon/\Delta\epsilon}$ — Low-rank reconstruction of the strain-dependent field from modes psi_k, initial coefficients b_k(0) and eigenvalues mu_k; Delta epsilon is the strain increment.[^R0002]

# Related concepts

- [stability of elasticity analysis](/testing_characterisation/stability-of-elasticity-analysis.md)
- [microstructural fingerprint](/testing_characterisation/microstructural-fingerprint.md)
- [damage](/formability_failure/damage.md)

[^R0002]: Microstructural Inelastic Fingerprints and Data-Rich Predictions of Plasticity and Damage in Solids (2020), p. 1, 2, 4, 5, 7
