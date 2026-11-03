---
type: Model
title: yield surface for prestrained anisotropic material
description: How prestraining enlarges, distorts, and rotates the yield loci of initially isotropic or anisotropic sheet metals, and when rotational-symmetry assumptions apply.
tags:
- yield surface
- prestrain
- anisotropy
- bauschinger effect
- yield locus
- sheet metal
sources:
- id: R0455
  resource: /references/R0455.md
  title: Friction and Lubrication in Sheet Metal Forming
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Prestraining changes the yield loci of sheet metals, which may be initially isotropic or anisotropic. With increasing prestrain the loci enlarge, distort and rotate, and their shape depends on material and thickness reduction. A rotational-symmetry assumption about the prestrain vector gives useful predictions in some cases but not in general.

# Key facts

### Shape and orientation changes
- Yield loci of prestretched aluminum-stabilized steel enlarge and distort with increasing prestrain; the shape becomes oblate in the direction opposite the prestrain vector, and the major axis rotates toward the perpendicular to the sigma-x axis, partly explained by the Bauschinger effect [^R0455]
- For prestrained aluminum, increasing thickness reduction decreases anisotropy and changes the yield locus shape from hexagonal to elliptical, with the major axis perpendicular to the prestrain vector [^R0455]

### Rotational symmetry assumption
- Measured yield surfaces of prestrained anisotropic materials cannot in general be approximated by surfaces of revolution about the prestrain vector [^R0455]
- The strain-hardening anisotropy induced by prestrain is assumed to depend only on the angle between the subsequent stress vector and the prestrain stress vector, and the yield surface is taken as rotationally symmetric about the prestrain vector; calculations based on this agree fairly well with experiment [^R0455]
- Formulas based on rotational symmetry should not be used when the yield loci of a prestrained initially isotropic material become significantly asymmetric about the prestrain vector, as occurs in heavily cold-rolled brass [^R0455]

# Equations
- Magnitude of the subsequent yield stress vector for prestrained initially isotropic material: $\sigma_{\omega}=A+B\cos\omega+C\cos 2\omega$, where $\sigma_{\omega}$ is the subsequent yield stress magnitude, $\omega$ is the angle between subsequent and prestrain stress vectors, and $A$, $B$, $C$ are functions of subsequent strain only [^R0455]

# Practical guidance
- Use rotationally symmetric formulas about the prestrain vector only when the loci of the prestrained initially isotropic material are not significantly asymmetric about that vector; do not use them for heavily cold-rolled brass [^R0455]

# Related concepts

- [bauschinger effect](/hardening_microstructure/bauschinger-effect.md)
- [excessive hardening](/hardening_microstructure/excessive-hardening.md)
- [planar anisotropy](/plasticity/planar-anisotropy.md)

[^R0455]: Friction and Lubrication in Sheet Metal Forming (1978), p. 108, 109, 110, 112, 114
