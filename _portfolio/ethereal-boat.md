---
title: "Ethereal boat: an origami boat modeled in CAD"
kind: personal
where: personal
sort_date: "2024-02-01"
when: February 2024
summary: A paper boat modeled in Onshape, then floated on shader ripples with firefly lights in Three.js.
image: ../etheral_boat/second_attempt_onshape.webp
alt: A folded paper boat modeled in Onshape, shown with the front, top and right planes.
caption: "The boat in Onshape"
video: ../etheral_boat/boat_mp4.mp4
poster: ../etheral_boat/boat-poster.webp
video_caption: The finished scene in the browser, with ripples under the boat and small lights drifting around it.
tools: Onshape, Three.js, GLSL shaders, JavaScript
links:
  - name: Code
    url: https://github.com/Aloha-Churchill/origami-boat
---

When I was traveling, I saw a beautiful sculpture of an origami boat made out of sheet metal.

<figure>
  <img src="{{ '/assets/img/portfolio/papirbaaden.webp' | relative_url }}" alt="A large sheet-metal sculpture of a folded paper boat floating on a river, with trees and a building behind it." loading="lazy" decoding="async">
  <figcaption><strong>Papirbåden</strong> (“The Paper Boat”) in Odense.</figcaption>
</figure>

As I am trying to learn a little more about 3D modeling with some personal projects, I was curious to try to recreate this idea.

I also have been wanting to learn more about shaders, and so after I was done with the model, exported it as glTF and loaded it into Three.js. The ripples are a fragment shader written in GLSL with rings that grow over time and blur at the edges with `smoothstep` and fade out. The fireflies are point lights on slow orbits around the boat, with a little random drift in height so they look less mechanical. A fun little project.
