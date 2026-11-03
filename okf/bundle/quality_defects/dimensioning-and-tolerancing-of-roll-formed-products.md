---
type: Practice
title: dimensioning and tolerancing of roll formed products
description: Guidance on dimensioning and tolerancing roll formed sections such as U channels, where achievable tolerances depend on manufacturing route, tooling and gaging.
tags:
- roll forming
- tolerancing
- dimensioning
- u channel
- inside dimensions
- tooling
sources:
- id: R0491
  resource: /references/R0491.md
  title: Roll Forming Handbook
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Dimensioning and tolerancing of roll formed products concerns specifying dimensions on sections such as U channels so that the tolerances match the forming process. The achievable tolerance depends on the manufacturing method, tooling and gaging rather than only on the drawing. Inside dimensions and inside radii are preferred because outside values also absorb material thickness variation. [^R0491]

# Key facts

### Choice of reference dimensions
- Inside dimension a_i is the preferred dimension; it is influenced by tooling, springback, flare, leg height and dimension beta, and the outside dimension a_o should be avoided because it also carries material thickness variation. [^R0491]
- Inside dimensions b_i and c_i are preferred for specification; outside dimensions b_o and c_o should be avoided since they add twice or once the material thickness variation to the tolerance. [^R0491]
- Inside radius r_i is preferred over outside radius r_o because r_o also depends on variation in material thickness. [^R0491]
- Holes, notches and embossings may be dimensioned following the ANSI 514.5M standard. [^R0491]

### Process dependence of tolerances
- The same U channel can be tolerated very differently depending on whether it is made from precut blanks or cut after forming. [^R0491]
- Tolerance also varies with whether holes are pierced one at a time, in groups of two, three or six, and whether they are pierced before, during or after forming. [^R0491]
- The handbook lists 17 different tolerance groupings for one simple product. [^R0491]
- When six holes are pierced at once, their relative spacing can be held tightly, but their position relative to the formed corner shifts by the amount of bow in the starting strip. [^R0491]

### Cost trade-off
- Tight tolerances raise cost through better equipment, tooling, maintenance, slower speed, more inspection and scrap. [^R0491]
- Loose tolerances raise cost through wasted material and assembly problems. [^R0491]
- Dimensions should therefore suit available equipment and methods. [^R0491]
- Designers should avoid the preprinted general machining tolerances on drafting paper and specify tolerances appropriate to the roll forming process. [^R0491]

# Practical guidance
- Specify inside dimensions a_i, b_i, c_i and inside radius r_i rather than outside values. [^R0491]
- Dimension holes, notches and embossings following ANSI 514.5M. [^R0491]
- Match tolerances to the intended production route (precut or post-cut, pierce sequence) and to the equipment actually available. [^R0491]
- Do not copy general machining tolerances from the drafting-paper preprint; set process-appropriate tolerances. [^R0491]

# Related concepts

- [springback](/springback_residual/springback.md)
- [camber](/quality_defects/camber.md)
- [piercing](/tooling_equipment/piercing.md)

[^R0491]: Roll Forming Handbook (2005), p. 85, 86, 87
