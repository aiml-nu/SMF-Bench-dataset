---
type: Model
title: deformation theory of plasticity
description: Total-strain (deformation) plasticity theory relates stress directly to plastic strain via a secant modulus or nonlinear elastic-type law, and is used mainly for bifurcation and wrinkling analysis.
tags:
- deformation theory
- plasticity
- secant modulus
- bifurcation
- wrinkling
- necking
sources:
- id: R0104
  resource: /references/R0104.md
  title: 'Mechanics of Materials: Plasticity'
- id: R0280
  resource: /references/R0280.md
  title: Numerical Aspects of the Path-Dependence of the J-Integral in Incremental Plasticity
- id: R0316
  resource: /references/R0316.md
  title: Wrinkling of Curved Thin Sheet Metal
- id: R0330
  resource: /references/R0330.md
  title: Localized necking in thin sheets
- id: R0381
  resource: /references/R0381.md
  title: An Analysis of Wrinkling in the Swift Cup Test
- id: R0455
  resource: /references/R0455.md
  title: Friction and Lubrication in Sheet Metal Forming
- id: R0456
  resource: /references/R0456.md
  title: Drawbead Forces in Sheet Metal Forming
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Deformation theory of plasticity is a total-strain formulation that relates stress directly to plastic (or total logarithmic) strain, rather than integrating incremental flow rules. It is equivalent to a nonlinear elastic (hyperelastic-type) idealisation, so it is path independent. It coincides with flow theory only under proportional loading, but is often used because it gives better bifurcation predictions.

# Key facts

### Definition and relation to flow theory
- Deformation theory relates total plastic strain to deviatoric stress via a secant modulus, under the Mises yield condition and material isotropy [^R0330]
- It agrees with flow theory only under proportional loading, where the final stress state also fixes the stress history [^R0104]
- Its incremental modulus equals the secant modulus Es taken from the uniaxial stress-strain curve at the effective stress [^R0316]
- Its rate form differs from flow theory by a term involving secant and tangent moduli, so the response in stress-rate space is less constrained than normality [^R0330]
- It is a nonlinear elastic idealisation: stresses derive from a strain energy density, so it is path independent but not physically exact for irreversible plasticity [^R0280]
- It does not describe irreversible plastic deformation [^R0280]

### Bifurcation and buckling
- Classical smooth yield surface flow theories often over-estimate the critical stress for bifurcation, so most results use deformation theory [^R0381]
- Deformation theory can be justified for bifurcation as the total loading regime of a flow theory with a vertex on its yield surface, since for nearly proportional loading their moduli coincide [^R0381]
- It is rigorously equivalent to a flow theory allowing yield surface corners [^R0455][^R0456]
- Its bifurcation predictions for plastic buckling agree better with experimental buckling loads than flow theory with a smooth yield surface [^R0104][^R0455][^R0456]
- It often predicts lower critical stresses than smooth-yield-surface flow theory [^R0381]

### Wrinkling
- For a thin flange with h^2/(a^2 sigma_y/E)=0.1, wrinkling initiates before plastic yielding over most of the range considered [^R0381]
- Deformation theory is expected to give more realistic wrinkling strain predictions than J2 flow theory, especially for more-or-less proportional prewrinkling strain histories [^R0316]

### Necking and finite strain
- Finite-strain J2 deformation theory uses logarithmic strain and a secant modulus from the uniaxial tension curve [^R0456][^R0455]
- It gives necking predictions that are much more imperfection-sensitive than the corresponding flow theory [^R0456]
- Corner theory gave better necking predictions in thin sheets under biaxial stretching [^R0104]
- In large-strain crack-tip analysis the choice of deformation theory changes stresses and strains near the crack tip but not the global load-displacement curve [^R0280]

# Equations
- Power-hardening deformation theory relation, with $\sigma_e$ effective stress, $E_s$ secant modulus, $\sigma_y$ yield stress and $n$ hardening exponent: $\varepsilon = \frac{\sigma_e}{E_s}\left(\frac{\sigma_e}{\sigma_y}\right)^{n-1}$ [^R0381]
- Secant modulus, with $E_s$ secant modulus, $\sigma_e$ effective stress and $\varepsilon(\sigma_e)$ effective strain at that stress: $E_s = \sigma_e / \varepsilon(\sigma_e)$ [^R0316]
- Total plastic strain tensor, with $\varepsilon_{ij}$ strain, $s_{ij}$ deviatoric stress, $\bar{\varepsilon}$ equivalent strain and $\bar{\sigma}$ equivalent stress: $\varepsilon_{ij} = \frac{3}{2}\frac{\bar{\varepsilon}}{\bar{\sigma}}s_{ij}$ [^R0330]
- Plastic strain as scalar function times deviatoric stress, with $\varphi$ a scalar function and $T'$ deviatoric stress: $E^p=\varphi(\sigma)\,T'$ [^R0104]
- Rate form, with $h_1$ secant modulus, $h$ tangent modulus, $\check{\sigma}_{ij}$ Jaumann rate of true stress and $s_{ij}$ deviatoric stress: $2\dot{\varepsilon}_{ij}=\frac{1}{h_1}\check{\sigma}_{ij}+\left(\frac{1}{h}-\frac{1}{h_1}\right)\frac{s_{ij}s_{kl}}{\bar{\sigma}^2}\check{\sigma}_{kl}$ [^R0330]
- Finite-strain principal relation, with $\epsilon_i$ logarithmic principal strain, $S_i$ principal stress deviator and $\mu$ a proportionality factor: $\epsilon_i=\mu\,S_i$ [^R0455]
- Proportionality factor, with $\epsilon_e$ effective strain, $\sigma_e$ effective stress and $E_s$ secant modulus: $\mu=\frac{3\epsilon_e}{2\sigma_e}=\frac{3}{2E_s}$ [^R0455][^R0456]
- Effective (von Mises) stress, with $s_i$ deviatoric stress components: $\bar{\sigma}=\sqrt{3 s_i s_i/2}$, equal to the true stress in uniaxial tension [^R0456]

# Practical guidance
- Use deformation theory for bifurcation, buckling and wrinkling predictions under nearly proportional loading, where it matches flow theory [^R0381][^R0316]
- Expect it to be unreliable for irreversible or strongly non-proportional histories, where it departs from flow theory [^R0104][^R0330]

# Related concepts

- [flow theory of plasticity](/plasticity/flow-theory-of-plasticity.md)
- [secant modulus](/plasticity/secant-modulus.md)
- [sheet necking](/formability_failure/sheet-necking.md)
- [yield surface](/plasticity/yield-surface.md)
- [incremental plasticity](/plasticity/incremental-plasticity.md)
- [J-integral](/formability_failure/j-integral.md)
- [plastic buckling](/plasticity/plastic-buckling.md)
- [yield vertex](/plasticity/yield-vertex.md)
- [tangent modulus](/hardening_microstructure/tangent-modulus.md)
- [wrinkling](/quality_defects/wrinkling.md)
- [strain hardening](/hardening_microstructure/strain-hardening.md)
- [vertex yield surface](/plasticity/vertex-yield-surface.md)

[^R0104]: Mechanics of Materials: Plasticity (2016), p. 11, 12
[^R0280]: Numerical Aspects of the Path-Dependence of the J-Integral in Incremental Plasticity (2001), p. 11, 13, 25
[^R0316]: Wrinkling of Curved Thin Sheet Metal (1985), p. 6, 7
[^R0330]: Localized necking in thin sheets (1975), p. 5, 6, 7
[^R0381]: An Analysis of Wrinkling in the Swift Cup Test (1980), p. 2, 3, 5
[^R0455]: Friction and Lubrication in Sheet Metal Forming (1978), p. 128, 130
[^R0456]: Drawbead Forces in Sheet Metal Forming (1978), p. 128, 130, 131
