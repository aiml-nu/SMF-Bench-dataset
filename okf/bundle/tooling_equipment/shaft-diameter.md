---
type: Equation
title: shaft diameter
description: Method for sizing roll forming mill shafts from strip thickness, yield strength, roll space and forming severity, with deflection as the governing check.
tags:
- roll forming
- shaft diameter
- deflection
- mill design
- sheet metal
sources:
- id: R0489
  resource: /references/R0489.md
  title: Roll Forming Handbook
- id: R0490
  resource: /references/R0490.md
  title: Roll Forming Handbook
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Shaft diameter for a roll forming mill is selected mainly from past experience and from a sizing chart or calculation based on strip thickness, yield strength and roll space (shaft length). The manufacturer sets the mill shaft diameter for maximum thickness, strength and width. Insufficient shaft diameter must be reported before roll design. The chart considers deflection only.

# Key facts

### Selection basis
- Shaft diameter selection is based mainly on past experience; the first calculation method uses strip thickness, yield strength and shaft length (roll space) as inputs, all in imperial units [^R0489]
- The mill shaft diameter is set by the manufacturer for maximum thickness, strength and width [^R0489]
- Insufficient shaft diameter must be reported before roll design [^R0489]

### Validity and limits
- The shaft diameter chart is valid for mills roll forming mild steel with approximately 40,000 psi (275 MPa) yield strength; a correction-factor version is used for borderline cases [^R0489]
- The shaft diameter chart considers only shaft deflection; bearing load capacity or shaft shear strength should be checked separately for short shafts where deflection is negligible [^R0489]

### Consequences
- Bending above the permitted shaft deflection limit causes dimensional problems in the product; normal use does not permanently deform shafts [^R0489]

### Makeshift supports
- Makeshift supports for insufficient shafts, such as added rolls or yokes, are not recommended because they make adjustment and roll changes very difficult [^R0490]

# Equations
- Base shaft diameter: $DIA = 1.46\left[0.173\sqrt[3]{L} + 0.47 + 0.7\sqrt{t}\times\sqrt[6]{\frac{Y}{50}}\right]^4$ [^R0489], where $DIA$ is shaft diameter in inches, $L$ is shaft length (roll space) in inches, $t$ is material thickness in inches, and $Y$ is yield strength in ksi
- Extended version: $DIA = 1.46\left[0.173\sqrt[3]{L} + 0.47 + 0.7\times a\times b\times c\times d\times e\times f\times g\times h\times n\sqrt{t}\times\sqrt[6]{\frac{Y}{50}}\right]^4$ [^R0489][^R0489][^R0489], where $a$ to $h$ and $n$ are relative correction factors (1 = neutral) for bent leg length, bend type, formed or stretched grooves, starting angle, force location, flat width, radius/thickness ratio and number of bends per pass

# Practical guidance
- Check bearing load capacity and shaft shear strength separately for short shafts where deflection is negligible [^R0489]
- Do not rely on makeshift supports such as added rolls or yokes for insufficient shafts [^R0490]
- Use the correction-factor version for borderline cases [^R0489]

# Related concepts

- [roll forming mill](/tooling_equipment/roll-forming-mill.md)
- [springback](/springback_residual/springback.md)
- [through shaft mill](/tooling_equipment/through-shaft-mill.md)
- [cantilever mill](/tooling_equipment/cantilever-mill.md)

[^R0489]: Roll Forming Handbook (2005), p. 49, 50, 51
[^R0490]: Roll Forming Handbook (2005), p. 83
