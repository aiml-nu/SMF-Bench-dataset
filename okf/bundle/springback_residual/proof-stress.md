---
type: Property
title: proof stress
description: Proof stress is the stress that produces a specified small plastic strain, used as a yield measure when yield is not sharply defined.
tags:
- proof stress
- yield stress
- offset strain
- stress-strain curve
- yield definition
sources:
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
- id: R0556
  resource: /references/R0556.md
  title: 1 Material properties - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Proof stress is the stress required to produce a specified small plastic strain. It serves as a yield stress when the elastic-plastic transition is smooth or yield is not sharply defined. It is determined from the stress-strain curve using an offset construction.

# Key facts
- Typical specified plastic strain is 0.2 percent, which is roughly twice the elastic strain at yield [^R0412].
- The 0.2% proof stress is commonly quoted when the elastic-plastic transition is gradual [^R0556].
- Construction: draw a line parallel to the elastic loading line, offset by the specified strain, and read the stress where it meets the stress-strain curve [^R0412][^R0556].

# Equations
- $\sigma_{0.2}$: proof stress at 0.2% plastic offset strain, read at the intersection of the offset elastic line with the stress-strain curve.
- $\varepsilon_p = 0.002$: specified plastic offset strain (0.2%).

# Practical guidance
- Use the proof stress as the yield stress when the elastic-plastic transition is gradual or yield is not sharply defined [^R0412][^R0556].

# Related concepts

- [yield strength](/plasticity/yield-strength.md)
- [yield stress](/plasticity/yield-stress.md)
- [tensile test](/testing_characterisation/tensile-test.md)

[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 18
[^R0556]: 1 Material properties - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 5
