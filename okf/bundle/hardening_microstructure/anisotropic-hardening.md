---
type: Phenomenon
title: anisotropic hardening
description: Direction-dependent hardening in which yield behaviour after pre-straining differs with loading direction, so the yield surface changes shape or size unevenly; important for springback and forming accuracy.
tags:
- anisotropic hardening
- yield surface
- pre-strain
- springback
- cyclic torsion
- sheet metal forming
sources:
- id: R0098
  resource: /references/R0098.md
  title: Experimental identification of CP-Cu yield surface and its evolution due to complex loading pre-deformation
- id: R0100
  resource: /references/R0100.md
  title: Yield Surface Identification of Functional Materials and Its Evolution Reflecting Deformation History under Complex Loadings
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Anisotropic hardening is hardening that depends on loading direction, so the yield surface changes shape or size unevenly rather than uniformly. It is produced by pre-straining, and the resulting yield behaviour differs with loading direction. It affects the prediction of springback and forming accuracy.

# Key facts

### Effects on forming and part properties
- In sheet metal forming, the resulting anisotropic hardening affects final dimensional accuracy and mechanical properties of the part.[^R0100]
- Yield surface evolution after pre-strain is path dependent; the final direction of the pre-strain path dominates distortion more than the pre-stress direction alone.[^R0100]

### Production by combined loading
- Combined tension with cyclic torsion at low torsional amplitude induced anisotropic hardening in CP-Cu.[^R0100]
- Pre-deformation by 1 % tension plus proportional cyclic torsion at ±0.1 % shear strain amplitude increased the tensile yield stress by about 46 MPa at 0.5 Hz, while other directions stayed largely unchanged.[^R0098]
- Cyclic torsion at ±0.1 % during tensile pre-deformation gave nearly isotropic expansion of the yield loci compared with tension alone.[^R0098]

# Practical guidance
- Predict springback and forming accuracy with the loading direction and pre-strain path taken into account, since the final pre-strain direction dominates distortion.[^R0100]
- Note that the cyclic torsion results in the notes are reported as making the yield loci expand nearly isotropically, while the tensile yield stress increase is directional. These are kept as reported and are not reconciled further.[^R0098]

# Related concepts

- [yield surface](/plasticity/yield-surface.md)
- [pre-deformation](/hardening_microstructure/pre-deformation.md)
- [cyclic softening](/hardening_microstructure/cyclic-softening.md)
- [strain amplitude](/rate_temperature/strain-amplitude.md)
- [springback](/springback_residual/springback.md)
- [kinematic hardening](/hardening_microstructure/kinematic-hardening.md)

[^R0098]: Experimental identification of CP-Cu yield surface and its evolution due to complex loading pre-deformation (2025), p. 8, 9, 12
[^R0100]: Yield Surface Identification of Functional Materials and Its Evolution Reflecting Deformation History under Complex Loadings (2025), p. 11, 31, 46, 48
