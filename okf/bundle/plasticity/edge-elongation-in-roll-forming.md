---
type: Phenomenon
title: edge elongation in roll forming
description: Strip edges travel along a helical path during forming, producing theoretical elongation that depends on leg height, pass count and horizontal pass spacing.
tags: []
sources:
- id: R0490
  resource: /references/R0490.md
  title: Roll Forming Handbook
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Strip edges travel along a helical path during forming, producing theoretical elongation that depends on leg height, pass count and horizontal pass spacing.

# Key facts

- Increasing leg height raises theoretical elongation: at 14 in pass spacing and four passes, 1 in height gives 0.04%, 2 in gives 0.16%, and 4 in gives 0.63%.[^R0490]
- Halving the number of passes at fixed height and spacing raises the theoretical elongation fourfold, and halving the horizontal distance between passes also increases strain about fourfold.[^R0490]
- Actual edge elongation is almost always higher than the smooth-helix theory predicts because edge flow is not smooth.[^R0490]
- If strain exceeds the elastic limit the permanently strained edges become wavy or the product bows, cambers or twists; materials with higher yield stress and lower elastic modulus are less likely to be wavy.[^R0490]

# Equations

- $s=\sqrt{\ell^2+c^2}, \quad c=\frac{h}{2}\pi \quad \Rightarrow \quad s=\sqrt{\ell^2+2.4674h^2}$ — Helical edge travel length s, for bend-line length ℓ (horizontal distance times passes), leg height h and arc length c of half-turn; the formula gives 2.4674 = π²/4.[^R0490]
- $e=\frac{s-\ell}{\ell}\times 100\%$ — Theoretical edge elongation in percent, with s the helical edge length and ℓ the bend-line length.[^R0490]

# Related concepts

- [waviness](/quality_defects/waviness.md)
- [camber and bow](/quality_defects/camber-and-bow.md)
- [roll forming](/tooling_equipment/roll-forming.md)
- [yield stress](/plasticity/yield-stress.md)

[^R0490]: Roll Forming Handbook (2005), p. 55, 56
