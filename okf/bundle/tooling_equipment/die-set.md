---
type: Equipment
title: die set
description: A die set is the heavy steel upper and lower plate assembly with guide pins that holds precision die components and mounts in a press, with its material exergy accounted for in prototype batches.
tags:
- die set
- tooling
- stamping press
- exergy
- recycling
- hydroforming
sources:
- id: R0154
  resource: /references/R0154.md
  title: 'TriparTech: Progressive Dies & Progressive Die Stamping'
- id: R0537
  resource: /references/R0537.md
  title: Exergy analysis of incremental sheet forming
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
A die set is a heavy steel upper and lower plate assembly fitted with guide pins that holds the precision die components and mounts in a press. It serves as tooling for conventional and hydroforming processes. In prototype batches its material exergy is counted as expendable, and its recyclability depends strongly on the die material.

# Key facts

### Structure and press mounting
- The die set is placed into a reciprocating stamping press, with the upper half moving with the ram to allow strip feed on the up stroke. [^R0154]

### Material and recycling
- Cast iron and plastic (epoxy) prototyping dies have specific exergy of about 8.2 and 33 MJ/kg respectively. [^R0537]
- Cast iron has a recycling rate of about 80 % and plastic about 0 %, so scrapped cast iron dies lose much less exergy. [^R0537]

### Hydroforming
- Hydroforming needs only one half of the die set, so its die material and exergy are taken as 50 % of conventional forming values. [^R0537]

# Equations
- $\Delta B_{die\,set} = \frac{B_{die\,set} \cdot (1 - \text{Recycling rate})}{\text{Produced parts}}$ gives the net exergy per part from a die set, where $\Delta B_{die\,set}$ is the net exergy per part, $B_{die\,set}$ is the die set exergy, Recycling rate is the fraction of die material recovered, and Produced parts is the number of parts made. Net exergy per part falls with more parts and a higher recycling rate. [^R0537]

# Practical guidance
- For prototype work, choosing cast iron over plastic dies reduces the exergy lost on scrap, given their recycling rates of about 80 % and 0 %. [^R0537]

# Related concepts

- [progressive die](/tooling_equipment/progressive-die.md)
- [progressive die stamping](/tooling_equipment/progressive-die-stamping.md)
- [conventional forming](/process_design_simulation/conventional-forming.md)
- [hydroforming](/tooling_equipment/hydroforming.md)
- [embodied energy](/economics_sustainability/embodied-energy.md)

[^R0154]: TriparTech: Progressive Dies & Progressive Die Stamping (2018), p. 1
[^R0537]: Exergy analysis of incremental sheet forming (2012), p. 5
