---
type: Phenomenon
title: asperity flattening
description: Plastic (or elastic) flattening of surface asperities under normal load, which increases real contact area and governs friction and lubrication in sheet metal forming.
tags:
- asperity flattening
- real contact area
- friction
- lubrication
- stribeck curve
- sheet metal forming
sources:
- id: R0365
  resource: /references/R0365.md
  title: The influence of strain hardening and surface flank angles on asperity flattening under subsurface deformation at low normal pressures
- id: R0459
  resource: /references/R0459.md
  title: Tribology of flat contacts and its application in deep drawing
- id: R0470
  resource: /references/R0470.md
  title: 'Multi-scale friction modeling for sheet metal forming: The mixed lubrication regime'
- id: R0473
  resource: /references/R0473.md
  title: Recent Developments and Trends in the Friction Testing for Conventional Sheet Metal Forming and Incremental Sheet Forming
- id: R0475
  resource: /references/R0475.md
  title: Tribological investigations on aluminum alloys at different contact conditions for simulation of deep drawing processes
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Asperity flattening is the plastic (or elastic) deformation of surface roughness peaks under normal load and contact pressure. It increases the real contact area between tool and workpiece, which sets friction and affects lubricant pressure build-up and the lubrication regime. In sheet metal forming the real contact area is often well below the apparent contact area.[^R0365][^R0470]

# Key facts

### Contact area and friction
- Asperity flattening due to normal loading, sliding, and combined normal loading with bulk deformation increases the real contact area, while surface roughening during bulk deformation alone decreases it.[^R0470]
- Real contact area ratio increases sharply once bulk deformation starts, so contact area is strongly linked to friction.[^R0365]
- Sliding increases the real contact area by roughly a factor of 2 because the frontal area of harder tool asperities penetrating softer workpiece asperities is in contact.[^R0470]
- Lowering surface roughness by asperity flattening generally reduces the COF.[^R0475]
- In tension-bending tests asperity flattening under rising contact pressure lowers the coefficient of friction, while at low pressure roughening dominates.[^R0473]
- Asperity flattening and surface roughening in tension-bending tests occur due to plastic strain.[^R0473]

### Loading conditions
- Asperity flattening increases with normal pressure.[^R0365]
- Longitudinal subsurface tensile strain reduces the normal pressure needed to yield asperities and promotes flattening.[^R0365]
- In the cross-die product, high nominal contact pressures at the punch corners cause severe asperity flattening, which supports lubricant pressure build-up.[^R0470]
- Deformed asperities in the blankholder region form a converging wedge when nominal contact pressure increases toward the blankholder shoulder.[^R0470]

### Material dependence
- Flattening of aluminium asperities is considerable, so the rigid-asperity model is not valid for aluminium; for steel the roughness is hardly flattened.[^R0459]
- Relative effective hardness of aluminium asperities was estimated as low as 1.25 from the observed flattening.[^R0459]
- Asperity hardness is taken as the maximum pressure a bar can carry, with hardness H approximately equal to B times yield strength, B about 2.8 for steel.[^R0470]
- Severe flattening makes Stribeck curves less steep, shifts them to lower H, and makes the mixed-lubrication region much wider for aluminium than steel.[^R0459]
- Flattening of asperities and ploughing by harder tool asperities were the dominant plastic deformation mechanisms on worn EDT aluminum surfaces.[^R0475]

# Equations
- Force balance for flattened asperities: $\frac{1}{H_r}=\alpha+(1-\alpha)\,\frac{p_{av}}{P}$, where $H_r$ is hardness divided by $P$, $\alpha$ is the real contact fraction, $p_{av}$ is the lubricant pressure and $P$ is the normal pressure.[^R0459]
- Junction growth factor (Tabor): $\nu=\sqrt{1+\kappa\mu^2}$, where $\nu$ is the increase in fractional real contact area due to tangential loading, $\kappa$ is a shear constant and $\mu$ is the friction coefficient.[^R0470]

# Practical guidance
- Treat the rigid-asperity model as invalid for aluminium but acceptable for steel, where roughness is hardly flattened.[^R0459]

# Related concepts

- [coefficient of friction](/tribology/coefficient-of-friction.md)
- [real contact area ratio](/testing_characterisation/real-contact-area-ratio.md)
- [subsurface deformation](/plasticity/subsurface-deformation.md)
- [flank angle](/plasticity/flank-angle.md)
- [strain hardening](/hardening_microstructure/strain-hardening.md)
- [friction](/tribology/friction.md)
- [mixed lubrication friction model](/tribology/mixed-lubrication-friction-model.md)
- [stribeck curve](/tribology/stribeck-curve.md)
- [hydrodynamic lubrication](/tribology/hydrodynamic-lubrication.md)
- [mixed lubrication](/tribology/mixed-lubrication.md)
- [load-carrying capacity of lubricant](/tribology/load-carrying-capacity-of-lubricant.md)
- [real area of contact](/tribology/real-area-of-contact.md)

[^R0365]: The influence of strain hardening and surface flank angles on asperity flattening under subsurface deformation at low normal pressures (2022), p. 1, 2, 3, 6, 8
[^R0459]: Tribology of flat contacts and its application in deep drawing (1997), p. 117, 118, 121, 127, 128
[^R0470]: Multi-scale friction modeling for sheet metal forming: The mixed lubrication regime (2015), p. 1, 3, 14
[^R0473]: Recent Developments and Trends in the Friction Testing for Conventional Sheet Metal Forming and Incremental Sheet Forming (2020), p. 25
[^R0475]: Tribological investigations on aluminum alloys at different contact conditions for simulation of deep drawing processes (2021), p. 8, 9
