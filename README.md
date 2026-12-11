# SOLMARA ISLE — A Cozy Island Homestead

A cozy 3D island farming game in a single HTML file (Three.js inlined,
zero external assets — every texture, model and sound is procedural).

**Play:** https://bubu-agent.github.io/solmara-isle/game/?v=2000

**v2.0 · REALISTIC** — 1024px procedural textures with bump mapping + 16× anisotropy,
anti-aliased rendering up to 2.5× pixel ratio, a detailed 3D hero (face, hair, scarf,
backpack, fingers, boot soles), a majestic horizon of distant snow-capped islands with
a sweeping lighthouse and waterfall, and realistic fading boot footprints left by
every step (wet sand and mud hold them longest).

## Features
- 🌅 Living island: beach + dock + sailboat, pine forest, pond with an
  arched bridge, a stream, hills, fruit & blossom trees, butterflies,
  birds, falling leaves, sparkling water, fireflies at night
- 🌱 Full farming loop: 20 soil plots — plant seeds, water them, watch
  tomato / pumpkin / wheat / berry crops grow in stages, harvest, sell
  at the market stall, buy more seeds; shake fruit trees for apples;
  sleep at the cottage to advance the day
- 🔨 Build mode: place fences, lamp posts, benches, flower pots, tents
  and mini cottages with coins (ghost preview, rotation, validity check)
- ✨ Three island secrets: a crystal cave, a treasure chest on a
  stepping-stone islet, and an ancient sun statue — each with a reward
- 🌙 Day/night cycle: moving sun & moon, changing sky, lamps and
  cottage windows glow at night
- 🌿 Instanced grass (up to 12k blades) that sways in the wind and
  bends away from the player as you brush through it
- 🧱 Solid collision: trees, rocks, buildings, fences, bridge rails,
  cliffs and deep water all block the player; the camera boom shortens
  instead of clipping through obstacles
- 🎵 Cozy synth music (WebAudio chords + melody, birdsong by day,
  crickets at night) and sound effects, M to mute
- 📱 Touch joystick + ACT/JUMP buttons on mobile; adaptive pixel ratio
  and antialiasing keep it smooth

## Controls
WASD / arrows move · Shift run · Space jump · E interact ·
B build mode (1–6 select, R rotate, E place) · drag to look ·
scroll to zoom · M mute

## Tech
Single-file Three.js, procedural canvas PBR-style textures (grass,
soil, wood, bark, stone, leaves, roof tiles, plaster, cobblestone),
vertex-coloured smooth terrain, custom sky/water/grass shaders,
soft shadows. `?test=1` runs a 17-check programmatic self-test
(collision, farming loop, build validation).
