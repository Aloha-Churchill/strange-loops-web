---
title: "Pip's Shocking Adventure"
kind: personal
where: personal
sort_date: "2026-12-29"
when: December 2026
summary: A short animated film in Blender about a snail named Pip who travels through a battery circuit to learn about voltage, current and resistance.
image: pip-shocking-adventure.webp
alt: Pip, a cartoon snail with a yellow shell and big eyes, smiles on top of a giant battery against a sunset sky over a meadow.
caption: Pip on top of the battery.
youtube: ZrrWZvyk83U
poster: pip-shocking-adventure.webp
video_caption: The finished film.
tools: Blender, Python, EEVEE
---

I've been curious about the animation process for a while, and have been learning more about Blender over the past year. About a year ago, I thought it would be fun to have a "Strange Loops" mascot, just like 3Blue1Brown has the cute little Pi animation figures. In my original thought of what I wanted this character to be, it should be easy to animate, and have some sort of beautiful mathematical phenomena incorporated into it. I thought a snail with the fibonacci spiral on its shell might be a good idea.

<figure class="pf-narrow">
  <img src="{{ '/assets/img/portfolio/img-2550.webp' | relative_url }}" alt="A red line drawing of a smiling snail with eyes on stalks and rosy cheeks, its shell drawn as a Fibonacci spiral of nested squares and arcs." loading="lazy" decoding="async">
  <figcaption>Pip v1.0</figcaption>
</figure>

Finally, a few months ago, I actually got set to try to animate something with this snail character. Because I am a complete amateur in animation, I was lucky to find this Blender pre-rigged snail character.

<figure class="pf-narrow">
  <img src="{{ '/assets/img/portfolio/photo-2026-08-30-14-13-29.webp' | relative_url }}" alt="A photo of a laptop screen showing the Blender Studio snail rig in Blender's pose mode, with a yellow shell, big eyes on stalks and control handles around the face." loading="lazy" decoding="async">
  <figcaption>Pip (Blender Studio)</figcaption>
</figure>

After stealing Pip from [Blender Studio](https://studio.blender.org/characters/) mwahahah (no worries, it is available for open use under CC BY 4.0), I thought making a little animation sequence about Pip exploring a circuit could be fun, because at the time for some reason I think I got really confused about what voltage was, and also wanted Pip to be a mascot for educational videos.

I then started to model an initial scene in Blender. I did this using a bezier spline as the copper pipe, a battery from Sketchfab, and used geometry nodes for the first time to create the grass.

<figure>
  <img src="{{ '/assets/img/portfolio/photo-2026-09-01-12-05-33.webp' | relative_url }}" alt="A Blender window with the first version of the scene: a car battery in thick green grass with an orange copper wire, and the grass material node graph below." loading="lazy" decoding="async">
  <figcaption>First version of Pip's world</figcaption>
</figure>

I got stuck trying to hand animate this a couple of times and the project went to the back of the to-do list for a little bit. But I came back recently because I was curious if the Blender MCP from Claude could help me with the animation process.

I created a storyboard with the different scenes that I wanted and then gave it to Claude to work with. After a few iterations, I was happy with the basic stills that it created from pictures from blender and then described which motion it should be adding for each scene. A couple more iterations later, and a pretty solid animation sequence emerged. I then used Lyria 3.5 to generate music after giving it some parameters that I wanted (like the click sound when the switch went down) and song idea suggestions. Finally, I wrote the captions and had Claude place these in the correct frames.

The final scenes were rendered at 720p with EEVEE.
