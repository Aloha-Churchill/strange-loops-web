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

I took the Physically Based Simulation course at ETH this past semester. For our course project, we could choose do simulate almost anything. Our group was interested in coupling multiple techniques we learned in class and ended up deciding on fluid based simulation with FEM components in an underwater ocean scene.

## Fluid Simulation

For the water we used Predictive-Corrective Incompressible SPH (PCISPH), from [Solenthaler and Pajarola (2009)](https://doi.org/10.1145/1531326.1531346) [[1]](#ref-1). In traditional SPH, each particle’s pressure is computed directly from its density. In PCISPH, we solve for the pressure with an iterative correction loop. This allows for taking bigger timesteps than in traditional SPH because in SPH, the stiffness has to be huge to simulate the incompressibility of water, and thus makes the numerical stablity shakey unless very small time steps are taken.



The fluid sees the tank walls and the deformable fish skin through boundary particles ([Akinci et al. 2012](https://doi.org/10.1145/2185520.2185558) [[2]](#ref-2)), which basically adds one layer of weighted boundary particles on both.




## Choosing the timestep

Finally, we needed to choose the timestep for each simulation step, because we noticed that some timesteps resulted in a degenerate simulation. We used the principle of the CFL condition which is a way of determining which timestep to choose. The basic principle is that no particle may move more than a quarter of a smoothing length per step. Here's the formula.

$$
\Delta t = \min\left(0.25\,\frac{h}{v_{max}},\; 0.25\sqrt{\frac{h}{a_{max}}},\; 1\,\text{ms}\right)
$$

## Modeling the final scene

My teammate trained a fish model to move to target waypoints with a PID controller. Basically the PID controller compares the current position against the active target and generates a command. This command is then transformed into a sine-wave CPG which integrates the phase down the fish spine and allows the fish to curve and deform with FEM stresses and move through the fluid.

We modeled the final scene with free, online blender assets and the Blender MCP in Claude to build the scene and place the camera to track the fish. 

The final canyon scene has 1.1 million fluid particles, 265,000 rock boundary particles, one fish and 60 kelp stalks, at 5.1 seconds per frame on one GPU.

References:

1. {:#ref-1} [Solenthaler & Pajarola, Predictive-corrective incompressible SPH (2009)](https://doi.org/10.1145/1531326.1531346)
2. {:#ref-2} [Akinci et al., Versatile rigid-fluid coupling for incompressible SPH (2012)](https://doi.org/10.1145/2185520.2185558)
3. {:#ref-3} Claude Code
