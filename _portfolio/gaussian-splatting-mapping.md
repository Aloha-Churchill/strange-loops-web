---
title: "Real-Time 3D Mapping with Gaussian Splatting"
kind: school
where: eth
sort_date: "2026-02-01"
when: 3D Vision, Spring 2026
summary: Photorealistic 3D maps from a laser scanner, a camera and a motion sensor.
image: gaussian-splatting-poster.webp
card_image: gaussian-splatting-card.webp
alt: "Our project poster: Evaluation and Integration of Real-Time Photo-Realistic SLAM with Gaussian Splatting and LiDAR-Inertial-Camera Fusion."
caption: Our project poster, with the architecture, implementation, evaluation and a comparison of ground truth and rendered frames.
with: Darius Lehmann, Christian Thiago Peterhans and Nicolas Steck
tools: C++, CUDA, ROS 2, TensorRT
links:
- name: Report (PDF)
  file: /assets/docs/real-time-gaussian-splatting-slam-lidar-fusion.pdf
---

We chose to do the Gaussian-LIC [[1]](#ref-1) project for 3D Vision this semester. Gaussian-LIC is a real-time SLAM system that builds a photorealistic 3D Gaussian splatting map from LiDAR, IMU and camera data. The main reason behind doing this is that, in theory, it should help map outdoor scenes more accurately. Camera based Gaussian splat reconstructions have trouble in contrasting lighting situations, outdoor scenarios, and especially capturing skys.  

## Process
We used an existing LIC Gaussian repository, but wanted to test with a device that was provided by our supervisor. Therefore we replaced the odometry backend (COCO-LIC) with the Odin1’s own pose estimate and moved it to ROS 2. We also packaged it in Docker and added a live web visualizer. It runs live on a DIY handheld scanner [[2]](#ref-2). The small computer on the scanner can only afford about two optimization loops per keyframe instead of ten.

The ablation studies change one setting at a time on the Downtown1 sequence (provided in a dataset). Going from 30 to 100 optimization loops per keyframe only raised PSNR from 21.05 to 21.40 dB, but the cost rose from 694 ms to 1656 ms per keyframe. Additionally, the per-keyframe optimization took about 82% of the compute. Static, well-textured surfaces close to the LiDAR came out almost perfectly. Moving pedestrians, thin poles, glass and the far background turned into blur or floating smears. We also used the CARLA simulator [[3]](#ref-3) to get a synthetic baseline with exact ground-truth poses and no SLAM drift, which we were then able to separate reconstruction error from pose error in our analysis.

Something interesting was the "initial sky gaussinans". Removing the dedicated sky Gaussians was the most damaging change in the whole study, with LPIPS going from 0.305 to 0.398. 

References:

1. {:#ref-1} [Lang et al., Gaussian-LIC: Real-Time Photo-Realistic SLAM with Gaussian Splatting and LiDAR-Inertial-Camera Fusion (ICRA 2025)](https://doi.org/10.1109/ICRA55743.2025.11128712)
2. {:#ref-2} [Handheld scanner build](https://github.com/Willyzw/odin_handhold)
3. {:#ref-3} [CARLA simulator](https://carla.org/)
