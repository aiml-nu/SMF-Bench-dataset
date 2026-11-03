---
type: Property
title: tangential stiffness ratio
description: Ratio of shear (tangential) to normal interface stiffness, theoretically dependent only on Poisson ratio in simple models, but experimentally found to increase slightly with load.
tags: []
sources:
- id: R0074
  resource: /references/R0074.md
  title: On the Interface Stiffness in Rough Contacts Using Ultrasonic Waves
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Ratio of shear (tangential) to normal interface stiffness, theoretically dependent only on Poisson ratio in simple models, but experimentally found to increase slightly with load.

# Key facts

- Several contact models (Krolikowski and Szczepek, Sherif and Kossa, Yoshioka and Scholz, Nagy) predict that the ratio of tangential to normal stiffness depends only on the Poisson ratio of the contacting materials.[^R0074]
- Experimental ratios for steel grit-blasted contacts agreed with theoretical values in a range of about 0.5 to 0.7, with an average correction factor xi of 0.7.[^R0074]
- The measured ratio rose slightly with normal pressure, suggesting factors other than Poisson ratio, such as misalignment angle, affect it.[^R0074]
- The Krolikowski and Szczepek model over-predicted the measured ratio (about 0.82), while the Yoshioka and Scholz model under-predicted it (about 0.29).[^R0074]

# Equations

- $\frac{K_\tau}{K_\sigma}=\frac{A(1-\nu)}{(2-\nu)}$ — Ratio of tangential to normal interface stiffness; A is a model coefficient (A=2 for Mindlin/Johnson elastic contact) and nu is Poisson ratio. Form is the same across models but A differs.[^R0074]
- $A=\xi^{2}\psi$ — Coefficient A in the stiffness ratio for the Baltazar model; xi and psi are correction factors for misalignment relative to shear and longitudinal directions. xi typically 0.6 to 0.8; psi about 1 for angles below 50 degrees.[^R0074]

# Related concepts

- [interfacial stiffness](/testing_characterisation/interfacial-stiffness.md)
- [poisson's ratio](/plasticity/poisson-s-ratio.md)

[^R0074]: On the Interface Stiffness in Rough Contacts Using Ultrasonic Waves (2008), p. 2, 3, 4, 6, 7, 8
