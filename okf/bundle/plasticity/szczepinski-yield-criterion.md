---
type: Model
title: szczepinski yield criterion
description: Anisotropic elliptical yield criterion (Szczepinski, 1993) that adds linear stress terms to the von Mises anisotropic form to capture tension-compression asymmetry and describe yield surfaces in the axial-shear plane.
tags:
- yield criterion
- anisotropy
- szczepinski
- yield surface
- plane stress
- tension-compression asymmetry
sources:
- id: R0100
  resource: /references/R0100.md
  title: Yield Surface Identification of Functional Materials and Its Evolution Reflecting Deformation History under Complex Loadings
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The Szczepinski yield criterion is an anisotropic yield criterion proposed by Szczepinski in 1993 and used in the thesis to approximate measured yield surfaces. It adds linear stress terms to the von Mises anisotropic form so that asymmetric yielding and the Bauschinger effect can be captured. Under plane stress it describes an ellipse in the axial-shear stress plane[^R0100].

# Key facts

### Application
- The criterion was used to approximate the yield surfaces of CP-Ti, CP-Cu, Ti-Cu bimetal and SS316L[^R0100].
- Yield surfaces were approximated using five ellipse parameters in the thesis fits of the initial yield surface[^R0100].
- Fitted yield surfaces in CP-Cu are ellipses described by centre, rotation angle, semi-axes and axis ratio[^R0100].
- Ellipse centre, rotation angle and semi-axes are computed from coefficients A, B, C, D, F and fitted by least squares to measured yield points[^R0100].
- With coefficients A, B, C, D, F fitted by least squares, the criterion reproduced CP-Cu yield points with low fitting errors of about 0.07 to 0.18 across pre-deformed states[^R0100].

### Reductions
- Setting D=F=0 recovers the von Mises anisotropic criterion; setting B=D=F=0 recovers Hill's criterion[^R0100].

### Coefficient meaning
- Coefficients A and D relate to tension and compression axial yield limits[^R0100].
- Coefficients C and F relate to torsion yield limits[^R0100].
- Coefficient B has no simple physical meaning and requires at least one combined axial-shear test to determine[^R0100].

### Limitations
- Determining the criterion constants requires extensive experiments, which are time-consuming and costly[^R0100].
- The linear terms make numerical implementation harder[^R0100].

# Equations
- Plane-stress Szczepinski yield ellipse: $A\sigma_{xx}^2+2B\sigma_{xx}\tau_{xy}+C\tau_{xy}^2+2D\sigma_{xx}+2F\tau_{xy}=1$, where $A,B,C,D,F$ are anisotropy coefficients, $\sigma_{xx}$ is axial stress and $\tau_{xy}$ is shear stress[^R0100].
- Coefficient physical meaning: $A=\frac{1}{Y_{xx}Z_{xx}}$, $C=\frac{1}{R_{xy}S_{xy}}$, $2D=\frac{1}{Y_{xx}}-\frac{1}{Z_{xx}}$, $2F=\frac{1}{R_{xy}}-\frac{1}{S_{xy}}$, where $Y_{xx}$ is tension yield, $Z_{xx}$ is compression yield, and $R_{xy}$, $S_{xy}$ are positive and negative simple shear yield limits[^R0100].

# Related concepts

- [yield surface](/plasticity/yield-surface.md)
- [yield criterion](/plasticity/yield-criterion.md)
- [anisotropic hardening](/hardening_microstructure/anisotropic-hardening.md)
- [anisotropy](/plasticity/anisotropy.md)
- [anisotropic yield criterion](/plasticity/anisotropic-yield-criterion.md)
- [bauschinger effect](/hardening_microstructure/bauschinger-effect.md)
- [von mises yield criterion](/plasticity/von-mises-yield-criterion.md)

[^R0100]: Yield Surface Identification of Functional Materials and Its Evolution Reflecting Deformation History under Complex Loadings (2025), p. 11, 21, 26, 105, 106, 107, 108, 137, 139
