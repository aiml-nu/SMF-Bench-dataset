---
type: Property
title: dynamic yield strength
description: Dynamic yield strength is the average flow strength of a material under high-rate deformation, such as during impact.
tags:
- dynamic yield strength
- flow stress
- high strain rate
- impact
- coefficient of restitution
- titanium
sources:
- id: R0366
  resource: /references/R0366.md
  title: At extreme strain rates, pure metals thermally harden while alloys thermally soften
- id: R0374
  resource: /references/R0374.md
  title: High strain rate properties of metals and alloys
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Dynamic yield strength is the flow stress of a material under rapid deformation. In impact work it is the average strength of a substrate over the impact duration, and it can be obtained by fitting coefficient-of-restitution data with a plastic impact model. The term was proposed by Taylor as a named quantity for this flow stress [^R0374].

# Key facts
- Fitting uses a single parameter in the Wu et al. parabolic plastic impact model, which yields the average substrate strength over the impact duration [^R0366].
- Taylor proposed the designation dynamic yield strength for flow stress under rapid deformation [^R0374].
- For titanium at 20 degrees C, the 99.99% Ti dynamic strength was 776 MPa [^R0366].
- For titanium at 20 degrees C, the CP-Ti dynamic strength was 1029 MPa [^R0366].

# Equations
- $\sigma_{dyn}$: dynamic yield strength (flow stress under high-rate deformation), obtained as the single fitted parameter of the Wu et al. parabolic plastic impact model [^R0366].

# Related concepts

- [coefficient of restitution](/testing_characterisation/coefficient-of-restitution.md)
- [microparticle impact testing](/testing_characterisation/microparticle-impact-testing.md)
- [taylor solid cylinder impact test](/testing_characterisation/taylor-solid-cylinder-impact-test.md)

[^R0366]: At extreme strain rates, pure metals thermally harden while alloys thermally soften (2025), p. 2, 3, 15
[^R0374]: High strain rate properties of metals and alloys (2008), p. 4
