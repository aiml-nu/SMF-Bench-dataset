---
type: Model
title: statistically similar representative volume element
description: A reduced-complexity representative volume element that keeps the statistical morphology of a random two-phase microstructure while lowering the computational cost of homogenization.
tags:
- rve
- ssrve
- multiscale
- fe2
- dual-phase steel
- homogenization
sources:
- id: R0014
  resource: /references/R0014.md
  title: 'Plasticity and Beyond: Microstructures, Crystal-Plasticity and Phase Transitions (CISM course flyer)'
- id: R0055
  resource: /references/R0055.md
  title: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
A statistically similar representative volume element (SSRVE) is a simplified RVE that is much less complex than a usual random RVE but retains the statistical features of a random microstructure. It is built to reduce the computational cost of direct homogenization of random microstructures. In the reported work it is a reduced-complexity model for two-phase steels used in FE2 multiscale simulation, constructed by matching statistical morphology measures [^R0014][^R0055].

# Key facts

### Construction and statistical matching
- For dual-phase steel, SSRVEs match the volume fraction, spectral density and lineal-path function of the real microstructure [^R0055].
- SSRVEs reduce the discretisation degrees of freedom by about a factor of 50 compared with the target structure [^R0055].

### Mechanical accuracy
- The SSRVE with three inclusions gave the best mechanical match in three virtual tests, with an overall mechanical error of about 1.05 percent [^R0055].
- Three-dimensional SSRVEs built from 3D EBSD reconstructions gave less accurate mechanical responses than the 2D case in first results [^R0055].

### Computational benefit
- Using an SSRVE instead of the full microstructure in an FE2 simulation of a radially loaded disc reduced computation time by a factor of about 200 [^R0055].

# Equations
No equations are given in the notes.

# Practical guidance
- Use an SSRVE in place of the full random microstructure when FE2 cost is prohibitive, matching volume fraction, spectral density and lineal-path function [^R0055].
- The three-inclusion SSRVE was the best-performing configuration in the reported virtual tests [^R0055].
- Expect 3D SSRVEs from EBSD reconstructions to be less accurate than 2D ones in first results, so validate carefully [^R0055].

# Related concepts

- [FE2 method](/process_design_simulation/fe2-method.md)
- [dual phase steel](/hardening_microstructure/dual-phase-steel.md)
- [fe2 multiscale method](/process_design_simulation/fe2-multiscale-method.md)
- [martensite](/hardening_microstructure/martensite.md)

[^R0014]: Plasticity and Beyond: Microstructures, Crystal-Plasticity and Phase Transitions (CISM course flyer) (2011), p. 2
[^R0055]: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings (2012), p. 12, 13
