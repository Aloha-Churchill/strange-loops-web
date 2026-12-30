---
title: "Lasercut Lantern"
kind: personal
where: personal
sort_date: "2026-11-01"
when: November 2026
summary: A plywood icosahedron lantern, designed with Claude, laser cut and held together by 3D-printed brackets.
image: lantern-lasercut.webp
alt: Inside a laser cutter, a row of triangular plywood panels with patterns of round holes has just been cut, with the laser head finishing the last panel.
caption: The laser cutter finishing a row of lantern panels.
tools: Claude, Python, SVG, laser cutting, 3D printing
---

The Student Project House at ETH is a great resource, and I thought it would be nice to try a few personal projects for the coming holiday season. There was a lantern festival, the “Lichterschwimmen”, that was coming up in Zurich, and I thought the idea of making a lantern would be fun.

I reawakened my dormant Pinterest account and looked for some inspiration into different lantern designs. And [this laser cut one](https://www.pinterest.com/pin/1114429870326851824/) caught my eye. I can’t entirely tell if this image is AI generated or not, but either way the idea of a projected pattern I found quite beautiful.

<figure>
  <img src="{{ '/assets/img/portfolio/lantern-pinterest.webp' | relative_url }}" alt="A rectangular wooden lantern with swirling laser-cut patterns, lit from inside and casting the pattern onto the wall behind it, next to a vase of lavender." loading="lazy" decoding="async">
  <figcaption>Pretty! Image: <a href="https://www.pinterest.com/pin/1114429870326851824/">Pinterest</a>.</figcaption>
</figure>

I’ve been enjoying experimenting with the Claude Artifacts and asked it to design me “an icosahedron lantern with different pattern types and parameters to vary with sliders, one face should stay open for the bulb”.

In human time, that took about 30 seconds. The next step was to figure out how to attach the pieces. After brainstorming with a friend, it seemed that having internal supports which would be glued to two faces of the triangular pieces was a good option. This was simple, and by this time, I had settled on having an LED inside the lantern instead of a flame. I then prompted Claude to create a “3D printing file for internal supports that are the same length as each side and do not cover the holes”. I also had Claude convert this into the Prusa slicer (3D printing software) file type and it was able to do this in a jiffy.

<figure>
  <img src="{{ '/assets/img/portfolio/lantern-studio.webp' | relative_url }}" alt="The lantern panel studio. On the left, one triangular panel to scale with rings of round holes. On the right, the whole icosahedron lantern lit from inside. Below, the stats: 55 holes, smallest hole 3.4 mm, largest 8.5 mm, narrowest bridge 3.2 mm, 14 percent open area." loading="lazy" decoding="async">
  <figcaption>The panel studio built with Claude: one panel to scale, the lantern in 3D and the cutting numbers.</figcaption>
</figure>

Before settling on dots, I compared five patterns: a Sierpinski triangle, a geodesic grid, halftone dots, Voronoi cells and concentric rings, each checked for how much light gets through and how thin the wood gets.

<figure>
  <img src="{{ '/assets/img/portfolio/lantern-patterns.webp' | relative_url }}" alt="Five triangular panel patterns side by side, each labelled with its open area and minimum bridge width, plus a cross-section of the edge showing the hidden bracket and a small glowing gap between panels." loading="lazy" decoding="async">
  <figcaption>The five candidate patterns, with their open area and thinnest bridge, and a cross-section of how the bracket hides behind the border.</figcaption>
</figure>

<figure>
  <img src="{{ '/assets/img/portfolio/lantern-prusa.webp' | relative_url }}" alt="PrusaSlicer with a print bed full of long, thin green lantern brackets laid out in rows." loading="lazy" decoding="async">
  <figcaption>The brackets in PrusaSlicer.</figcaption>
</figure>

It turns out that I overestimated the drying strength and time of the glue that I had bought. Because each wooden piece is at an angle, it was quite a delicate job to balance the two wooden pieces with the bracket while it was drying. It became quickly apparent that this method was not going to work.

This project is on hold for the time being. I think hinges with small screws might be the best way to go here. After 19 are put in, I believe the structural stability will be sufficient. Because they are equilateral triangles, this also allows for the possibility of making miniature tetrahedron lanterns, maybe for an ornament or something like this.

It is just astonishing how efficient and effective AI tools have become. I quite enjoyed using Claude for this project, as it sped up the timeline considerably and made it easy to configure and adapt the project. At the time of writing this, the Claude 3D build feature was just released, and on an initial trial, I am absolutely stunned by its capabilities for mechanical design and excited to test and design with this new tool more.

Resources:

- [Student Project House](https://sph.ethz.ch/)
- [Pinterest](https://www.pinterest.com/pin/1114429870326851824/)
- Claude Code
