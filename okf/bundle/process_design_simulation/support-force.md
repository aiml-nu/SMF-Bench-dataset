---
type: Property
title: support force
description: Force applied by the supporting tool to the sheet back during duplex forming, used to reduce geometric deviation.
tags: []
sources:
- id: R0265
  resource: /references/R0265.md
  title: Automated parameterization of local support at every toolpath point in robot-based incremental sheet forming
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Force applied by the supporting tool to the sheet back during duplex forming, used to reduce geometric deviation.

# Key facts

- Support forces below about 100 N have a negligible effect, while forces above about 500 N lose the support effect because the tool actively participates in forming.[^R0265]
- On the supporting robot a constant support force is maintained using force/torque measurement data processed in real time.[^R0265]

# Related concepts

- [duplex incremental forming](/process_design_simulation/duplex-incremental-forming.md)
- [support angle](/process_design_simulation/support-angle.md)
- [geometric deviation](/quality_defects/geometric-deviation.md)

[^R0265]: Automated parameterization of local support at every toolpath point in robot-based incremental sheet forming (2019), p. 3, 5
