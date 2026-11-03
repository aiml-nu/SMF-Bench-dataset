---
type: Model
title: finite difference wave model
description: One-dimensional explicit finite difference model of shear wave propagation with a stick-slip boundary at the contact, used to compute contact nonlinearity.
tags: []
sources:
- id: R0025
  resource: /references/R0025.md
  title: Measuring Friction at an Interface Using Nonlinear Ultrasonic Response
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

One-dimensional explicit finite difference model of shear wave propagation with a stick-slip boundary at the contact, used to compute contact nonlinearity.

# Key facts

- The one-dimensional finite difference model agreed well with an analytical solution, validating its use for nonlinearity generation at a frictional interface.[^R0025]
- The model treats the contact as a flat smooth plane, which explains part of the difference from experiments on rough surfaces that contact at asperities.[^R0025]
- The model uses a Courant number CFL = c dt/dx below unity for stability and a 1 MHz source with a Gaussian window.[^R0025]

# Equations

- $\mathrm{CFL}=\frac{c\,\Delta t}{\Delta x}<1$ — Stability condition of the explicit scheme; c is shear wave speed, dt the time step, dx the space step.[^R0025]
- $c=\sqrt{G/\rho},\quad G=\frac{E}{2(1+\nu)}$ — Shear wave speed from shear modulus G, density rho, Young's modulus E and Poisson's ratio nu (aluminium values used: E=70 GPa, nu=0.3, rho=2700 kg/m3).[^R0025]

# Related concepts

- [contact harmonic generation](/testing_characterisation/contact-harmonic-generation.md)
- [stick-slip](/tribology/stick-slip.md)

[^R0025]: Measuring Friction at an Interface Using Nonlinear Ultrasonic Response (2018), p. 236, 237, 238, 249, 250
