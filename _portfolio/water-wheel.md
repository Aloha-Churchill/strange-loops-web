---
title: "Water Wheel Deep Dive (or Shallow Flow?)"
kind: personal
where: personal
sort_date: "2025-08-01"
when: August 2025
summary: A water wheel modeled in Onshape with paddles that can be set at different angles, to test which gives the most torque.
image: waterwheel-iso.webp
alt: The water wheel in Onshape from an angle. Paddles sit between two side plates, on spokes and a hub, with the axle held by two A-frame stands.
caption: The water wheel in Onshape.
tools: Onshape
---

My sister and I recently visited the Nikola Tesla Technical Museum in Zagreb. Expecting a long history of Mr. Tesla, we were confused to start in a room dedicated to old firefighting techniques, and wondered for a moment whether Tesla was in the firefighting business before his electricity stint. After 20 or so minutes of wandering around with no mention of Tesla, we finally figured out that it was a general engineering museum (with a nice exhibit on Tesla at the end). One section of the museum was dedicated to water wheels.

The basic principle of a water wheel is simple: use the energy of water to turn something. I like this line from a paper on water wheels: “It is hard to overstate the historical importance of waterwheels.”

A water wheel mainly harnesses two forms of energy: the gravitational potential energy of falling water and the kinetic energy of flowing water. In an undershot wheel, the water flows under the wheel and pushes the bottom paddles. In an overshot wheel, it pours in over the top and the weight of the water turns the wheel. In a middleshot wheel, it comes in at about the height of the axle. It turns out that the most efficient type of wheel is the overshot wheel, and by a huge amount! An overshot wheel turns about 85% of the water’s energy into work, against about 20% for a traditional undershot wheel with flat paddles [[1]](#ref-1). (A well-designed modern undershot wheel closes most of that gap, at about 75%.)

In addition to the way which water flows through the wheel, the paddle shape and angle also turns out to make a big difference in efficiency.

The Poncelet wheel [[2]](#ref-2)[[3]](#ref-3)[[4]](#ref-4) doubled the efficiency of the undershot wheel because it captured more of the water’s kinetic energy with the curved paddles. Instead of water slamming into the paddle and splashing, the water slides onto it and is able to transfer its speed to the paddle.

<figure>
  <img src="{{ '/assets/img/portfolio/poncelet-wheel.webp' | relative_url }}" alt="An old engraving of a Poncelet undershot water wheel with curved vanes, with water flowing in under it along a sloped channel." loading="lazy" decoding="async">
  <figcaption>Poncelet’s undershot water wheel. Image: <a href="https://www.lookandlearn.com/">Look and Learn</a>.</figcaption>
</figure>

In water turbines, where the water is shot out at a high pressure instead of in a river setting, the Pelton wheel [[5]](#ref-5) is used. This design is clever in multiple ways. First, it uses cup-shaped buckets with a ridge down the middle, called a splitter, which divides the jet in two and turns each half almost all the way back around. Reversing the water like this takes away nearly all of its speed. And second, the two halves of the jet leave on opposite sides of the bucket, so their sideways pushes cancel out and they do not rebound back on the back of the next paddle, which would cancel out the forward push. Modern Pelton turbines reach efficiencies of up to about 95% [[6]](#ref-6)!

To try this myself, I modeled a wheel in Onshape whose paddles can be put in at several different angles, to see how the paddle angle changes the torque.

<figure>
  <img src="{{ '/assets/img/portfolio/waterwheel-top.webp' | relative_url }}" alt="Top view of the water wheel in Onshape. The paddle ring sits between two side plates, on an axle held by two stands." loading="lazy" decoding="async">
  <figcaption>Top view. The paddles sit between the two side plates, so they can be put in at different angles.</figcaption>
</figure>

References:

1. {:#ref-1} [Water wheel efficiencies (Wikipedia)](https://en.wikipedia.org/wiki/Water_wheel)
2. {:#ref-2} [Poncelet wheel (Wikipedia)](https://en.wikipedia.org/wiki/Poncelet_wheel)
3. {:#ref-3} [Poncelet wheel (Waterwheel Factory)](https://waterwheelfactory.com/poncelet.html)
4. {:#ref-4} [Poncelet water wheel (YouTube)](https://www.youtube.com/watch?v=OPfjoAQxvcQ)
5. {:#ref-5} [Pelton wheel (Wikipedia)](https://en.wikipedia.org/wiki/Pelton_wheel)
6. {:#ref-6} [Pelton turbine efficiency (Energies, MDPI, 2023)](https://mdpi-res.com/d_attachment/energies/energies-16-07591/article_deploy/energies-16-07591.pdf?version=1700044139)
7. {:#ref-7} [Müller & Kauppert, Performance characteristics of water wheels (2004)](https://doi.org/10.1080/00221686.2004.9641215)
8. {:#ref-8} [The turbines in the Kölnbrein Dam (YouTube)](https://www.youtube.com/watch?v=DbvgK3PrSWw)
