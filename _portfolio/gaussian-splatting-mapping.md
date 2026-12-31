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
- name: Code
  url: https://github.com/3DVisionFS26/odin_gaussian_lic
---

Our team of four ran Gaussian-LIC [[1]](#ref-1) in the wild on the Odin1 sensor for the 3D Vision course at ETH. Gaussian-LIC is a real-time SLAM system that builds a photorealistic 3D Gaussian splatting map from LiDAR, IMU and camera data. We replaced its odometry backend (COCO-LIC) with the Odin1’s own pose estimate and moved it to ROS 2. We also packaged it in Docker and added a live web visualizer. It runs live on a DIY handheld scanner [[2]](#ref-2) too. The small computer on the scanner can only afford about two optimization loops per keyframe instead of ten.

The ablation studies change one setting at a time on the Downtown1 sequence. Going from 30 to 100 optimization loops per keyframe only raised PSNR from 21.05 to 21.40 dB, but the cost rose from 694 ms to 1656 ms per keyframe. So the quality holds up well at the small budgets that real time needs. The per-keyframe optimization takes about 82% of the compute. Static, well-textured surfaces close to the LiDAR came out almost perfectly. Moving pedestrians, thin poles, glass and the far background turned into blur or floating smears. The CARLA simulator [[3]](#ref-3) gives a synthetic baseline with exact ground-truth poses and no SLAM drift, which separates reconstruction error from pose error.

Something interesting was the sky. The LiDAR gets no returns from it, so there is no depth to place Gaussians there. Removing the dedicated sky Gaussians was the most damaging change in the whole study, with LPIPS going from 0.305 to 0.398. Raising their budget from 20k to 100k points made almost no difference.

References:

1. {:#ref-1} [Lang et al., Gaussian-LIC: Real-Time Photo-Realistic SLAM with Gaussian Splatting and LiDAR-Inertial-Camera Fusion (ICRA 2025)](https://doi.org/10.1109/ICRA55743.2025.11128712)
2. {:#ref-2} [Handheld scanner build](https://github.com/Willyzw/odin_handhold)
3. {:#ref-3} [CARLA simulator](https://carla.org/)
4. {:#ref-4} [Code on GitHub](https://github.com/3DVisionFS26/odin_gaussian_lic)
