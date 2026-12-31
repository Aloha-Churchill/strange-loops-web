---
title: "Circuit City!"
kind: school
where: eth
sort_date: "2025-09-01"
when: Computer Graphics, Autumn 2025
summary: A city built out of a circuit board, rendered with our own ray tracer. Finalist in the course's 2025 rendering competition.
image: circuit-city.webp
alt: A night city made of circuit parts. LED towers, glowing orange board traces, a red ring coil and a heat sink, with an orange sunset behind.
caption: Circuit City, rendered with our extended ray tracer.
with: Sacha Marchon
tools: C++, Nori, Blender
links:
  - name: Competition Stream
    url: https://www.youtube.com/watch?v=t-LSzPpZh8o
---

Computer graphics was one of my favorite courses this semester. Throughout the course, we built out different features of a basic ray tracer (called Nori, like the seaweed!) and the end project was to choose a set of features to add on and then render a creative scene that fit a certain theme. The theme this year was "Out of Proportion". 

My teammate and I decided to build a "Circuit City" for our project. 


It is a city at dusk built out of electronics. LEDs are the lit windows and board traces are the glowing streets, with a coil and a heat sink among the buildings. The scene was modeled in Blender. It was a finalist in the course’s 2025 rendering competition.

We added a Disney BSDF with roughness, anisotropic, clearcoat and metallic parameters, and an iridescence BSDF. The camera model is realistic, with a fisheye lens, vignetting and focus. We also added environment mapping, images as textures and the Henyey-Greenstein phase function for scattering in volumes.

The volumes are stored as OpenVDB grids [[2]](#ref-2). Getting OpenVDB into Nori meant moving its dependencies to vcpkg, OpenEXR included. It also meant rewriting the BVH, which had depended on TBB. We checked the volumes by rendering the same bunny in Nori and in Mitsuba [[3]](#ref-3). Glowing volumes read a temperature grid from the VDB file. A blackbody function turns each temperature into a color, and the integrator adds that emission at each point it queries. An extra per-channel luminance scale turns the brightness up or down.

The final image is 4K at 512 samples per pixel and took about 40 minutes to render. We tonemapped it from ACEScg to sRGB with oiiotool and tripled the brightness.

References:

1. {:#ref-1} [Nori](https://wjakob.github.io/nori/)
2. {:#ref-2} [OpenVDB](https://www.openvdb.org/)
3. {:#ref-3} [Mitsuba](https://www.mitsuba-renderer.org/)
