---
title: "Two-Way Coupled PCISPH Fluid & Deformable FEM"
kind: school
where: eth
sort_date: "2026-09-01"
when: Physically Based Simulation, Autumn 2026
summary: A fish, swaying kelp and 1.1 million water particles that push on each other.
image: underwater-fish-poster.webp
alt: A blue fish swims along a sandy canyon floor between rock walls, with kelp on both sides.
video: underwater-fish.mp4
poster: underwater-fish-poster.webp
video_caption: The final render. The fish swims through the canyon and the kelp moves in the water it pushes.
with: Alexander Bertrand, Oscar Jauffret and Niels Niederwieser
tools: C++, CUDA, Blender
math: true
---

Our team of four built an underwater scene for the Physically Based Simulation course at ETH. A fish swims through a canyon and the kelp moves when the fish swims past. The water is simulated with smoothed particle hydrodynamics (SPH) and the deformable sea life with finite elements (FEM). The two are coupled so they push on each other.

**PCISPH.** For the water we used Predictive-Corrective Incompressible SPH (PCISPH), from [Solenthaler and Pajarola (2009)](https://doi.org/10.1145/1531326.1531346) [[1]](#ref-1). In traditional SPH, each particle’s pressure is computed directly from its density. In PCISPH, we solve for the pressure with an iterative correction loop.

First, we find each particle’s neighbours on a uniform grid and compute the non-pressure forces, gravity and viscosity. That happens once per substep. Then the loop. Pressure starts at zero. We predict where the particles would move with the current pressure, measure the density there, and add a pressure correction proportional to the density error, scaled by a precomputed factor, delta. We repeat that three to fifty times, until the average compression is below 0.1 percent.

The fluid sees the tank walls and the deformable fish skin through boundary particles ([Akinci et al. 2012](https://doi.org/10.1145/2185520.2185558) [[2]](#ref-2)): one layer of weighted boundary particles on both. For time integration we use explicit symplectic Euler, split into CFL substeps of at most 1 ms.

**Sphere towing tests.** We towed a sphere to check that water pushes on bodies with the right force: a 20 cm sphere towed at 0.2 m/s, where at 100× water viscosity we expected the drag to follow Schiller-Naumann. In ours, drag fell with velocity, so the extra drag is particle noise, which viscosity damps. With gravity on, hydrostatic pressure turned small particle asymmetries into far too much drag.

SPH’s discrete pressure force is only accurate when every particle’s neighbourhood is uniform and symmetric. In a moving flow, particles never stay that way, so we had to adjust. This then made us adjust for the fish in water. So the fish swim in a sealed tank, at higher viscosity, without fluid gravity. For a rigid 1 m fish at 0.3 m/s, the drag goes from 1.49 N with no viscosity down to 0.86 N at 100× water viscosity.

**Choosing the timestep.** Finally, we want to determine the timestep for each simulation step. The CFL condition determines the timestep. No particle may move more than a quarter of a smoothing length per step, so the step length comes from the current maximum velocity and acceleration, capped at 1 ms. That step length also sets delta.

$$
\Delta t = \min\left(0.25\,\frac{h}{v_{max}},\; 0.25\sqrt{\frac{h}{a_{max}}},\; 1\,\text{ms}\right)
$$

A dam break with 12,000 particles blows up at one step per 16.7 ms frame. The particles move too far in a single step, compress by 25 to 72 percent and tunnel through the wall. The run stops at 1.4 seconds. With CFL substeps the compression stays at or below 1 percent within 3 passes of the correction loop. That is close to the 3.24 to 4.46 passes Solenthaler and Pajarola [[1]](#ref-1) report at timesteps of 0.6 to 1.3 ms.

The final canyon scene has 1.1 million fluid particles, 265,000 rock boundary particles, one fish and 60 kelp stalks, at 5.1 seconds per frame on one GPU.

References:

1. {:#ref-1} [Solenthaler & Pajarola, Predictive-corrective incompressible SPH (2009)](https://doi.org/10.1145/1531326.1531346)
2. {:#ref-2} [Akinci et al., Versatile rigid-fluid coupling for incompressible SPH (2012)](https://doi.org/10.1145/2185520.2185558)
3. {:#ref-3} Claude Code
