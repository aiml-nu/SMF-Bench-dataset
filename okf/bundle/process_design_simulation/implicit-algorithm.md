---
type: Model
title: implicit algorithm
description: Time-integration finite element solver that is not limited by time-increment size and suits quasi-static sheet forming and springback calculation through iteration.
tags: []
sources:
- id: R0354
  resource: /references/R0354.md
  title: Research on Springback Simulation in Rubber Diaphragm Forming of Aircraft U-Shaped Parts Based on Autoform
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Time-integration finite element solver that is not limited by time-increment size and suits quasi-static sheet forming and springback calculation through iteration.

# Key facts

- For quasi-static sheet forming the implicit algorithm converges rapidly through iteration and is claimed to be superior for springback prediction than explicit approaches.[^R0354]
- In AutoForm the shell element degrees of freedom are reduced from 6 to 2 by determining sheet shape from die position, cutting computational effort by 96%.[^R0354]

# Equations

- $\begin{bmatrix}K_{Mnn}+K_{Gnn} & K_{Mnt}+K_{Gnt}\\ K_{Mtn}+K_{Gtn} & K_{Mtt}+K_{Gtt}\end{bmatrix}\begin{bmatrix}\Delta u_n\\ \Delta u_t\end{bmatrix}=-\begin{bmatrix}R_n\\ F_t-R_t\end{bmatrix}$ — Decoupled iterative system: K_M is membrane tangential stiffness, K_G is stiffness from initial stress, Delta u is displacement increment, R is nodal residual force and F_t is tangential friction force (subscripts n and t denote normal and tangential parts).[^R0354]

# Related concepts

- [springback](/springback_residual/springback.md)
- [finite element simulation](/process_design_simulation/finite-element-simulation.md)

[^R0354]: Research on Springback Simulation in Rubber Diaphragm Forming of Aircraft U-Shaped Parts Based on Autoform (2025), p. 4, 5
