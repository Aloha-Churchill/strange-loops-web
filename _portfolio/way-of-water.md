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

For my semester project, I was lucky enough to be able to work with the D-MATV department on a water craft choreography project called the Way of Water,

The Way of Water is an ETH research project that puts on shows with a fleet of small robotic boats. Each boat has its own strips of LED lights and a laminar nozzle that can shoot up a jet of water up to 6 m high. 

The project had two goals. The first was to build out a choreography tool that feels familiar to artists to allow them to choreograph a show. The second was to tie that tool to the real boats through export, simulation and replay, so a show behaves on the water the way it was designed.

Before building anything, I looked at open source options for aerial drone choreography. The most popular tool was called Skybrush Studio, which is a plug-in for Blender. A show is a storyboard of formations on a timeline, and Studio computes the transitions between them. While you work it reports the minimum distance between drones and the maximum speed and acceleration, and it flags any limit that is broken. It has no music analysis though, and its simulation is proprietary.

<figure>
  <img src="{{ '/assets/img/portfolio/way-of-water-skybrush.webp' | relative_url }}" alt="Skybrush Studio in Blender. A grid of drones moves to a formation, with the storyboard panel on the right and a timeline of markers below." loading="lazy" decoding="async">
  <figcaption>Skybrush Studio in Blender.</figcaption>
</figure>

Our tool borrows a lot of elements from traditional animation and media tools. The idea is that the show is driven by the music. Then, motion, light and jet blocks sit on their own tracks under the waveform. I wanted there to be both manual and AI driven control, so each block can also driven by a short Python script, and an optional AI mode drafts a show from a prompt and the analysed music. The basic user workflow is displayed below.

<figure>
  <img src="{{ '/assets/img/portfolio/way-of-water-workflow.webp' | relative_url }}" alt="A flow chart of the editor: upload music, choose the fleet, draft the timeline, author motion, light and jet blocks, then plan paths, safety check, preview, export, simulate and replay." loading="lazy" decoding="async">
  <figcaption>The workflow for one show.</figcaption>
</figure>

In the backend, transitions between formations come from a path planner inspired by the CAPT paper [[1]](#ref-1). It first solves a linear assignment problem to decide which boat goes to which spot. Then it routes boats around keep-off zones and staggers their departures where paths still conflict.

The AI mode combines language models with templates instead of having the model directly write the raw coordinates of each boat. I found that in the AI integrating, having the AI fully write choreography directly resulted in many collisions and sloppy looking design. So the models only make the creative decisions. A planner model reads the prompt and the music analysis (sections, beats, drums, chords and energy) and writes a plan for the whole song. From that plan, one model per light track writes the light parameters, and a motion choreographer writes a motion plan, which is comprised of a sequence of formations and moves taken from the Choreo template library, such as circles and rotations, timed to the music. Ordinary code then compiles the motion plan into Choreo scripts, and the transitions between formations go through the same path planner as a hand-made show. A critique model gets one chance to revise the motion, and a final check clamps any boat that would move too fast. If a model call fails, a fallback writes that part of the show without AI.

<figure>
  <img src="{{ '/assets/img/portfolio/way-of-water-ai-pipeline.webp' | relative_url }}" alt="A flow chart of AI show generation. The prompt and the audio analysis go to a planner model, which feeds light writers and a motion choreographer. Code compiles the motion, a critique model revises it, and code validates and clamps speeds before the blocks land on the timeline. A code refinement loop rewrites one block at a time from the user&#39;s edit." loading="lazy" decoding="async">
  <figcaption>The AI generation pipeline.</figcaption>
</figure>

Because every AI block ends up as an ordinary Choreo script, the user can open and edit it like their own. They can also select a block and describe a change in words: the model rewrites just that block, the planner and renderer run it, and if it fails the model tries again with the error messages.

Once the user is happy with the show, they can export it to the .h5 file that the boats run. The show is sampled at 50 rows per second, and the file is not written if two boats come closer than 1 m or a boat would move faster than its speed limit as a final safety check.

After the user exports the code, they can run a simulation, which uses the boats’ own ROS 2 code on a laptop, so the controller and state estimator are the same as on the lake. A simulator node stands in for the hull and the sensors. It can add current, waves and GPS noise. Finallly, the replay function brings back a recording of a run from the simulation or the lake (as I wanted this to be sort of a black box to where the source was coming from), and plays it in the editor against the music.

<figure>
  <img src="{{ '/assets/img/portfolio/way-of-water-sitl.webp' | relative_url }}" alt="A block diagram of the onboard software. The show player, controller, safety gate and state estimator are shared between the real boat and the simulation. A simulated hull replaces the real hull, thrusters and sensors." loading="lazy" decoding="async">
  <figcaption>The software in the loop. The same onboard code runs on the boat and in the simulation.</figcaption>
</figure>

Inside the simulation, the hull follows a Fossen 3-DOF model where the boat is modeled as a rigid body on the water surface, with added mass and linear drag standing in for the water, integrated with RK4 at 100 Hz. Before a run, the user can switch on three effects. A current is a steady push that makes the boat drift with the water. Waves are a random force with memory, and GPS noise adds a Gaussian error to the true position at every sample. The whole simulation runs in a Docker container on a laptop. The backend writes the show and an environment file, launches the ROS 2 stack, records the run and sends it back to the editor as a replay.

<figure class="pf-small">
  <img src="{{ '/assets/img/portfolio/way-of-water-environment.webp' | relative_url }}" alt="Three panels. Current: a boat drifting along with arrows of flowing water. Waves: a wavy line around a dashed mean. Noise: scattered GPS readings around a true position." loading="lazy" decoding="async">
  <figcaption>The three environment effects in the simulation with current, waves and GPS noise.<br><b>Current:</b> <i>τ</i><sub>c</sub> is the push from the current, <i>v</i><sub>c</sub> the water velocity, <i>R</i>(<i>ψ</i>) turns it into the boat frame using the heading <i>ψ</i>, and <i>D</i> is the linear drag.<br><b>Waves:</b> <i>F</i><sub>k</sub> is the wave force at step <i>k</i>, <i>ξ</i><sub>k</sub> a fresh standard normal random number and <i>σ</i> the wave strength. <i>a</i> is how much of the last force carries over, set by the step length Δ<i>t</i> and the time scale <i>T</i> (2 s for pushes, 5 s for turning).<br><b>Noise:</b> <i>y</i> is the measured position, <i>y</i><sub>true</sub> the true position and <i>n</i> a Gaussian error with standard deviation <i>σ</i>.</figcaption>
</figure>

A second tool joins several shows into one program. The user can pick the venue on a map and draw the boundary and the keep-off zones. These changes can then be viewed in the original application with a MapBox tile. 

<figure class="pf-medium">
  <img src="{{ '/assets/img/portfolio/way-of-water-venue.webp' | relative_url }}" alt="The program editor with a satellite map of Lake Zurich near Horgen. An orange boundary encloses two red keep-off zones on the water." loading="lazy" decoding="async">
  <figcaption>Setting up a venue on Lake Zurich. Map imagery © Mapbox, © OpenStreetMap.</figcaption>
</figure>

I also added the capability for lights and jets to react to live telemetry data from the boats. This means that when the boat reaches a certain location, the lights could turn a specific color based on that location and adds in live dynamism into the composition. This works in simulation, but has not yet been tested on the boats.

Another feature in testing currently is the "live music input" feature where a MIDI device or just a microphone can be attached and different tones can be mapped to different colors. Then playing a song can change the colors of the drone directly.

References:

1. {:#ref-1} [Turpin, Michael & Kumar, CAPT: Concurrent assignment and planning of trajectories for multiple robots (IJRR 2014)](https://doi.org/10.1177/0278364913515307)
2. {:#ref-2} [Ramachandran et al., Choreographing the Way of Water: A Computational Framework for Aquatic Robotic Art (NIME 2026)](https://arxiv.org/abs/2607.02174)
3. {:#ref-3} Claude Code

The video below is a mini demonstration of the basic features of the choreography application.
