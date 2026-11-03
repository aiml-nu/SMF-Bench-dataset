---
type: Property
title: tool pressure
description: Contact pressure from the die or punch on the sheet, which lowers flow stress and affects when strain localizes in a neck.
tags:
- tool pressure
- necking
- limit strain
- flow stress
- strain localization
- sheet forming
sources:
- id: R0455
  resource: /references/R0455.md
  title: Friction and Lubrication in Sheet Metal Forming
- id: R0456
  resource: /references/R0456.md
  title: Drawbead Forces in Sheet Metal Forming
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Tool pressure is the contact pressure exerted by the die or punch on the sheet during forming. It initially lowers the tensile flow stress of the sheet. Its behaviour inside a developing neck determines whether strain localization is delayed or accelerated.

# Key facts

### Effect on flow stress and necking
- Tool pressure initially lowers the tensile flow stress.[^R0456]
- As a neck forms, local tool pressure drops, so the neck strengthens relative to surrounding areas and strain concentration is delayed.[^R0456]
- Reduction of tool pressure in the neck as necking proceeds strengthens the neck relative to surrounding areas, delaying strain concentration and increasing limit strain.[^R0455]

### Concentrated pressure
- Tool pressure concentrated over a width very small compared with sheet thickness can initiate and accelerate strain localization.[^R0455]
- Tool pressure concentrated in a small area narrower than the sheet thickness can trigger and accelerate strain localization.[^R0456]

# Related concepts

- [limit strain](/formability_failure/limit-strain.md)
- [strain localization](/formability_failure/strain-localization.md)
- [friction](/tribology/friction.md)
- [tool friction](/tribology/tool-friction.md)
- [necking](/formability_failure/necking.md)

[^R0455]: Friction and Lubrication in Sheet Metal Forming (1978), p. 227
[^R0456]: Drawbead Forces in Sheet Metal Forming (1978), p. 227
