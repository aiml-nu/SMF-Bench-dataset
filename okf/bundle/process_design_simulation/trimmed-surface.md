---
type: Equipment
title: trimmed surface
description: CAD surface bounded by a trimming curve; shared boundary curves between trimmed surfaces are hard to keep continuous when surface bases are modified.
tags: []
sources:
- id: R0091
  resource: /references/R0091.md
  title: The development of a finite elements based springback compensation tool for sheet metal products
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

CAD surface bounded by a trimming curve; shared boundary curves between trimmed surfaces are hard to keep continuous when surface bases are modified.

# Key facts

- Adjacent regular surfaces share a boundary curve that must be identical to ensure at least C0 continuity; trimmed surfaces need the shared curve to lie in both surface bases, which is hard to maintain when the bases change.[^R0091]
- Two small gaps appeared in the modified CAD geometry of the case study because of trimmed surfaces.[^R0091]

[^R0091]: The development of a finite elements based springback compensation tool for sheet metal products (2005), p. 12, 13
