---
title: "Real-Time 3D Reconstruction and Interactive Segmentation in Virtual Reality"
kind: school
where: eth
sort_date: "2025-09-02"
when: Mixed Reality, Autumn 2025
summary: Scan a room with a headset, then point at an object to cut it out and move it by hand.
image: mixed-reality-scan.webp
alt: A 3D point-cloud scan of an apartment seen from above, with several rooms and their furniture, on a black background.
caption: A scan of an apartment built by our SLAM pipeline, from the midterm presentation.
with: Darius Lehmann, Trygve Eriksen and Johan Allberg
tools: Unity, Meta Quest 3, ROS 2, MASt3R-SLAM, SAM 2
---

Our team of four built a Meta Quest 3 app for the Mixed Reality course at ETH. It scans a room in real time and lets you pick up the objects in it. The headset streams its camera [[1]](#ref-1) to a server running MASt3R-SLAM [[2]](#ref-2), which builds a dense 3D point cloud without any camera calibration. The points are sent back over ROS 2 [[3]](#ref-3)[[4]](#ref-4) and drawn on top of the passthrough view. Only points above a confidence threshold are shown, so gaps show where the scan is weak.

You segment an object by pointing the controller at it and pressing A. The server finds where the controller ray hits the point cloud and looks up that point in the 2D keyframes. It prompts SAM 2 [[5]](#ref-5) with those pixels and projects the mask back onto the 3D points. One click was usually enough. We first tried segmenting the point cloud directly with classical methods from the Point Cloud Library and with learned ones. Those masks picked up many points that weren’t part of the object, so segmenting in 2D and reprojecting worked much better. Each object then gets its own point cloud and collider, so you can grab it and move it around. We ran a user study with five people. Everyone found it immersive, but most found the button mapping unintuitive and wanted to see where the ray hit the point cloud.

Something we never fully solved was a rotation offset. Unity, ROS and the SLAM system each use their own coordinate system. The points were still slightly rotated relative to the real room after we lined them up. We corrected it with a fixed rotation, but we still don’t know the cause. It might be that the camera sits off the center of the head.

References:

1. {:#ref-1} [Legged Robotics quest-streaming](https://github.com/leggedrobotics/quest-streaming)
2. {:#ref-2} [MASt3R-SLAM paper](https://arxiv.org/abs/2412.12392)
3. {:#ref-3} [Legged Robotics unity_ros_teleoperation](https://github.com/leggedrobotics/unity_ros_teleoperation)
4. {:#ref-4} [Legged Robotics ROS-TCP-Endpoint](https://github.com/leggedrobotics/ROS-TCP-Endpoint)
5. {:#ref-5} [SAM 2 paper](https://arxiv.org/abs/2408.00714)
6. {:#ref-6} [scrcpy](https://github.com/Genymobile/scrcpy)
