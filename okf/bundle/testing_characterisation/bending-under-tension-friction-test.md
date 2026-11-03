---
type: Test Method
title: bending-under-tension friction test
description: A laboratory single-bend friction test that pulls a sheet strip over a roller under controlled back-tension and derives the friction coefficient from measured forces with bending forces removed.
tags:
- friction test
- bending under tension
- back-tension
- friction coefficient
- sheet metal
- roller test
sources:
- id: R0457
  resource: /references/R0457.md
  title: Application of the bending-under-tension friction test to coated sheet steels
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The bending-under-tension friction test is a laboratory single-bend friction test in which a sheet strip is pulled over a roller under controlled back-tension. It measures the friction response of only one side of the sheet [^R0457]. The friction coefficient is derived from the measured pulling and back-tension forces after the bending force is removed [^R0457][^R0457].

# Key facts

### Test procedure
- Each test requires a free-roller run (bending only, no sliding) and a fixed-roller run (sliding plus bending) at each back-tension level [^R0457].
- The bending force is the difference between the pulling force and the back-tension force in the free-roller run [^R0457].

### Advantages
- The test is preferred over the tensile strip test because forces are measured directly and the displacement rate and back-tension are independently controllable [^R0457].

### Study set-up
- In the study, rollers were 25.4 mm diameter case-hardened steel at 60 HRC with a 0.25 to 0.40 micrometre rms finish [^R0457].
- Strips were 51 mm wide at a 90 degree contact angle [^R0457].

### Accuracy
- Reported accuracy of the calculated friction coefficient is about plus or minus 0.01 [^R0457].

# Equations
- Bending force in the free-roller run: $F_b = F_p - F_t$, where $F_b$ is the bending force, $F_p$ is the pulling force, and $F_t$ is the back-tension force [^R0457].

# Related concepts

- [friction coefficient](/tribology/friction-coefficient.md)
- [capstan equation](/tribology/capstan-equation.md)
- [drawbead simulator test](/testing_characterisation/drawbead-simulator-test.md)
- [tensile strip test](/testing_characterisation/tensile-strip-test.md)
- [contact pressure](/tribology/contact-pressure.md)

[^R0457]: Application of the bending-under-tension friction test to coated sheet steels (1992), p. 1, 2, 3, 4, 5, 7, 8
