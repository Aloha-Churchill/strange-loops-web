# YouTube Uploads

Checklist for moving the site's self-hosted videos to YouTube. Not published (listed in `exclude:` in `_config.yml`).

For each video: upload the file, paste the video ID (the part after `watch?v=`) below, then add `youtube: <ID>` to the page's front matter. `youtube:` takes precedence over `video:`, and the existing `poster:` and `video_caption:` keep working. All IDs are in and the site mp4s have been removed; `video:` still works for any future self-hosted video.

Set each upload to Public or Unlisted (Private videos do not play in embeds), and leave "Allow embedding" on.

## 1. Pip's Shocking Adventure

- Page: `_portfolio/pip-shocking-adventure.md`
- File: the finished 68.7s cut with music, moved out of the repo to `~/STRANGE_LOOPS/pip-hardware-journey/renders/final_720p/pip_shocking_adventure_final_with_music.mp4`. The older 57.7s renders there no longer match it.
- Visibility: Public
- Title: Pip's Shocking Adventure
- Description: A one-minute animated film made in Blender. Pip the snail travels through a battery circuit and learns about voltage, current and resistance. Music: "Under the Garden Canopy", generated with Lyria.
- Video ID: `ZrrWZvyk83U` (public)

## 2. Way of Water

- Page: `_portfolio/way-of-water.md`
- File: `~/Documents/eth_documents/semester_project_way_of_water/wow_presentation_video_demo.mp4` (1920x1080 original of the site's 720p file, same length)
- Title: Way of Water: Choreography Editor Demo
- Description: A demo of the Spettacolo choreography editor for boat light shows, built as an ETH semester project (Autumn 2026).
- Video ID: `JFO6Ctp54wQ` (uploaded from the 720p site file, unlisted)

## 3. Underwater Simulation

- Page: `_portfolio/underwater-simulation.md`
- File: `assets/img/portfolio/underwater-fish.mp4` (no higher-quality source found)
- Title: Underwater Fish Simulation
- Description: The final render: a fish swims through a canyon and the kelp moves in the water it pushes.
- Video ID: `6CYjUi2tR4w` (unlisted)

## 4. Mixed Reality Room Scan

- Page: `_portfolio/mixed-reality-room-scan.md`
- File: `assets/img/portfolio/mixed-reality-demo.mp4` (no higher-quality source found)
- Title: Mixed Reality Room Scan Demo
- Description: A demo in the headset. The room is scanned, a pillow is segmented, then picked up with the controller and thrown across the room.
- Video ID: `SrmHIk0eeLc` (unlisted)

## 5. Ethereal Boat

- Page: `_portfolio/ethereal-boat.md`
- File: `assets/img/portfolio/ethereal-boat.mp4` (the backup in `img_originals_backup/etheral_boat/` is the same file)
- Title: Ethereal Boat
- Description: A folded paper boat scene in the browser, with ripples under the boat and small lights drifting around it.
- Video ID: `JGSJtZmtFBQ` (unlisted)

## Already on YouTube (no upload)

These pages link to videos already on YouTube. Adding the `youtube:` key shows them as a picture on the page.

- Planimeter, `_portfolio/planimeter.md`: `TKLWQGGbFVg` (done on this branch)
- Orbit.js, `_portfolio/orbit-simulator.md`: `gxfUVuAI0CQ`
- Marangoni Bursting, `_portfolio/marangoni-bursting.md`: `V2KKNRyZGsA`
- Circuit City, `_portfolio/rendering-competition.md`: `t-LSzPpZh8o` is the course's competition stream, not your upload. Keep it as a link.

## Not Uploaded

- `assets/img/portfolio/way-of-water-sim.mp4`: no page used it. Removed with the others.
