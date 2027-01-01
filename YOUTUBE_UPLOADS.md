# YouTube Uploads

Checklist for moving the site's self-hosted videos to YouTube. Not published (listed in `exclude:` in `_config.yml`).

For each video: upload the file, paste the video ID (the part after `watch?v=`) below, then add `youtube: <ID>` to the page's front matter. `youtube:` takes precedence over `video:`, and the existing `poster:` and `video_caption:` keep working. Keep the mp4 files until every ID is in; delete them afterwards in one pass.

Set each upload to Public or Unlisted (Private videos do not play in embeds), and leave "Allow embedding" on.

## 1. Pip's Shocking Adventure

- Page: `_portfolio/pip-shocking-adventure.md`
- File: `assets/img/portfolio/pip-shocking-adventure.mp4` (the only copy with the music; the render `pip-hardware-journey/renders/final_720p/pip_journey_720p.mp4` has no audio). For a higher-bitrate upload with the music, remux the render's video with the site file's audio:
  `/usr/bin/ffmpeg -i ~/STRANGE_LOOPS/pip-hardware-journey/renders/final_720p/pip_journey_720p.mp4 -i assets/img/portfolio/pip-shocking-adventure.mp4 -map 0:v -map 1:a -c copy pip-upload.mp4`
- Title: Pip's Shocking Adventure
- Description: A one-minute animated film made in Blender. Pip the snail travels through a battery circuit and learns about voltage, current and resistance. Music: "Under the Garden Canopy", generated with Lyria.
- Video ID: `__________`

## 2. Way of Water

- Page: `_portfolio/way-of-water.md`
- File: `~/Documents/eth_documents/semester_project_way_of_water/wow_presentation_video_demo.mp4` (1920x1080 original of the site's 720p file, same length)
- Title: Way of Water: Choreography Editor Demo
- Description: A demo of the Spettacolo choreography editor for boat light shows, built as an ETH semester project (Autumn 2026).
- Video ID: `__________`

## 3. Underwater Simulation

- Page: `_portfolio/underwater-simulation.md`
- File: `assets/img/portfolio/underwater-fish.mp4` (no higher-quality source found)
- Title: Underwater Fish Simulation
- Description: The final render: a fish swims through a canyon and the kelp moves in the water it pushes.
- Video ID: `__________`

## 4. Mixed Reality Room Scan

- Page: `_portfolio/mixed-reality-room-scan.md`
- File: `assets/img/portfolio/mixed-reality-demo.mp4` (no higher-quality source found)
- Title: Mixed Reality Room Scan Demo
- Description: A demo in the headset. The room is scanned, a pillow is segmented, then picked up with the controller and thrown across the room.
- Video ID: `__________`

## 5. Ethereal Boat

- Page: `_portfolio/ethereal-boat.md`
- File: `assets/img/portfolio/ethereal-boat.mp4` (the backup in `img_originals_backup/etheral_boat/` is the same file)
- Title: Ethereal Boat
- Description: A folded paper boat scene in the browser, with ripples under the boat and small lights drifting around it.
- Video ID: `__________`

## Already on YouTube (no upload)

These pages link to videos already on YouTube. Adding the `youtube:` key shows them as a picture on the page.

- Planimeter, `_portfolio/planimeter.md`: `TKLWQGGbFVg` (done on this branch)
- Orbit.js, `_portfolio/orbit-simulator.md`: `gxfUVuAI0CQ`
- Marangoni Bursting, `_portfolio/marangoni-bursting.md`: `V2KKNRyZGsA`
- Circuit City, `_portfolio/rendering-competition.md`: `t-LSzPpZh8o` is the course's competition stream, not your upload. Keep it as a link.

## Not Uploaded

- `assets/img/portfolio/way-of-water-sim.mp4`: no page uses it. Delete it with the others later.
