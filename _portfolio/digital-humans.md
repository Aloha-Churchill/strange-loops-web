---
title: "Global 3D Human Reconstruction with Ego-Centric Guidance"
kind: school
where: eth
sort_date: "2026-02-02"
when: Digital Humans, Spring 2026
summary: Putting 3D people in the right spot in the room using smart glasses and several cameras.
image: human-reconstruction.webp
alt: Three groups of overlapping 3D body models in white, blue and green.
caption: 'White: the true pose. Blue: the starting estimate. Green: our result.'
with: Konstantin Lucny and Simon Wadsack, supervised by Zinuo You
tools: Python, PyTorch
links:
- name: Code
  url: https://github.com/Aloha-Churchill/digital-humans-final-project
---

Our team of three worked on putting 3D human meshes in the right place in the world for the Digital Humans course at ETH. Methods like TokenHMR estimate a person’s pose and shape well from a single camera image. But one view can’t tell how far away someone is, so the mesh often ends up in the wrong spot. The EgoHumans dataset films several people with outside cameras while they wear Meta Aria glasses. The glasses record each wearer’s head position very accurately.

Our pipeline runs TokenHMR on video from one fixed camera and tracks each person through the video. Each track is matched to a pair of glasses once by comparing trajectories. Each mesh is then snapped into place by moving its head joint to where the glasses are. L-BFGS then refines the pose and body shape so the joints line up with 2D keypoints seen from the other people’s glasses. Snapping greatly reduced the position error (MVE and MPJPE) and made it much more consistent across frames. The pose improved less because the glasses often cut off or hide parts of the body. We built a web visualization with Viser that shows the ground truth and reconstructed meshes next to the camera feeds. It was also how we debugged the coordinate frames.

Resources:

- [Code on GitHub](https://github.com/Aloha-Churchill/digital-humans-final-project)
- [EgoHumans dataset](https://github.com/rawalkhirodkar/egohumans)
- [TokenHMR](https://tokenhmr.is.tue.mpg.de/)
- [Viser](https://viser.studio/)
