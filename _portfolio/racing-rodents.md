---
title: "Racing Rodents: How Much Do Hamsters Actually Run in a Day?"
kind: personal
where: personal
sort_date: "2021-05-01"
when: "2021"
summary: A hamster wheel with a rotary encoder and WiFi that tracks how far your pet runs, shown live on a website.
image: smartwheel.webp
card_image: smartwheel-card.webp
alt: Three photos of the SmartWheel prototype. A yellow saucer-style hamster wheel on its stand, wired to an ESP8266 board on a breadboard.
caption: "The wheel prototype. A rotary encoder sits under the wheel and is wired to an ESP8266 on the breadboard."
tools: ESP8266, Arduino, React, Firebase
links:
- name: Code
  url: https://github.com/Aloha-Churchill/racing-rodents-react
---

My sister is an animal lover and has owned multiple rodent species, including hamsters. We were reading something that said “hamsters run a marathon each night” and were skeptical about that claim, to say the least.

My mom had the idea to build a wheel that could actually track the distance the hamster ran. I built this little prototype and a web-application counterpart so that people could track how far their rodents “raced”.

A rotary encoder under the wheel counts how far it turns, and an ESP8266 microcontroller connects to WiFi and sends the count to a Firebase Realtime Database.

The website is written in React. You create an account with your device number and email address, connect the wheel to WiFi, and the dashboard shows your pet’s distance in real time.

Unfortunately, hamsters have the tendency to nibble away at almost anything (really, it’s quite amazing, they will nibble *anything*). So as it stood, it was not safe enough to have a real hamster try it for a long period of time.
