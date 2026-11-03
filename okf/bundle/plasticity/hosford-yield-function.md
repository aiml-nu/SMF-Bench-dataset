---
type: Model
title: hosford yield function
description: The Hosford yield function is an isotropic, tension-compression symmetric yield criterion with exponent n that interpolates between Tresca (n=1) and von Mises (n=2).
tags:
- yield criterion
- hosford
- tresca
- von mises
- anisotropy
- plasticity
sources:
- id: R0043
  resource: /references/R0043.md
  title: Development of a Generalized Yield Surface for Isotropic, Pressure-Insensitive Metal Plasticity With Differing Tension, Compression, and Shear Yield Strengths
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The Hosford yield function is a generalized isotropic yield function of exponent n (also called order m in some notes) that has no tension-compression asymmetry. Its exponent interpolates between the Tresca criterion (n=1) and the von Mises criterion (n=2). The ratio of pure-shear yield stress to uniaxial tension yield stress can be tuned by choosing n.

# Key facts

### Limiting cases
- For n=1 the function reduces to Tresca and for n=2 it reduces to von Mises. [^R0043]
- Order m=1 corresponds to Tresca, m=2 to von Mises, m=3 to BCC type and m=4 to FCC type materials as described in the source text. [^R0043]
- Note: the source gives two different exponent values for the BCC and FCC cases (n=6 and n=8 versus m=3 and m=4), so the notes disagree on the mapping between the order and the material class; both statements are retained here. [^R0043]

### Material fit
- Theoretically derived loci suggest exponent n=6 for body-centered cubic and n=8 for face-centered cubic materials. [^R0043]
- The ratio of pure-shear yield to uniaxial tension yield can be adjusted by the exponent n. [^R0043]

### Tension to shear ratio values
- The ratio of uniaxial tension yield to pure-shear yield is (1+2^(m-1))^(1/m). For m=2 this gives 1.732, for m=6 it gives 1.792 and for m=8 it gives 1.835. [^R0043]

# Equations

Hosford yield function, with $n$ the material exponent ($1 \le n \le \infty$), $\sigma_1,\sigma_2,\sigma_3$ the principal stresses and $\sigma_y$ the uniaxial yield stress [^R0043]:

$\left[\frac{(\sigma_1-\sigma_2)^n+(\sigma_2-\sigma_3)^n+(\sigma_1-\sigma_3)^n}{2}\right]^{1/n}=\sigma_y$

Tension-to-shear yield ratio for Hosford order $m$, with $\sigma_t$ the uniaxial tension yield stress and $\sigma_s$ the pure-shear yield stress [^R0043]:

$\frac{\sigma_t}{\sigma_s}=(1+2^{m-1})^{1/m}$

# Practical guidance
- Use n=6 as a theoretical starting point for body-centered cubic materials and n=8 for face-centered cubic materials, since these are the loci suggested by the source. [^R0043]

# Related concepts

- [von mises yield criterion](/plasticity/von-mises-yield-criterion.md)
- [tresca yield criterion](/plasticity/tresca-yield-criterion.md)
- [karafillis boyce yield function](/plasticity/karafillis-boyce-yield-function.md)
- [generalized yield surface gys model](/plasticity/generalized-yield-surface-gys-model.md)
- [tension-compression asymmetry](/plasticity/tension-compression-asymmetry.md)

[^R0043]: Development of a Generalized Yield Surface for Isotropic, Pressure-Insensitive Metal Plasticity With Differing Tension, Compression, and Shear Yield Strengths (2020), p. 27, 60
