---
type: Property
title: fluid film thickness
description: Average lubricant film thickness in a mixed lubrication contact, derived from the volume of lubricant in non-contacting asperity pockets divided by the film area.
tags: []
sources:
- id: R0470
  resource: /references/R0470.md
  title: 'Multi-scale friction modeling for sheet metal forming: The mixed lubrication regime'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Average lubricant film thickness in a mixed lubrication contact, derived from the volume of lubricant in non-contacting asperity pockets divided by the film area.

# Key facts

- The fluid film thickness is obtained as the lubricant volume in non-contacting pockets divided by the fluid film area, assuming enough lubricant fills the pockets.[^R0470]
- If the required film thickness exceeds the applied film thickness, lubricant starvation occurs and the hydrodynamic pressure is set to zero so all load is carried by solid contact.[^R0470]
- A higher load-carrying capacity of the lubricant produces less asperity deformation and therefore a thicker fluid film.[^R0470]

# Equations

- $h=\frac{\int_{-\infty}^{d_U}(d_U-z)\phi_w(z)\,dz}{\int_{-\infty}^{d_U}\phi_w(z)\,dz}$ — Average fluid film thickness h from normalized surface height distribution phi_w(z), separation d_U between tool and mean plane, and height z.[^R0470]

# Related concepts

- [mixed lubrication](/tribology/mixed-lubrication.md)
- [lubricant starvation](/tribology/lubricant-starvation.md)
- [asperity flattening](/tribology/asperity-flattening.md)

[^R0470]: Multi-scale friction modeling for sheet metal forming: The mixed lubrication regime (2015), p. 5, 7
