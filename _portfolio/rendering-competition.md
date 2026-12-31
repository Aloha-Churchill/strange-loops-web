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

My teammate and I decided to build a "Circuit City" for our project. We split up the work and my teammate worked on adding an iridescence BSDF, dielectric effect, and realistic camera model that supported multiple different lenses and options like fisheye, vignetting, and parameterizing focus. I worked on the Blender modeling, Disney BSDF (clearcoat, anisotropic, metallic, ...), environment mapping, and supporting hetereogeneous volumetric media. The rendering competition was streamed on YouTube and linked below for more information on how the scene was created!

<figure>
  <img src="{{ '/assets/img/portfolio/circuit-city-poster.webp' | relative_url }}" alt="Our competition poster on a black background. On the left, a story in colourful monospace text about electrons who got bored of flat motherboards and built Circuit City. On the right, the render of the city, and below it a list of the features we added to Nori, signed Aloha Churchill and Sacha Marchon." loading="lazy" decoding="async">
  <figcaption>Our preview poster for the rendering competition, with the story of Circuit City and the features we added to Nori.</figcaption>
</figure>

References:

1. {:#ref-1} [Nori](https://wjakob.github.io/nori/)
2. {:#ref-2} [OpenVDB](https://www.openvdb.org/)
3. {:#ref-3} [Mitsuba](https://www.mitsuba-renderer.org/)
