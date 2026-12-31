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
  - name: Report (PDF)
    file: /assets/docs/global-3d-human-reconstruction-ego-centric-guidance.pdf
---

The Digital Humans class at ETH revolves around the idea of representing humans in the virtual world. For our final project, my team chose a project that would accurately reconstruct human pose from a monocular camera combined with Aria glasses worn by people within the scene. The idea is that in highly dynamic scenes, combining first person POV data with a single outside camera can dramatically increase the accuracy of human poses, especially when certain subjects are occluded from the primary static camera. We combined the TokenHMR [[1]](#ref-1) technique to estimate pose from a single camera image with Aria glasses worn by each person. To test how effective this strategy was, we used the EgoHumans dataset [[2]](#ref-2), which films several people with outside cameras while they wear Meta Aria glasses. The glasses record each wearer’s head position very accurately.

## Pipeline

Our basic pipeline was first to run TokenHMR on video from one fixed camera and track each person through the video. Then, each track was matched to a pair of glasses once by comparing trajectories. Each mesh was then snapped into place by moving its head joint to where the glasses are.

We then used L-BFGS to refine the pose and body shape so the joints lined up with 2D keypoints seen from the other people’s glasses. This snapping greatly reduced the position error (MVE and MPJPE) and made it much more consistent across frames. Finally, in order to visualize the data, we built a web visualization tool with Viser [[3]](#ref-3) that shows the ground truth and reconstructed meshes next to the camera feeds. This helped us share the visuals with other teammates and really helped with coordinate frame debugging (since the EgoHumans and TokenHMR used different coordinate systems that could be confusing to reconcile).

References:

1. {:#ref-1} [TokenHMR](https://tokenhmr.is.tue.mpg.de/)
2. {:#ref-2} [EgoHumans dataset](https://github.com/rawalkhirodkar/egohumans)
3. {:#ref-3} [Viser](https://viser.studio/)
