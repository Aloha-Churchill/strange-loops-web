---
title: "Way of Water: Unified Framework for Choreographing Robotic Water Shows"
kind: school
where: eth
sort_date: "2026-08-01"
when: Semester Project, Autumn 2026
summary: A browser tool for choreographing shows for a fleet of robotic boats, with lights and water jets.
image: way-of-water.webp
alt: The Spettacolo editor. Red and white boats form a Swiss flag on a lake above a music timeline with motion and
  light tracks.
caption: The editor, with a fleet of boats in formation above the music timeline.
video: way-of-water-demo.mp4
poster: way-of-water-demo-poster.webp
video_caption: A demo of the editor.
supervisors: Dr. Aswin Ramachandran Venkatapathy, Prof. Raffaello D'Andrea and Dr. Barbara Solenthaler
tools: React, Three.js, Python, FastAPI, ROS 2
links:
  - name: Way of Water at ETH Zurich
    url: https://wayofwater.ethz.ch/
---

Way of Water is an ETH research project that puts on shows with a fleet of small robotic boats. Each boat has its own lights and a jet of water. Artists build the shows in Spettacolo, a browser tool for setting a show to music, a bit like editing a video. This project added collision-free paths, safety checks and export to the boats. It also added a simulation that runs the boats’ own control software, so a show can be tested on land first. A prototype of lights that react to live data from the boats works in simulation.

Each boat is a round hull with thrusters set up so it is holonomic. It can move in any direction and turn on the spot. It also carries RGB LEDs and a laminar nozzle that shoots a smooth lit column of water up to 6 m high. On board, a Raspberry Pi and a microcontroller run the boat’s software. A state estimator fuses GPS and IMU data, the boat reads its next position from the show file, and a model predictive controller drives the thrusters.

The project had two goals. The first was a choreography tool that feels familiar to artists. The second was to tie that tool to the real boats through export, simulation and replay, so a show behaves on the water the way it was designed.

Before building anything, we tried Skybrush Studio, the most complete open-source tool for designing drone light shows. It is a plug-in for Blender. A show is a storyboard of formations on a timeline, and Studio computes the transitions between them. While you work it reports the minimum distance between drones and the maximum speed and acceleration, and it flags any limit that is broken. It has no music analysis, though, and its simulation is proprietary.

<figure>
  <img src="{{ '/assets/img/portfolio/way-of-water-skybrush.webp' | relative_url }}" alt="Skybrush Studio in Blender. A grid of drones moves to a formation, with the storyboard panel on the right and a timeline of markers below." loading="lazy" decoding="async">
  <figcaption>Skybrush Studio in Blender.</figcaption>
</figure>

The editor borrows from music and video editing software rather than from robotics tools. Music is the time base. Motion, light and jet blocks sit on their own tracks under the waveform and line up with the beats. The hard parts (path planning, collision checks, speed limits and the boats’ controller) stay behind that surface. Each block can also be driven by a short Python script, and an optional AI mode drafts a show from a prompt and the analysed music.

<figure>
  <img src="{{ '/assets/img/portfolio/way-of-water-workflow.webp' | relative_url }}" alt="A flow chart of the editor: upload music, choose the fleet, draft the timeline, author motion, light and jet blocks, then plan paths, safety check, preview, export, simulate and replay." loading="lazy" decoding="async">
  <figcaption>The workflow for one show.</figcaption>
</figure>

Transitions between formations come from a path planner inspired by the CAPT paper [[1]](#ref-1). It first solves a linear assignment problem to decide which boat goes to which spot. Then it routes boats around keep-off zones and staggers their departures where paths still conflict. Across random formation changes with 60 boats, no pair came closer than 1 m. A naive assignment had 93% of boats below 1 m.

<figure>
  <img src="{{ '/assets/img/portfolio/way-of-water-planner.webp' | relative_url }}" alt="A scatter plot of the closest approach during transitions for 60 boats. The naive assignment has most points far below the 1 m line. The planner keeps all points just above it." loading="lazy" decoding="async">
  <figcaption>Closest approach between boats during formation changes.</figcaption>
</figure>

Export writes the .h5 file that the boats run. The show is sampled at 50 rows per second, and the file is not written if two boats come closer than 1 m or a boat would move faster than its speed limit.

The simulation runs the boats’ own ROS 2 code on a laptop, so the controller and state estimator are the same as on the lake. A simulator node stands in for the hull and the sensors. It can add current, waves and GPS noise. Replay brings back a recording of a run, from the simulation or the lake, and plays it in the editor against the music.

<figure>
  <img src="{{ '/assets/img/portfolio/way-of-water-sitl.webp' | relative_url }}" alt="A block diagram of the onboard software. The show player, controller, safety gate and state estimator are shared between the real boat and the simulation. A simulated hull replaces the real hull, thrusters and sensors." loading="lazy" decoding="async">
  <figcaption>The software in the loop. The same onboard code runs on the boat and in the simulation.</figcaption>
</figure>

A second tool, Compositore, joins several shows into one program. The user picks the venue on a map and draws the boundary and the keep-off zones.

<figure>
  <img src="{{ '/assets/img/portfolio/way-of-water-venue.webp' | relative_url }}" alt="The program editor with a satellite map of Lake Zurich near Horgen. An orange boundary encloses two red keep-off zones on the water." loading="lazy" decoding="async">
  <figcaption>Setting up a venue on Lake Zurich. Map imagery © Mapbox, © OpenStreetMap.</figcaption>
</figure>

Lights and jets that react to live data from the boats work in simulation but have not been tested on the boats. The whole system still needs testing on the lake. The boat model is planar, and both the simulation and the AI planning are slow.

References:

1. {:#ref-1} [Turpin, Michael & Kumar, CAPT: Concurrent assignment and planning of trajectories for multiple robots (IJRR 2014)](https://doi.org/10.1177/0278364913515307)
2. {:#ref-2} [Ramachandran et al., Choreographing the Way of Water: A Computational Framework for Aquatic Robotic Art (NIME 2026)](https://arxiv.org/abs/2607.02174)
