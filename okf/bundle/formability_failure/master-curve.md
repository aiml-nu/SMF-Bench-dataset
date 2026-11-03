---
type: Model
title: master curve
description: Fracture toughness reference curve with a universal temperature dependence and size correction via a four-power thickness law.
tags: []
sources:
- id: R0050
  resource: /references/R0050.md
  title: 'Failure of Metals I: Brittle and Ductile Fracture'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Fracture toughness reference curve with a universal temperature dependence and size correction via a four-power thickness law.

# Key facts

- In the master curve, probability of failure scales with (B/Bo) times ((KIc - Kmin)/(Ko - Kmin)) to the fourth power, with Kmin about 20 MPa sqrt(m).[^R0050]
- The master curve scale parameter Ko depends on temperature as 30 + 70 exp[0.019(T - To)] MPa sqrt(m), where To is the temperature giving median toughness 100 MPa sqrt(m) for a 25 mm thick specimen.[^R0050]

# Equations

- $K_o = 30 + 70\exp[0.019(\theta - \theta_o)]$ — Master curve scale toughness in MPa sqrt(m); θ test temperature in C, θo reference temperature[^R0050]

# Related concepts

- [beremin model](/formability_failure/beremin-model.md)
- [size effect](/plasticity/size-effect.md)

[^R0050]: Failure of Metals I: Brittle and Ductile Fracture (2016), p. 16
