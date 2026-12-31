---
title: "Optimizing the Social Force Model"
kind: school
where: eth
sort_date: "2026-02-03"
when: Advanced Systems Lab, Spring 2026
summary: "Making a pedestrian crowd simulation run as fast as possible on a single CPU core."
card_image: crowd-simulation-card.webp
with: Alexander Bertrand, Magdalena Heeg and Oscar Jauffret
tools: "C++, AVX-512"
links:
  - name: Report (PDF)
    file: /assets/docs/speeding-up-the-social-force-model.pdf
---

Our group chose to optimize Social Force Model of Helbing and Molnár (1995) [[1]](#ref-1) on a single AVX-512 CPU core for the Advanced Systems Lab course at ETH. This model treats each pedestrian as a particle pushed around by “social forces”. There is a pull towards their goal and a push away from walls and other pedestrians. The push between pedestrians has to be computed for every pair, so it scales with n² and takes over 99% of the runtime, and so this is the part we focused on optimizing.

We started from our own C++ baseline and made a little visualization tool that used the SFML library and a JSON config for barrier setup that the pedestrians had to navigate around. 

## Optimizations
We coded three primary optimization passes
1. Scalar & algebra cleanup: Reused pairwise distances, replaced divisions and square roots with `rsqrt14`, and eliminated branches so the compiler could auto-vectorize.
2. AVX-512 + ILP: Hand-wrote AVX-512 intrinsics and unrolled the inner loop 4× to hide instruction latency.
3. Spatial partitioning: Restricted repulsion checks to neighboring grid cells. This had to be carefully done, because the pedestrian-pedestrian forces are anisotropic (depends on velocity of pedestrians), so we had to calculate an lower bound for the grid size based on the pedestrian maximum velocity.

Something interesting that my teammate discovered was that a large part of the pipeline was being flushed by branch mispredictions, even though the code had no branches left. The cause was the exp function. Some of its results were so close to zero that they became denormals, and the processor handles those with a slow block of microcode. Turning on the Flush-to-Zero (FTZ) and Denormals-are-Zero (DAZ) hardware flags rounds those values to zero, which improved our performance dramatically!

For fun, we also ran the simulation on OpenStreetMap [[2]](#ref-2) data of the ETH Zentrum campus using Claude Code.

References:

1. {:#ref-1} [Helbing & Molnár, Social force model for pedestrian dynamics (1995)](https://doi.org/10.1103/PhysRevE.51.4282)
2. {:#ref-2} [OpenStreetMap](https://www.openstreetmap.org/)
3. {:#ref-3} [SLEEF, SIMD Library for Evaluating Elementary Functions](https://sleef.org/)
4. {:#ref-4} [PAPI, Performance Application Programming Interface](https://icl.utk.edu/papi/)
