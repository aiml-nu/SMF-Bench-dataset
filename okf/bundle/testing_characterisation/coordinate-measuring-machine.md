---
type: Equipment
title: coordinate measuring machine
description: A probe-based metrology machine that measures workpiece points by contact to verify dimensions, shape and GD&T with high accuracy.
tags:
- metrology
- inspection
- cmm
- gd&t
- quality control
- dimensional measurement
sources:
- id: R0328
  resource: /references/R0328.md
  title: 'TO 34-1-10 Technical Manual: Machining Equipment and Fundamentals'
- id: R0362
  resource: /references/R0362.md
  title: First Results of SRF Cavity Fabrication by Electro-Hydraulic Forming at CERN
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
A coordinate measuring machine (CMM) is a probe-based metrology device that measures points on a workpiece by physical contact, operated manually or under CNC control. It is used for high-accuracy dimensional and GD&T inspection. In sheet metal forming work, CMMs have been used to measure formed part contours at several planes to quantify shape deviations [^R0362].

# Key facts

### Measurement principle
- CMMs capture measurements by physically contacting the workpiece surface at specific points using a probe [^R0328].
- Inner contours of half-cells were measured with a coordinate measuring machine at several planes, with eight contours per half-cell [^R0362].

### Accuracy and use
- CMM accuracy is typically 0.001 to 0.01 mm, which makes CMMs preferred for quality control and GD&T verification [^R0328].

### Environment and requirements
- CMMs require a temperature-controlled environment within ±1 °C, stable fixturing and trained operators [^R0328].

### Machine types
- Bridge CMMs are the most common type [^R0328].
- Gantry CMMs suit large, heavy parts [^R0328].
- Cantilever CMMs suit production lines [^R0328].
- Articulating-arm CMMs suit large or immovable parts [^R0328].

# Practical guidance
- Select the CMM type to match part size and location: gantry for large heavy parts, cantilever for production lines, articulating-arm for large or immovable parts [^R0328].
- Provide a temperature-controlled environment within ±1 °C, stable fixturing and trained operators before relying on CMM results [^R0328].

# Related concepts

- [3D scanner](/testing_characterisation/3d-scanner.md)
- [shape accuracy of half-cells](/quality_defects/shape-accuracy-of-half-cells.md)

[^R0328]: TO 34-1-10 Technical Manual: Machining Equipment and Fundamentals (2025), p. 255, 257, 258, 259, 260
[^R0362]: First Results of SRF Cavity Fabrication by Electro-Hydraulic Forming at CERN (2015), p. 5
