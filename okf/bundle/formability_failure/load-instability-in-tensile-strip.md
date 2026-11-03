---
type: Phenomenon
title: load instability in tensile strip
description: Diffuse necking onset in a uniaxial tensile strip at maximum load, governed by the strain hardening rate and sensitive to geometric imperfections.
tags:
- tensile test
- necking
- instability
- strain hardening
- imperfection
- sheet metal
sources:
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Load instability in a uniaxial tensile strip is the onset of diffuse necking at the maximum load point. It is reached when the load derivative vanishes, which is governed by the strain hardening rate [^R0412]. For a power-law material the limit strain equals the hardening exponent n [^R0412]. Real strips with imperfections localise deformation and fracture at a uniform strain below n [^R0412].

# Key facts

### Instability condition
- Maximum load occurs when the load derivative is zero, which is the condition for diffuse necking to begin [^R0412].
- For a power-law hardening material sigma = K epsilon^n, the instability (limit) strain equals the hardening exponent n [^R0412].

### Role of imperfections
- A perfect strip with no defects does not neck; it deforms uniformly and the load falls only gradually [^R0412].
- A real strip with imperfections shows a rapid load drop after maximum load [^R0412].
- A thickness or width imperfection of the gauge region localises deformation there, and the uniform region then unloads elastically [^R0412].
- The uniform strain at fracture in the imperfect strip falls short of n by an amount that scales with the square root of the negative fractional area reduction of the imperfection [^R0412].

### Worked example
- A tensile test piece with a width 0.05 mm smaller in one region (0.8 mm thick, 12.5 mm wide) gives a fractional area change of minus 0.004, so n minus the uniform strain is about the square root of 0.22 times 0.004 [^R0412].

# Equations
- Load-maximum (instability) condition: $\frac{1}{\sigma_1}\frac{d\sigma_1}{d\epsilon_1}=1$, where $\sigma_1$ is the major true stress and $\epsilon_1$ the major true strain [^R0412].
- Limit strain for diffuse necking in a power-law material: $\epsilon_1^*=n$, where $n$ is the strain hardening exponent [^R0412].
- Uniform strain in an imperfect strip: $\left(\frac{\epsilon_u}{n}\right)^n e^{n-\epsilon_u}=1+\frac{dA_0}{A_0}$, where $\epsilon_u$ is the uniform strain, $n$ the hardening exponent, and $dA_0/A_0$ the (negative) fractional area imperfection [^R0412].
- Approximate gap between neck strain and uniform strain: $n-\epsilon_u \approx \sqrt{-n\,\frac{dA_0}{A_0}}$, where $dA_0/A_0$ is the fractional area imperfection [^R0412].

# Related concepts

- [strain hardening exponent](/hardening_microstructure/strain-hardening-exponent.md)
- [diffuse necking](/formability_failure/diffuse-necking.md)

[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 119, 120, 121, 122, 123, 124, 125, 126
