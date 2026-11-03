---
type: Equipment
title: parallel computing
description: Parallel computing distributes finite element computations over many processors via domain or subdomain decomposition, which is needed for very large microstructure meshes.
tags:
- parallel computing
- domain decomposition
- finite element
- subdomain decomposition
- parallel efficiency
- iterative solvers
sources:
- id: R0007
  resource: /references/R0007.md
  title: Some elements of microstructural mechanics
- id: R0577
  resource: /references/R0577.md
  title: 'Chapter 12: recent research topics - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Parallel computing runs finite element computations on several processors by splitting the domain into subdomains. It is needed for huge microstructure meshes. Iterative solvers parallelise more readily than direct solvers. [^R0007][^R0577]

# Key facts
- A 3D finite element simulation of a two-phase material with 88200 quadratic bricks (about 1.1 million degrees of freedom) ran on 32 processors. [^R0007]
- Subdomain decomposition methods exploit the mechanical problem structure and gave a large efficiency increase over automatic loop distribution. [^R0007]
- Parallel efficiency is the speed-up divided by the number of processors. [^R0577]
- A test on an IBM SP2 gave efficiencies of 95% for 16 processors and 80% for 34 processors. [^R0577]

# Equations
- $E_f = S_u / n_{proc}$, where $E_f$ is the parallel efficiency, $S_u$ is the speed-up, and $n_{proc}$ is the number of processors. [^R0577]

# Practical guidance
- Prefer iterative solvers over direct solvers when parallelising, since they parallelise more readily. [^R0007][^R0577]
- Use subdomain decomposition that exploits the mechanical problem structure rather than automatic loop distribution. [^R0007]

# Related concepts

- [finite element method](/process_design_simulation/finite-element-method.md)
- [iterative linear solver](/process_design_simulation/iterative-linear-solver.md)
- [multigrid method](/process_design_simulation/multigrid-method.md)

[^R0007]: Some elements of microstructural mechanics (2003), p. 7, 8
[^R0577]: Chapter 12: recent research topics - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 22
