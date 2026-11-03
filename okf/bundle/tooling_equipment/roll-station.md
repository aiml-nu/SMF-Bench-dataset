---
type: Equipment
title: roll station
description: A pair or set of contoured forming rolls in a roll-forming line that applies a small incremental bend to the strip, with forming progressing over several stations.
tags:
- roll forming
- roll station
- incremental bending
- forming passes
- tooling
- strip forming
sources:
- id: R0408
  resource: /references/R0408.md
  title: The prediction of deformation length in cold roll-forming
- id: R0481
  resource: /references/R0481.md
  title: 'Contour Roll Forming (ASM Handbook Vol. 14B, Metalworking: Sheet Forming)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
A roll station is a pair or set of contoured rolls in a roll-forming line at which a small increment of bending is applied to the strip. Forming is progressive, with the total bend built up over several stations in sequence. Each station typically carries two or more rolls.

# Key facts

### Number and arrangement of stations
- There are two or more rolls per station, and most forming is done progressively over two or more stations [^R0481]
- A single bend may be formed at one roll station or shared between two stations that together produce the prescribed fold angle; no significant difference in deformation length was found between these arrangements [^R0408]
- With two stations sharing a bend, a definite fold line formed after the first station [^R0408]

### Effects of station count
- Adding roll stations reduces the forming done at each station and helps avoid straightening problems in highly cold-worked metal [^R0481]
- Too few passes cause distortion and loss of tolerance; too many increase initial tooling cost [^R0481]

# Practical guidance
- Add roll stations to reduce forming per station and avoid straightening problems in highly cold-worked metal [^R0481]
- Balance the number of passes: too few cause distortion and loss of tolerance, too many raise initial tooling cost [^R0481]

# Related concepts

- [cold roll forming](/process_design_simulation/cold-roll-forming.md)
- [deformation length](/process_design_simulation/deformation-length.md)
- [forming angle method](/process_design_simulation/forming-angle-method.md)
- [number of passes](/process_design_simulation/number-of-passes.md)
- [flower design](/process_design_simulation/flower-design.md)
- [contour roll forming](/tooling_equipment/contour-roll-forming.md)

[^R0408]: The prediction of deformation length in cold roll-forming (1984), p. 7, 8, 9
[^R0481]: Contour Roll Forming (ASM Handbook Vol. 14B, Metalworking: Sheet Forming) (2006), p. 1, 2, 6
