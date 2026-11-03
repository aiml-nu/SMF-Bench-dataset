---
type: Property
title: punch stretchability
description: Punch stretchability is a sheet's ability to biaxially elongate in the die cavity until cracking, strongly influenced by the work-hardening coefficient n and the resulting strain distribution.
tags:
- punch stretchability
- stretch forming
- work hardening
- n value
- strain distribution
- lubrication
sources:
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
Punch stretchability is the ability of a sheet to biaxially elongate in the die cavity until a crack occurs [^R0455][^R0456]. It is strongly affected by the work-hardening coefficient n, which governs necking strain and strain distribution [^R0455][^R0456]. The relation between limiting stretching depth and n is altered by draw-in, forming geometry and friction/lubrication, because these change the strain distribution [^R0455].

# Key facts

### Role of n value
- Punch stretchability is strongly affected by the work-hardening coefficient n [^R0455][^R0456].
- The effect of n on punch stretchability is greatest when fracture occurs at the top of a round-bottomed punch under perfect lubrication [^R0455][^R0456].
- In flat bottom and overhang regions, deformation is always closely related to the n value [^R0456].

### Lubrication and strain distribution
- Under low lubrication in round-bottom punch stretching, the central strain level falls as n increases, because lower-n material deforms more easily in the center under the stress gradient [^R0455].
- Under low lubrication in punch stretching, the strain in the centre area surrounded by hoop fracture decreases as n increases, because lower-n material deforms more easily in the centre under the stress gradient of early forming [^R0456].

### Draw-in and stretching modes
- Pure stretching is obtained with locking beads that prevent draw-in from the flange [^R0456].
- Combined stretching includes draw-in and depends mainly on n and r values [^R0456].

# Equations
- Stretchability is governed qualitatively by the work-hardening coefficient $n$ (strain-hardening exponent) and the necking strain; no explicit equation is given in the notes.

# Practical guidance
- Use locking beads to prevent draw-in from the flange when pure stretching is required [^R0456].
- Control friction and lubrication, since they alter the strain distribution and therefore the limiting stretching depth relation to n [^R0455].

# Related concepts

- [draw-in](/process_design_simulation/draw-in.md)
- [work-hardening exponent](/hardening_microstructure/work-hardening-exponent.md)
- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [friction](/tribology/friction.md)
- [strain hardening exponent](/hardening_microstructure/strain-hardening-exponent.md)
- [necking](/formability_failure/necking.md)
- [lubrication](/tribology/lubrication.md)

[^R0455]: Friction and Lubrication in Sheet Metal Forming (1978), p. 32, 33, 35
[^R0456]: Drawbead Forces in Sheet Metal Forming (1978), p. 32, 34, 35
