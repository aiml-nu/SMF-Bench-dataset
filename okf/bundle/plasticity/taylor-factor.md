---
type: Property
title: taylor factor
description: The Taylor factor is an orientation factor M that relates polycrystal stress and strain to the critical resolved shear stress and shear strain on slip systems in individual grains.
tags:
- taylor factor
- orientation factor
- slip
- texture
- polycrystal
- schmid factor
aliases:
- Taylor factor
- orientation factor
sources:
- id: R0116
  resource: /references/R0116.md
  title: Plane-strain compression of aluminum crystals
- id: R0282
  resource: /references/R0282.md
  title: Elucidating the deformation behaviour of DX54 steel under a continuous strain path change
- id: R0413
  resource: /references/R0413.md
  title: Microstructural control of aluminum sheet used in automotive applications
- id: R0416
  resource: /references/R0416.md
  title: 'Superior light metals by texture engineering: Optimized aluminum and magnesium alloys for automotive applications'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The Taylor factor M is an orientation factor that relates the macroscopic compressive or tensile stress and strain of a crystal or polycrystal to the critical resolved shear stress and shear strain on its slip systems. It depends on grain orientation and the active slip systems, and lower values mean a grain deforms more easily under an applied stress state. It was derived by Taylor for polycrystal flow stress and is used to normalize texture effects on yield stress.[^R0116][^R0413][^R0416]

# Key facts

### Definition and dependence on orientation
- The orientation factor M depends on crystal orientation; crystals with high M need more slip for a given shape change.[^R0116]
- Grain-level factor relating applied macroscopic stress to resolved shear stress on slip systems; lower values make slip easier to activate.[^R0282]
- A lower Taylor factor means easier deformation.[^R0282]
- The Taylor factor is computed from the orientation distribution function assuming each grain undergoes the same strain as the polycrystal (full constraints).[^R0413]

### Values
- Taylor's factor for randomly oriented f.c.c. polycrystals under uniaxial tension is M = 3.06, which with the von Mises criterion gives a plane-strain value of 3.53.[^R0116]
- Under single slip the orientation factor m varies from 3.67 for the <111> direction to 2 for a central direction, a variation up to about 84%.[^R0416]
- For multiple slip (at least five systems) as in the Taylor model, the strength variation from texture can still be as high as about 61%.[^R0416]

### Role in strength and texture
- Normalizing measured yield stress by the Taylor factor gives an effective critical resolved shear stress for the polycrystal.[^R0413]
- A reduction in the average Taylor factor of the grains facilitated easier slip activation and accounted for the sharp increase in active slip systems in the biaxial path.[^R0282]
- The average Taylor factor was lower at the biaxial start than at the uniaxial end for the same grain orientations, favouring deformation at the transition.[^R0282]
- Texture changes strength via the spread of orientation factors.[^R0416]

### Lattice rotation
- Lattice rotation changed M by only a few percent in the tested crystals, so rotation explained little of the scatter in shear stress-strain curves.[^R0116]

# Equations
- $m = 1/\lambda = 1/(\cos\kappa \cos\nu)$, where $m$ is the orientation factor (reciprocal of the Schmid factor), $\lambda$ is the Schmid factor, $\kappa$ is the angle between the tensile axis and the slip plane normal, and $\nu$ is the angle between the tensile axis and the slip direction.[^R0416]

# Related concepts

- [bishop and hill analysis](/plasticity/bishop-and-hill-analysis.md)
- [slip system activity](/hardening_microstructure/slip-system-activity.md)
- [slip system](/plasticity/slip-system.md)
- [texture evolution](/hardening_microstructure/texture-evolution.md)
- [crystallographic texture](/hardening_microstructure/crystallographic-texture.md)
- [texture](/hardening_microstructure/texture.md)

[^R0116]: Plane-strain compression of aluminum crystals (1966), p. 3, 4, 5, 9
[^R0282]: Elucidating the deformation behaviour of DX54 steel under a continuous strain path change (2025), p. 10, 13, 16
[^R0413]: Microstructural control of aluminum sheet used in automotive applications (1995), p. 5
[^R0416]: Superior light metals by texture engineering: Optimized aluminum and magnesium alloys for automotive applications (2013), p. 19
