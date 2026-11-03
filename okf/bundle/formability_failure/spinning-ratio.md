---
type: Property
title: spinning ratio
description: Spinning ratio is the blank-to-product diameter ratio in conventional spinning, used to set forming severity and the feed-ratio trade-off window.
tags:
- spinning
- forming limit
- blank diameter
- feed ratio
- sheet metal
sources:
- id: R0411
  resource: /references/R0411.md
  title: A review of the mechanics of metal spinning
- id: R0487
  resource: /references/R0487.md
  title: A review of spinning, shear forming and flow forming processes
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The spinning ratio is the initial blank diameter divided by the final product diameter in conventional spinning. It is used as a measure of forming severity and as a limit on how far a part can be formed. Its value is traded off against the feed ratio to define the operating window.

# Key facts
- Defined as initial blank diameter divided by final product diameter [^R0411]
- Described in the notes as blank diameter to mandrel diameter, which is the same quantity when the product diameter is the mandrel diameter [^R0487]

### Failure modes
- At high values, increasing spinning ratio leads to necking and fracture at the tailstock edge [^R0411]
- Higher spinning ratio makes spinning more difficult; if too large, the remaining cross-section cannot carry the radial tensile stress, causing circumferential splitting at the flange-to-wall transition [^R0487]
- Lower spinning ratios lead to wrinkling [^R0411]

### Interaction with feed ratio
- Higher spinning ratio needs a lower feed ratio to avoid fracture [^R0411]
- High feed ratio needs a lower spinning ratio to avoid wrinkling [^R0411]

### Reported maximum values by toolpath
- Involute toolpaths reached a maximum spinning ratio of about 2.5 [^R0411]
- Second order toolpaths reached about 2 [^R0411]
- Linear toolpaths reached about 1.7 [^R0411]
- Single-pass toolpaths reached about 1.4 [^R0411]

# Equations
- $R_s = D_0 / D_f$, where $R_s$ is the spinning ratio, $D_0$ is the initial blank diameter and $D_f$ is the final product diameter [^R0411]

# Practical guidance
- Keep the spinning ratio below the limit for the chosen toolpath to avoid fracture or splitting [^R0411][^R0487]
- Pair a high spinning ratio with a low feed ratio, and a high feed ratio with a low spinning ratio [^R0411]

# Related concepts

- [feed ratio](/process_design_simulation/feed-ratio.md)
- [conventional spinning](/tooling_equipment/conventional-spinning.md)
- [flange wrinkling](/quality_defects/flange-wrinkling.md)
- [toolpath design](/process_design_simulation/toolpath-design.md)
- [fracture](/formability_failure/fracture.md)
- [spinning](/process_design_simulation/spinning.md)
- [wrinkling](/quality_defects/wrinkling.md)

[^R0411]: A review of the mechanics of metal spinning (2010), p. 6, 12, 16, 18, 19
[^R0487]: A review of spinning, shear forming and flow forming processes (2003), p. 8
