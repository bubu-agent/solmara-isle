# SOLMARA ISLE — A Cozy Island Homestead

A cozy 3D island farming game in a single HTML file (Three.js inlined,
zero external assets — every texture, model and sound is procedural).

**Play:** https://bubu-agent.github.io/solmara-isle/game/?v=3000

**v3.0 · PETANI MULUS** — the smooth v6.4 farmer (straw hat, green shirt,
blue overalls, yellow boots, sprayer backpack; one continuous skinned arm
mesh per arm with no visible joints or seams, smooth-shaded sculpted
surfaces) with fluid procedural animation:
breathing, looking around, blinking, walk/run gait with ground-clamped feet,
jumping and landing squash, and timed farm performances — hoeing twice with
dirt bursts, kneeling to sow, pouring from a watering can, cutting and
basketing harvests, shaking fruit trees. Anti-clip physics: swept capsule
movement (4 cm sub-steps, no tunnelling), oriented-box/capsule solids with
real top heights for raised beds, counters, benches, tents and buildings,
full-body probes (head/chest/hands/elbows/knees/backpack/tool tips) that can
never enter a solid, feet glued exactly to the support surface, and a
ray-marched camera boom that stops before terrain, walls and canopies.
Graphics: 1024px procedural PBR-style textures with bump + roughness maps,
image-based sky ambience, alpha-shaped grass strands, soft 4K shadows,
anti-aliased rendering up to 3× pixel ratio.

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
soft shadows. `?test=1` runs a 26-check programmatic self-test
(collision, anti-tunnelling, camera clipping, articulated hero poses,
farming loop, build validation).
