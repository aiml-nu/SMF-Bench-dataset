---
type: Process
title: sheet metal forming
description: Sheet metal forming permanently reshapes thin flat sheet into 3D parts by plastic deformation without removing material, mainly under in-plane tension with bending.
tags:
- sheet metal
- plastic deformation
- stamping
- deep drawing
- springback
- formability
aliases:
- sheet-metal forming
sources:
- id: R0085
  resource: /references/R0085.md
  title: 'Numerical Product Design: Springback Prediction, Compensation and Optimization'
- id: R0100
  resource: /references/R0100.md
  title: Yield Surface Identification of Functional Materials and Its Evolution Reflecting Deformation History under Complex Loadings
- id: R0144
  resource: /references/R0144.md
  title: Sheet Metal Working (Metal Forming Unit 4.1)
- id: R0147
  resource: /references/R0147.md
  title: Topology Optimization of a Stamping Die
- id: R0179
  resource: /references/R0179.md
  title: 'Description for 3542: Machine Tools, Metal Forming Types'
- id: R0192
  resource: /references/R0192.md
  title: 'Chapter 4: Aircraft Metal Structural Repair (Aviation Maintenance Technician Handbook - Airframe)'
- id: R0227
  resource: /references/R0227.md
  title: 'Sheet Metal Forming Explained: An Introduction To The Basics'
- id: R0228
  resource: /references/R0228.md
  title: 'Sheet Metal Forming: Process & Application'
- id: R0317
  resource: /references/R0317.md
  title: 'Applied Metal Forming: Including FEM Analysis'
- id: R0327
  resource: /references/R0327.md
  title: Mechanical Metallurgy of Flat-Rolled Metal Products (Chapter 1) in Handbook of Metalforming Processes
- id: R0384
  resource: /references/R0384.md
  title: Parametric Study of Dynamic Wrinkling in a Thin Sheet on Elastic Foundation
- id: R0403
  resource: /references/R0403.md
  title: 'Metal Forming Processes: Fundamentals (Z. Huda)'
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
- id: R0493
  resource: /references/R0493.md
  title: Mod-1 Lec-7 Sheet Metal Operations (Manufacturing Processes I)
- id: R0578
  resource: /references/R0578.md
  title: 'Chapter 11: sheetforming analysis - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Sheet metal forming is the cold, permanent plastic deformation of thin flat sheet, carried out in the plane of the sheet by tensile forces, to produce three-dimensional shapes without removing material [^R0144][^R0227][^R0327]. A sheet blank is formed with a die, punch and blankholder, usually in a press [^R0147][^R0228]. The process is mainly bending and stretching with little thickness change [^R0403][^R0412]. It is widely used for automotive panels, packaging and household appliances [^R0085].

# Key facts

### Definition and scope
- Sheet metal forming is distinct from bulk forming such as forging, extrusion, rolling and wire drawing [^R0412][^R0144].
- Processes include shearing, blanking, piercing, bending, deep drawing, stretching, roll forming, spinning and tube forming [^R0403][^R0412][^R0179].
- The process is versatile and cost-effective, with material savings [^R0327].
- It forms bodies with two large dimensions and one small thickness, and the sheet cannot be kept within closed dies [^R0317].

### Stress state and loading
- Sheet forming is subjected to biaxial stresses, whereas bulk forming is mostly compressive and triaxial [^R0144].
- Compressive forces cause buckling, folding and wrinkling, so tensile loading is used and thickness is kept to avoid necking and failure [^R0144].
- Typical sheet forming is quasi-static, with principal loading by in-plane tension and some bending, so inertial forces may be neglected without loss of accuracy [^R0578].
- Through-thickness stresses and in some cases bending stresses can be neglected in simulation [^R0578].
- Elastic strains are usually small and ignored, except springback, where the unloaded elastic shape change is large [^R0403].

### Contact and friction
- Nearly all FEM nodes in a sheet mesh contact the tooling at some stage, so the process depends more on friction and contact than most bulk forming [^R0578].
- Friction at the tool-metal interface is controlled by press conditions, lubrication, tool material, surface condition and strip surface condition [^R0144].
- Contact is continuously changing during stamping [^R0412][^R0327].

### Materials and thickness
- Typical materials include stainless steel, aluminum, titanium and copper, chosen for formability and performance under stress [^R0227].
- Low carbon steel is the most common sheet material due to low cost, good strength and high formability; aluminium and titanium are used for aerospace light-weight parts [^R0493].
- Sheet thickness usually ranges from 0.5 mm to 6 mm [^R0227].
- Aluminum aircraft parts are usually formed at room temperature [^R0192].

### Accuracy and defects
- Significant plastic deformation causes anisotropic hardening, which can affect final dimensional accuracy [^R0100].
- Wrinkling and other instabilities limit productivity and quality [^R0384][^R0147].
- A sheet under time-varying tension may wrinkle through parametric excitation [^R0384].
- Tearing, uneven stretching and distortion mostly originate in design and process planning [^R0228].

### Economics and advantages
- Parts are lighter and can have more complex shapes than casting or forging parts [^R0493][^R0085].
- Forming produces less scrap and waste than machining and reduces secondary machining [^R0227][^R0228].
- It suits high-volume production with fast cycle times [^R0228][^R0227].
- Stamping dies are costly and time-consuming to design and produce, though the process is inexpensive at large quantities [^R0578].
- Determining process design has traditionally required costly trial and error, and simulation is increasingly used [^R0085][^R0327].
- The choice of forming method depends on bend complexity, material type, thickness, temper and part size [^R0192].

### Tooling
- Tools normally consist of a die, a punch and a blankholder, with die and punch called lower and upper die [^R0147].
- Upper tool members attach to the press slide, and the lower member is clamped or bolted to the press bolster [^R0147].

# Equations
No equations are given in the source notes.

# Practical guidance
- Consider material choice, forming method and tool design together when planning the process [^R0228].
- Select material with the strength-to-weight ratio in mind and optimise the process accordingly [^R0412].
- Use computer simulation and finite-element analysis for tool and die design [^R0327].

# Related concepts

- [springback](/springback_residual/springback.md)
- [deep drawing](/process_design_simulation/deep-drawing.md)
- [stretch forming](/plasticity/stretch-forming.md)
- [friction](/tribology/friction.md)
- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [shearing](/tooling_equipment/shearing.md)
- [wrinkling](/quality_defects/wrinkling.md)
- [formability](/formability_failure/formability.md)
- [finite element analysis](/process_design_simulation/finite-element-analysis.md)
- [anisotropic hardening](/hardening_microstructure/anisotropic-hardening.md)
- [yield surface](/plasticity/yield-surface.md)
- [formability limit](/formability_failure/formability-limit.md)

[^R0085]: Numerical Product Design: Springback Prediction, Compensation and Optimization (2008), p. 1
[^R0100]: Yield Surface Identification of Functional Materials and Its Evolution Reflecting Deformation History under Complex Loadings (2025), p. 31
[^R0144]: Sheet Metal Working (Metal Forming Unit 4.1) (), p. 3, 4
[^R0147]: Topology Optimization of a Stamping Die (2006), p. 10, 11
[^R0179]: Description for 3542: Machine Tools, Metal Forming Types (), p. 2
[^R0192]: Chapter 4: Aircraft Metal Structural Repair (Aviation Maintenance Technician Handbook - Airframe) (), p. 2
[^R0227]: Sheet Metal Forming Explained: An Introduction To The Basics (2025), p. 1, 2, 6
[^R0228]: Sheet Metal Forming: Process & Application (), p. 1, 2
[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 30
[^R0327]: Mechanical Metallurgy of Flat-Rolled Metal Products (Chapter 1) in Handbook of Metalforming Processes (1999), p. 3
[^R0384]: Parametric Study of Dynamic Wrinkling in a Thin Sheet on Elastic Foundation (2012), p. 1, 2
[^R0403]: Metal Forming Processes: Fundamentals (Z. Huda) (2024), p. 174, 175
[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 5
[^R0493]: Mod-1 Lec-7 Sheet Metal Operations (Manufacturing Processes I) (2009), p. 5, 6
[^R0578]: Chapter 11: sheetforming analysis - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 1
