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
---

Our team of four optimized the Social Force Model of Helbing and Molnár (1995) [[1]](#ref-1) on a single AVX-512 CPU core for the Advanced Systems Lab course at ETH. The model treats each pedestrian as a particle pushed around by “social forces”. There is a pull towards their goal and a push away from walls and other pedestrians. The push between pedestrians has to be computed for every pair, so it scales with n² and takes over 99% of the runtime.

We started from our own C++ baseline. We reused each pair’s distance, replaced square roots with the rsqrt14 intrinsic, removed branches and let the compiler vectorize. Then we vectorized by hand with AVX-512 intrinsics and unrolled the loop 4× to hide latency. This gave a 36.29× speedup and 17.31 flops per cycle, which is 99.3% of the peak for our instruction mix. Spatial partitioning only compares pedestrians in neighbouring grid cells and pushed the speedup to 63.34×. We also ran the simulation on OpenStreetMap [[2]](#ref-2) data of the ETH Zentrum campus.

Something interesting that my teammate discovered was that a large part of the pipeline was being flushed by branch mispredictions, even though the code had no branches left. The cause was the exp function. Some of its results were so close to zero that they became denormals, and the processor handles those with a slow block of microcode. Turning on the Flush-to-Zero (FTZ) and Denormals-are-Zero (DAZ) hardware flags rounds those values to zero. We lost a little precision and got a massive speedup.

References:

1. {:#ref-1} [Helbing & Molnár, Social force model for pedestrian dynamics (1995)](https://doi.org/10.1103/PhysRevE.51.4282)
2. {:#ref-2} [OpenStreetMap](https://www.openstreetmap.org/)
3. {:#ref-3} [SLEEF, SIMD Library for Evaluating Elementary Functions](https://sleef.org/)
4. {:#ref-4} [PAPI, Performance Application Programming Interface](https://icl.utk.edu/papi/)
