---
type: Test Method
title: circle grid analysis
description: Strain measurement technique that etches or prints a grid of small circles on a sheet blank and derives principal surface strains from the deformed ellipses.
tags:
- strain measurement
- circle grid
- principal strains
- forming limit
- sheet metal
- etching
sources:
- id: R0120
  resource: /references/R0120.md
  title: A sheet metal necking formability diagram for nonlinear strain paths
- id: R0132
  resource: /references/R0132.md
  title: 'Mechanics of Sheet Metal Forming, Week 3 Lecture 6: Sheet Deformation in Plane Stress'
- id: R0317
  resource: /references/R0317.md
  title: 'Applied Metal Forming: Including FEM Analysis'
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
- id: R0420
  resource: /references/R0420.md
  title: 'Hyperplasticity: Increased forming limits at high workpiece velocity'
- id: R0433
  resource: /references/R0433.md
  title: Experimental characterization of sheet metal deformation during electro-hydraulic forming
- id: R0444
  resource: /references/R0444.md
  title: Formability of steel sheet in high velocity impact
- id: R0550
  resource: /references/R0550.md
  title: Tube and Sheet Metal Forming Processes and Applications (ed. G. Centeno)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Circle grid analysis is a post-forming strain measurement technique in which a grid of small circles of known diameter is printed or etched on a sheet blank. After deformation the circles become ellipses whose axes give the in-plane principal strains. It is used to determine in-plane surface strains of formed parts, including near the neck, and to construct the forming limit curve. The method gives only the final strain distribution, not its history [^R0433].

# Key facts

### Method and grid
- A grid of circles of known diameter d0 (e.g. 10 mm or 20 mm) is printed on the undeformed sheet; after forming the circles become ellipses with major and minor diameters d1 and d2 [^R0132].
- Circles of 2.54 mm diameter were electrolytically etched on blanks, and the major and minor axes of the ellipses give major and minor strains [^R0444].
- Circles are etched on the sheet before deformation; after deformation the ellipse axes give local principal strains near the neck [^R0412].
- Circles of 0.75 mm diameter with 1.5 mm center spacing were etched on the outer surface of incrementally expanded tubes and measured with an automatic system [^R0550].
- A 5 mm square grid was electrochemically etched through a stencil and deformed dimensions were measured from scans at 1200 dpi [^R0120].
- Digital image correlation systems can be used instead of etched grids [^R0120].

### Grid size and localisation
- Smaller grid circles allow strain to be measured in a more localised region; the notes give 10 mm rather than 20 mm as an example [^R0132][^R0412].
- Circle grids with very small diameters do not give reliable fracture strains because deformation around cracks is inhomogeneous [^R0550].

### Advantages and limits
- Circle grids are preferred over square grids because circles map directly to ellipses of the principal strain directions [^R0132].
- The technique measures only the final strain distribution and cannot give the strain or strain-rate history at different locations [^R0433].

### Strain states
- In plane strain stretching the short axis of the deformed circle stays constant, so the minor strain is zero while the major axis increases [^R0317].
- The third principal strain is obtained from the thickness change of the sheet [^R0317].
- Changes in axis lengths of distorted circles give major and minor strains [^R0420].

# Equations
- Major and minor principal strains from deformed diameters d1, d2 and original diameter d0: $\varepsilon_1=\ln\frac{d_1}{d_0}$, $\varepsilon_2=\ln\frac{d_2}{d_0}$ [^R0132].
- Nominal strains from ellipse axes a, b, circle diameter d, thickness t0 and t: $e_1=\frac{a-d}{d}$ (major in-plane), $e_2=\frac{b-d}{d}$ (minor in-plane), $e_3=\frac{t-t_0}{t_0}$ (thickness) [^R0317].
- Current thickness from constant volume of the grid, where $t_0$ is original thickness, $d_0$ original circle diameter, $d_1$ and $d_2$ major and minor ellipse diameters: $t=t_0\,\frac{d_0^2}{d_1 d_2}$ [^R0412].

# Related concepts

- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [forming limit curve](/formability_failure/forming-limit-curve.md)
- [marciniak test](/testing_characterisation/marciniak-test.md)
- [strain locus](/formability_failure/strain-locus.md)
- [principal strain](/plasticity/principal-strain.md)
- [strain path](/formability_failure/strain-path.md)
- [plane strain stretching](/formability_failure/plane-strain-stretching.md)
- [strain signature](/formability_failure/strain-signature.md)
- [effective strain](/plasticity/effective-strain.md)
- [strain ratio](/plasticity/strain-ratio.md)
- [localized necking](/formability_failure/localized-necking.md)
- [digital image correlation](/testing_characterisation/digital-image-correlation.md)

[^R0120]: A sheet metal necking formability diagram for nonlinear strain paths (2019), p. 4, 10
[^R0132]: Mechanics of Sheet Metal Forming, Week 3 Lecture 6: Sheet Deformation in Plane Stress (), p. 1, 2, 5
[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 448, 449
[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 84, 85, 87, 133, 142
[^R0420]: Hyperplasticity: Increased forming limits at high workpiece velocity (1994), p. 1
[^R0433]: Experimental characterization of sheet metal deformation during electro-hydraulic forming (2011), p. 2
[^R0444]: Formability of steel sheet in high velocity impact (2005), p. 3
[^R0550]: Tube and Sheet Metal Forming Processes and Applications (ed. G. Centeno) (2022), p. 1, 41, 44
