---
type: Model
title: mixed lubrication friction model
description: Simple model splitting normal load between asperity contact and lubricant pressure, giving friction as a function of the dimensionless parameter H*.
tags: []
sources:
- id: R0459
  resource: /references/R0459.md
  title: Tribology of flat contacts and its application in deep drawing
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Simple model splitting normal load between asperity contact and lubricant pressure, giving friction as a function of the dimensionless parameter H*.

# Key facts

- In sheet metal forming, with contact fraction alpha much less than 1, the coefficient of friction is linear in H* under mixed lubrication.[^R0459]
- Under hydrodynamic lubrication the coefficient of friction is proportional to the square root of H, and under mixed lubrication it is linear in H, i.e. proportional to the square of the roughness height.[^R0459]
- Friction tests on steel suggest H0* of about 1000 1/m, giving Lambda of the order of 1 mm.[^R0459]

# Equations

- $\mu=\mu_0\left(1-\frac{H}{H_0}\right)$ — Mixed-lubrication Stribeck friction; mu0 boundary friction, H Stribeck parameter, H0 transition value.[^R0459]
- $\mu=C\,H^{1/2}$ — Hydrodynamic-lubrication friction; C fitted constant.[^R0459]
- $H=\frac{\eta V}{P}$ — Stribeck parameter: lubricant viscosity times speed divided by normal pressure.[^R0459]

# Related concepts

- [stribeck curve](/tribology/stribeck-curve.md)
- [asperity flattening](/tribology/asperity-flattening.md)
- [hydrodynamic pressure in a flat gap](/tribology/hydrodynamic-pressure-in-a-flat-gap.md)

[^R0459]: Tribology of flat contacts and its application in deep drawing (1997), p. 114, 115, 116, 123
