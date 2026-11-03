---
type: Model
title: wear modeling in LS-DYNA contact
description: Friction-velocity-pressure relations are defined in the LS-DYNA contact card, and wear properties are defined in a separate wear contact card so that friction can evolve as wear occurs.
tags: []
sources:
- id: R0027
  resource: /references/R0027.md
  title: Characterization and Modeling of Engineering Friction and Wear with LS-DYNA
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Friction-velocity-pressure relations are defined in the LS-DYNA contact card, and wear properties are defined in a separate wear contact card so that friction can evolve as wear occurs.

# Key facts

- In LS-DYNA, friction relationships with normal stress and linear velocity are defined in the *CONTACT card, and wear properties are defined using *CONTACT_ADD_WEAR.[^R0027]
- Parametric crash studies showed that wear and friction properties influence results most in models with large relative motion.[^R0027]

# Related concepts

- [friction coefficient](/tribology/friction-coefficient.md)
- [wear](/tribology/wear.md)
- [headform impact test](/testing_characterisation/headform-impact-test.md)

[^R0027]: Characterization and Modeling of Engineering Friction and Wear with LS-DYNA (2017), p. 1
