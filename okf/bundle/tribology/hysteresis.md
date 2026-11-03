---
type: Phenomenon
title: hysteresis
description: Hysteresis is the path-dependent difference between loading and unloading responses in rough contacts, arising from asperity deformation and micro-slip.
tags:
- hysteresis
- friction
- contact mechanics
- asperity
- masing rules
- pre-sliding
sources:
- id: R0028
  resource: /references/R0028.md
  title: 'Characterization and Modeling of Friction and Wear: An Overview'
- id: R0074
  resource: /references/R0074.md
  title: On the Interface Stiffness in Rough Contacts Using Ultrasonic Waves
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Hysteresis describes a path-dependent response in which the unloading path differs from the loading path in a rough contact. In friction, the response is modelled by Masing rules and parallel Maxwell-slip elements. The difference is caused mainly by asperity plastic deformation and micro-slip.

# Key facts

### Origin
- Pre-sliding hysteresis arises primarily from micro-slip, the breaking of adhesive contacts, with bulk deformation losses contributing depending on the adhesive part and asperity tangential stiffness.[^R0028]
- The unloading curve follows a different path from loading, and this hysteresis indicates that most asperity plasticity occurs during first loading.[^R0074]

### Shape and dependencies
- The shape of the hysteresis function is determined by the asperity height distribution, tangential stiffness and normal stiffness of the contact.[^R0028]

### Behaviour on repeated loading
- The first loading exceeds asperity elasticity and occurs under elasto-plastic conditions; after about ten extra cycles the contact behaves elastically.[^R0074]

### Modelling
- Hysteresis with nonlocal memory can be described by Masing's rules and modelled discretely by a parallel connection of Maxwell-slip elements.[^R0028]

# Equations
No equations are given in the source notes.

# Practical guidance
- Expect the first loading cycles to be elasto-plastic, and allow for about ten extra cycles before the contact behaves elastically.[^R0074]

# Related concepts

- [asperity](/tribology/asperity.md)
- [pre-sliding regime](/tribology/pre-sliding-regime.md)
- [maxwell-slip model](/tribology/maxwell-slip-model.md)
- [rough contact](/plasticity/rough-contact.md)

[^R0028]: Characterization and Modeling of Friction and Wear: An Overview (2011), p. 2
[^R0074]: On the Interface Stiffness in Rough Contacts Using Ultrasonic Waves (2008), p. 6
