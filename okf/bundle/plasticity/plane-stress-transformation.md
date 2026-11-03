---
type: Model
title: plane stress transformation
description: Transformation of normal and shear stresses under plane stress to rotated planes, yielding principal and maximum shear stresses via Mohr's circle.
tags:
- plane stress
- stress transformation
- mohr's circle
- principal stress
- maximum shear stress
sources:
- id: R0125
  resource: /references/R0125.md
  title: 'Plasticity and Deformation Process (Week 5: Yielding)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Plane stress transformation finds the normal and shear stresses acting on planes rotated about the axis normal to a thin-plate stress state [^R0125]. Under plane stress the out-of-plane stress and its shear components vanish, so only in-plane stresses are transformed [^R0125]. The transformed stress points lie on Mohr's circle, which gives the principal stresses and maximum in-plane shear stress [^R0125].

# Key facts

### Transformation of stresses
- Under plane stress (sigma_z = tau_zx = tau_zy = 0), rotating the element by angle theta gives normal stress sigma_x' = (sigma_x+sigma_y)/2 + ((sigma_x-sigma_y)/2) cos 2theta + tau_xy sin 2theta and shear stress tau_x'y' = -((sigma_x-sigma_y)/2) sin 2theta + tau_xy cos 2theta [^R0125].
- The sum of the normal stresses sigma_x' + sigma_y' equals sigma_x + sigma_y for any rotation, so it is independent of orientation [^R0125].

### Mohr's circle
- Eliminating theta shows that the points (sigma_x', tau_x'y') lie on a circle of radius R centered at (sigma_ave, 0), which is Mohr's circle [^R0125].

### Principal and maximum shear stresses
- Principal stresses are sigma_max,min = sigma_ave +/- R and occur on planes with zero shear stress [^R0125].
- Maximum shear stress equals R and acts on planes oriented 45 degrees from the principal planes, where the normal stress is sigma_ave [^R0125].

# Equations
- Angle of principal planes: $\tan 2\theta_p = \frac{2\tau_{xy}}{\sigma_x-\sigma_y}$, where $\theta_p$ is the angle of the principal planes, $\tau_{xy}$ the shear stress, and $\sigma_x$, $\sigma_y$ the normal stresses; there are two solutions 90 degrees apart [^R0125].
- Principal stresses: $\sigma_{max,min}=\frac{\sigma_x+\sigma_y}{2}\pm\sqrt{\left(\frac{\sigma_x-\sigma_y}{2}\right)^2+\tau_{xy}^2}$, where $\sigma_{max}$ is the largest and $\sigma_{min}$ the smallest normal stress [^R0125].
- Maximum in-plane shear stress: $\tau_{max}=\sqrt{\left(\frac{\sigma_x-\sigma_y}{2}\right)^2+\tau_{xy}^2}$, equal to the Mohr circle radius $R$ [^R0125].

# Related concepts

- [principal stress](/plasticity/principal-stress.md)
- [maximum shear stress](/plasticity/maximum-shear-stress.md)
- [mohr circle](/plasticity/mohr-circle.md)

[^R0125]: Plasticity and Deformation Process (Week 5: Yielding) (), p. 4, 5, 6, 7, 8
