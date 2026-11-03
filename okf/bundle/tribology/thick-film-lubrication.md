---
type: Phenomenon
title: thick film lubrication
description: Thick film lubrication is the regime where a continuous lubricant film fully separates the sliding surfaces, so friction is governed by film hydrodynamics or, for solid lubricants, plastic flow of the coating.
tags:
- lubrication
- thick film
- hydrodynamic
- reynolds equation
- entrained film
- friction
aliases:
- thick-film lubrication
sources:
- id: R0455
  resource: /references/R0455.md
  title: Friction and Lubrication in Sheet Metal Forming
- id: R0456
  resource: /references/R0456.md
  title: Drawbead Forces in Sheet Metal Forming
- id: R0470
  resource: /references/R0470.md
  title: 'Multi-scale friction modeling for sheet metal forming: The mixed lubrication regime'
- id: R0490
  resource: /references/R0490.md
  title: Roll Forming Handbook
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Thick film lubrication is the regime in which a continuous lubricant film fully separates the surfaces, so that the film thickness is much larger than the surface roughness. In this regime hydrodynamic theory based on the Reynolds equation applies to incompressible isoviscous lubricants, while solid lubricants instead require plastic analysis. Friction is low and wear is essentially absent.[^R0455][^R0470][^R0490]

# Key facts

### Film formation and thickness
- Film thickness in thick-film lubrication is about 10 times the surface roughness of the mating surfaces.[^R0490]
- The thick film regime applies when the ratio of film thickness to composite roughness h/Sq is at least 10.[^R0470]
- With large die angles the system leaves the thick film regime and mean film thickness is roughly equal to the workpiece surface roughness.[^R0455]
- Rarely occurs in metalworking, except at die-workpiece interfaces with high viscosity lubricants and high speeds; the film is formed by wedge action of sliding surfaces and lubricant viscosity.[^R0490]

### Solid lubricants
- Soft solid lubricants such as waxes, soaps, polymers and soft metals can produce a thick film regime, usually more effectively than liquid lubricants at slow speeds.[^R0455][^R0456]
- Treating solid lubricants as viscous liquids is incompatible with their essentially plastic behaviour at low speeds, so plastic analysis is needed.[^R0455]
- For a rigid-plastic lubricant coating drawn through a die, the entrained film thickness is independent of speed and proportional to the applied coating thickness.[^R0455][^R0456]
- Entrained film thickness decreases sharply with increasing die entry angle and with increasing ratio of workpiece to lubricant flow strength; higher lubricant-workpiece adhesion and lower lubricant-die friction increase the film entrained.[^R0455][^R0456]
- At higher speeds (above about 1 m/s) the entrained wax film thickness decreases with speed, presumably due to thermal softening from plastic heating.[^R0455][^R0456]
- In the thick film regime with a solid lubricant the friction stress is usually taken as the shear strength of the lubricant, though pressure and temperature sensitivity of polymers should be included.[^R0456]

### Friction and analysis
- For incompressible isoviscous lubricants, local film thickness and pressure are linked by the Reynolds equation, and friction stress is approximately viscous shear divided by film thickness.[^R0455]
- Thick film friction is computed from the Reynolds equation for incompressible Newtonian laminar flow between smooth surfaces.[^R0470]
- Coefficient of friction in thick-film lubrication is generally between 0.001 and 0.02.[^R0490]

# Equations
- Reynolds equation for steady 2D film: $\frac{h^3}{12\mu}\frac{dp}{dx}=\frac{(U+V)}{2}h+C_1$, where $h$ is film thickness, $\mu$ lubricant viscosity, $p$ pressure, $x$ distance along the film, $U$ and $V$ the workpiece and tooling surface velocities, and $C_1$ a constant.[^R0455]
- Approximate friction shear stress: $\tau_f=\mu\frac{(U-V)}{h}$, where $\tau_f$ is friction stress, $\mu$ viscosity, $U-V$ the relative surface velocity and $h$ the film thickness.[^R0455]
- Film thickness ratio (semi-empirical, Wilson and Halliday): $H = \exp(A(\alpha)^B)$, where $H$ is the ratio of entrained film thickness to applied coating thickness for perfect adhesion and zero friction, and $\alpha$ is the die entry (semi-)angle.[^R0455][^R0456]
- $A = -66.1\exp(0.00972 S)$ and $B = 1.05 + 8.63/S$, where $S$ is the ratio of workpiece to lubricant flow strength.[^R0455][^R0456]

# Practical guidance
- Use plastic analysis rather than viscous-liquid treatment when modelling solid lubricant films at low speed.[^R0455]
- Include pressure and temperature sensitivity of polymer lubricants when estimating friction stress in the thick film regime.[^R0456]

# Related concepts

- [lubrication regime](/tribology/lubrication-regime.md)
- [reynolds equation](/tribology/reynolds-equation.md)
- [friction stress](/tribology/friction-stress.md)
- [coefficient of friction](/tribology/coefficient-of-friction.md)
- [mixed lubrication](/tribology/mixed-lubrication.md)
- [film thickness](/tribology/film-thickness.md)
- [boundary lubrication](/tribology/boundary-lubrication.md)

[^R0455]: Friction and Lubrication in Sheet Metal Forming (1978), p. 163, 168
[^R0456]: Drawbead Forces in Sheet Metal Forming (1978), p. 168
[^R0470]: Multi-scale friction modeling for sheet metal forming: The mixed lubrication regime (2015), p. 1, 2
[^R0490]: Roll Forming Handbook (2005), p. 193
