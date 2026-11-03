---
type: Property
title: blank thickness
description: Sheet thickness of the blank, which governs its resistance to wrinkling and the contact pressure developed during forming.
tags:
- blank thickness
- wrinkling
- spinning
- plastic moment
- contact pressure
- sheet metal
sources:
- id: R0387
  resource: /references/R0387.md
  title: Investigation of wrinkling failure mechanics in metal spinning by Box-Behnken design of experiments using finite element method
- id: R0463
  resource: /references/R0463.md
  title: Contact pressure evolution and its relation to wear in sheet metal forming
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Blank thickness is the sheet thickness of the workpiece blank used in spinning. It controls the blank's bending stiffness and plastic moment, which in turn affect wrinkling resistance. Its influence on contact pressure is also reported.

# Key facts
### Wrinkling
- Increasing blank thickness increased time to wrinkling failure in all but 4 of 12 model pairs [^R0387]
- Thinner blanks wrinkle sooner because their plastic moment is smaller [^R0387]
- Thicker blanks resist wrinkling because of their higher plastic moment [^R0387]

### Contact pressure
- Blank thickness produces an approximately linear increase in both peak contact pressures, with similar percentage changes [^R0463]
- Increasing sheet thickness raises contact pressure almost linearly through increased bending stiffness [^R0463]

# Equations
- Plastic moment scales with thickness squared: $M_p \propto t^2$, where $M_p$ is the plastic moment and $t$ is the blank thickness [^R0387]

# Practical guidance
- Thicker blanks are more resistant to wrinkling, whereas thinner blanks wrinkle sooner [^R0387]

# Related concepts

- [wrinkling failure](/formability_failure/wrinkling-failure.md)
- [plastic hinge](/formability_failure/plastic-hinge.md)
- [bend ratio](/springback_residual/bend-radius-to-thickness-ratio.md)
- [yield strength](/plasticity/yield-strength.md)
- [contact pressure](/tribology/contact-pressure.md)

[^R0387]: Investigation of wrinkling failure mechanics in metal spinning by Box-Behnken design of experiments using finite element method (2015), p. 15
[^R0463]: Contact pressure evolution and its relation to wear in sheet metal forming (2008), p. 8
