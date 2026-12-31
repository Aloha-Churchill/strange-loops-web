---
title: "The Mathematical Magic Behind Planimeters"
kind: personal
where: personal
sort_date: "2026-08-01"
when: August 2026
summary: A planimeter I designed in Onshape and 3D printed, plus a video and simulation that prove why tracing an edge measures area.
image: planimeter-built.webp
alt: A 3D-printed black planimeter lying on a sketchbook. Two arms meet at a pivot, with a weighted block at one end, a tracing point at the other and a square tracking marker on the shorter arm. A small closed shape is drawn on the page next to it.
caption: "My 3D-printed planimeter designed in Onshape. Before this, I had tried to use the optical flow sensor on a mouse as a digital planimeter and attach two chopsticks to the mouse, but this didn’t work, so I went with the 3D printing way."
tools: Onshape, 3D printing, JavaScript
links:
- name: Video
  url: https://www.youtube.com/watch?v=TKLWQGGbFVg
- name: Simulation
  url: https://aloha-churchill.github.io/planimeter-demo/planimeter.html
---

About a year and a half ago, my dad mentioned that he saw a planimeter at a flea market. He told me that a planimeter is a mechanical device that historically was used to calculate areas. I looked it up briefly, but wasn’t able to get a grasp of how it worked and the mystery sort of lurked about somewhere far in the back of my brain, nestled right up around the neck perhaps. In any case, the device came up again around Christmas time, and my Grandpa said he had actually used one back in the day. Both times, all I understood was that *somehow* by simply tracing the planimeter around the perimeter of any closed curve, it mechanically could calculate the enclosed area. This time, I thought I would turn to Gemini and ask for an “explain like I’m 5” summary of how a planimeter worked. Still there was a disconnect, and either it was too hand-wavy or showed Green’s theorem and started talking about flux. This time, the mystery never made it back to brain-hibernation and this YouTube video and simulation originated from the quest to finally try to understand this amazing device from the proof Jakob Amsler, inventor of the polar planimeter, used to prove to the engineering community that his planimeter accurately could calculate areas.

[YouTube video](https://www.youtube.com/watch?v=TKLWQGGbFVg)

[Simulation](https://aloha-churchill.github.io/planimeter-demo/planimeter.html). The simulation was built with the help of Claude Code.

After making the video, which as you can imagine became a HUGE hit on the YouTube algorithm, because up there with celebrity interviews, cute animal videos, and memes, is of course long explanations of deprecated mechanical calculation tools (nope ;)), I still wanted to see a real planimeter. After a bit of research, it turned out that archives at ETH through the ETHeritage [[1]](#ref-1) had some original Amsler planimeters manufactured in Switzerland! The ETHeritage staff was kind enough to let me and a couple of classmates test out these planimeters.

<figure>
  <img src="{{ '/assets/img/portfolio/planimeter-eth.webp' | relative_url }}" alt="A brass polar planimeter on a city map of Zurich, with its tracing point near the lake shore. One arm is engraved ETH Geogr. Inst." loading="lazy" decoding="async">
  <figcaption>A planimeter from ETH’s collection, engraved “ETH Geogr. Inst.”, tracing a map of Zurich.</figcaption>
</figure>

References:

1. {:#ref-1} [ETHeritage](https://etheritage.ethz.ch/)
2. {:#ref-2} [How Planimeters Work (PDF)](https://dornsife.usc.edu/sergey-lototsky/wp-content/uploads/sites/211/2024/04/HowPlanimetersWork-WabashCollege.pdf)

Special thank you to Dorothea Zimmermann.
