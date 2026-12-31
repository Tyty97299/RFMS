# RMFS Realism Bar

Version 1.0 — 2026-12-31
Owner: Tylian. Maintained by the realism orchestrator.
Target device: iPhone 15 Pro. Target look: Microsoft Flight Simulator 2024.

This file is the contract between the builder and the reviewer. A pass is
judged against this file, not against effort.

---

## 1. The bar in one sentence

From a normal seated view at 1,500 to 4,000 ft, a screenshot of RMFS must be
mistaken for MSFS 2024 at first glance by a flight simmer: real Earth below,
real sky and clouds above, photo-based materials, true scale, and light that
behaves like daylight. No bloxy, cartoon, toy or Roblox look anywhere.

Reference images for every claim below are in `docs/research/img/`.
Image sources and credits are in `docs/research/SOURCES.md`.

---

## 2. Target device and hard limits

From Apple's iPhone 15 Pro tech specs (support.apple.com/en-us/111829):

| Item | Value |
|---|---|
| Display | 6.1-inch OLED, 2556 x 1179 px, 460 ppi, ProMotion up to 120 Hz |
| Chip | A17 Pro: 6-core CPU, 6-core GPU (hardware ray tracing), 16-core Neural Engine |
| Memory | 8 GB RAM (reported) |
| Graphics API | Metal 3 |

What this means for RMFS:

- Native resolution is 2556 x 1179. Render scale 0.75 to 1.0 is allowed.
  Below 0.75, the image must still hold crisp edges on the runway and horizon.
- The GPU is a phone GPU. Frame budget at 60 FPS is 16.7 ms. Frame budget at
  the 30 FPS floor is 33.3 ms. "MSFS-like" does not mean "PC Ultra settings".
  It means the **same visual language** with smart budgets: correct colors,
  real data, real light, and no placeholder shapes.
- Hardware ray tracing is available but optional. Do not use it if it drops
  the frame rate under 30 FPS. Water, glass and wet runway can use screen-space
  or cube-map reflections first.

---

## 3. Reference images (the target)

| File | What it shows | Use it to judge |
|---|---|---|
| `01-c172-cockpit-msfs2024.jpg` | Cessna 172 cockpit, MSFS 2024 | Cockpit geometry, panel look, window frames |
| `02-c172-g1000-panel-msfs2024.jpg` | C172 G1000 glass panel | Instrument legibility and layout |
| `03-a320-cockpit-fenix-msfs2024.jpg` | A320 cockpit in MSFS 2024 | PBR panels, wear, materials |
| `04-a320-cockpit-pov-msfs2024.jpg` | Cockpit POV on approach (key art) | First-person framing, FOV, horizon |
| `05-runway-airport-enal-msfs2024.jpg` | Coastal airport runway/taxiway | Runway markings, apron, water edge |
| `06-sunset-light-msfs2024.jpg` | Low sun over clouds | Golden-hour color and haze |
| `07-photogrammetry-city-paris-msfs.jpg` | Aerial city with river (MSFS 2024) | City ground detail, river, bridges |
| `08-mountains-jet-alps-msfs2024.jpg` | Jet over the Alps | Mountain ridges, snow, aerial haze |
| `09-water-coast-vessels-msfs2024.jpg` | Coast and open water | Water color, waves, shore blending |
| `10-night-approach-los-angeles-msfs2024.jpg` | Night approach into LA | City lights, runway lighting |
| `11-weather-ui-cloud-layer-msfs.jpg` | Cloud layer seen from above (weather UI) | Cumulus fields from above |
| `12-flight-planner-route-msfs2024.jpg` | Flight planner route page | MSFS 2024 menu style, map UI |
| `13-world-map-ui-msfs2024.webp` | World map / globe UI | Menu look, map colors |
| `14-official-yosemite-valley-river-msfs2024.jpg` | Valley, river, cliffs, trees (official) | Terrain, river, vegetation, sky |
| `15-official-cropduster-sunset-msfs2024.jpg` | Low sun, desert, aircraft (official) | Sun glow, ground haze, exposure |
| `16-official-balloons-sunset-msfs2024.jpg` | Balloons at sunset (official) | Sky color ramp, silhouettes |
| `17-official-storm-clouds-silhouette-msfs2024.jpg` | Storm cloud deck and funnel (official) | Volumetric cloud mass, backlighting |
| `18-official-helicopter-forest-msfs2024.jpg` | Helicopter in forest (official) | Trees, shafts of light, ground detail |
| `19-official-glider-pinnacle-msfs2024.jpg` | Glider at a rock pinnacle (official) | Cumulus, distant ridges, scale |
| `20-official-rio-blimp-msfs2024.jpg` | Rio and Sugarloaf (official) | City + coast + mountains from altitude |
| `21-official-helicopter-mountains-msfs2024.jpg` | Helicopter over alpine peaks (official) | Rock and snow material, depth |
| `22-official-airliner-ramp-sunset-msfs2024.jpg` | Airliner on ramp at sunset (official) | Ramp materials, tower, warm light |
| `23-official-xcub-shed-msfs2024.jpg` | XCub and a person by a shed (official) | Ground detail, trees, warm light |
| `24-official-bush-strip-crew-msfs2024.jpg` | Bush strip with plane, crew and jeep (official) | People and vehicle scale, dirt strip |

Files 14-24 are official MSFS 2024 store screenshots (Steam app 2537590).
Files 01-13 are community screenshots and UI captures.

---

## 4. Checkable rules

Each rule has an ID. **MUST** = blocks acceptance. **SHOULD** = expected by
pass 4 unless noted. Each pass lists only the rules it targets, but every
pass must not break a rule already met.

### A. World and ground (W)

| ID | Rule | How to check | Level |
|---|---|---|---|
| W1 | Ground uses real satellite/ortho imagery. Photo detail (roads, fields, roofs, riverbanks) is visible near the airport. No flat vertex-colored ground anywhere. | Screenshot of airport + 3 km around it. Compare with 05, 07, 14. | MUST from pass 1 |
| W2 | Terrain comes from real elevation data. Ridges, valleys and slopes look like the real place. No smooth blobs. No vertical exaggeration above 1.5x, and 1.0x is preferred. | Compare ridge line and river valley with real map; debug height overlay. | MUST from pass 1 |
| W3 | True metric scale: runway 08/26 at LOWI is 2,000 m x 45 m, heading 081/261. C172: wingspan 11.00 m, length 8.28 m, height 2.72 m, eye height about 2.4 m above ground. Trees 8-25 m. Roads 6-12 m wide. | Debug scale overlay, runway numbers vs aircraft, measurement grid screenshot. | MUST from pass 1 |
| W4 | No visible texture repetition or tile seams within 5 km. Distance blends to a lower detail level without a hard line. | Fly a straight 5 km line and capture 3 frames. | MUST from pass 2 |
| W5 | Buildings use real footprints (OSM or equivalent) with height, roof shape and a non-uniform wall material. No gray boxes on a grid. Distant buildings fade into photo texture. | Ramp and city screenshots. Compare with 07, 20. | MUST from pass 2 |
| W6 | Vegetation is clustered from real land cover. Tree heights and colors vary. Edges are soft. No lollipop or sphere trees, no neon green. | Forest and valley edge screenshot. Compare with 14, 18. | MUST from pass 2 |
| W7 | Water (river, lake, sea) has Fresnel sky reflection, sun glitter and slow wave normals. Shorelines blend into ground, not a hard polygon cut. Not a flat bright-blue sheet. | LOWI river screenshot, coast screenshot. Compare with 09, 20. | MUST from pass 2 |
| W8 | Night: towns read as warm and cool light clusters tied to roads and buildings. Runway edge, threshold, centerline and PAPI lights have correct color (PAPI: 2 red, 2 white on glide path), small glow and correct spacing. | Night approach screenshot. Compare with 10. | MUST from pass 3 |

### B. Sky, weather and time (S)

| ID | Rule | How to check | Level |
|---|---|---|---|
| S1 | Sky is a real scattering model (Rayleigh + Mie or equivalent): deep blue zenith, pale horizon, warm glow near the sun, smooth darkening at dusk. No banding and no flat gradient dome. | Screenshots at 12:00, 18:00 and 20:00 local. Compare with 06, 16, 19. | MUST from pass 1 |
| S2 | Sun and moon position comes from real date/time at the airport latitude and longitude. Shadow direction matches the sun. | Sun position check against NOAA solar calculator for LOWI (47.260 N, 11.344 E) at known times; shadow vs sun in screenshot. | MUST from pass 1 |
| S3 | Clouds are volumetric in look: lit bright tops, blue-grey shaded bases, soft feathered edges, silver lining near the sun, depth when flying past and through. At least a cumulus layer and a flat stratus layer. No sprite cards and no blurred noise blobs. | Screenshot above, at and under the cloud layer. Compare with 11, 17, 19. | MUST from pass 1 (one layer), pass 3 (weather set) |
| S4 | Weather is live or preset: clear, few, scattered, broken, overcast, rain, storm. Cloud cover and wind come from a free weather source (Open-Meteo or METAR) when live is on. Rain shows streaks and a wet runway with soft reflections. | Weather preset grid screenshots and live-weather screenshot. | MUST from pass 3 |
| S5 | Full time of day: dawn, morning, noon, golden hour, dusk, night. Colors do not just multiply orange onto the scene. Night is dark blue, not black, and lights glow softly. | 5 screenshots over the same view at different hours. | MUST from pass 2 (beta), pass 3 (full) |
| S6 | Aerial perspective: distant terrain loses contrast and shifts blue with distance. Fog/visibility limits the horizon smoothly. No visible far clip edge. | 30 km mountain view screenshot. Compare with 19, 21. | MUST from pass 1 |

### C. Lighting and materials (L)

| ID | Rule | How to check | Level |
|---|---|---|---|
| L1 | Every visible surface uses PBR: albedo, normal, roughness, metalness. No untextured flat materials on aircraft, runway, buildings or ground. | Close-up screenshots of runway, C172 paint, building wall. | MUST from pass 1 |
| L2 | Filmic/ACES tone mapping with gentle auto exposure. White paint is not blown out. Colors are natural, not oversaturated. | Histogram or pixel sample in screenshots; check runway white and cloud white. | MUST from pass 1 |
| L3 | Sun shadows on terrain, buildings and aircraft, with soft edges. Contact shadows/darkening under wheels, trees and building bases. | Low-sun and noon screenshots. | MUST from pass 1 (terrain/aircraft), pass 2 (buildings/trees) |
| L4 | Reflections: water Fresnel, glass reflecting sky, wet runway at night. Ray tracing only if frame rate stays at 30 FPS or more. | Water and wet-runway screenshots. | MUST from pass 2 |
| L5 | Runway and apron materials show wear: rubber at touchdown, fine asphalt grain, painted lines with slight wear, grass edges. Not a clean gray slab. | 2 m above runway close-up screenshot. Compare with 05. | MUST from pass 2 |
| L6 | Ground and cloud colors match reality: olive and mid-green grass, grey-brown rock, grey-white snow, warm city lights, cool runway edge lights. No pure (0,255,0) green or saturated cyan. | Pixel sample of vegetation/rock/water in screenshots; compare with 14, 21. | MUST from pass 1 |

### D. Aircraft exterior (A)

| ID | Rule | How to check | Level |
|---|---|---|---|
| A1 | Cessna 172 Skyhawk proportions: high wing, wing struts, fixed tricycle gear, two-blade prop, swept vertical tail. Smooth shading, no faceted silhouette at 5 m. | Chase and side screenshots. | MUST from pass 1 |
| A2 | Paint and materials: white glossy paint with accent stripe, metallic spinner, rough dark tires, glass canopy reflecting sky, subtle panel lines and rivets in normal maps. Not plastic. | 3 m side close-up. Compare with 22, 24. | MUST from pass 1 |
| A3 | Controls move: ailerons, elevator, rudder, flaps. Nav, beacon, strobe and landing lights show at the right time. | 2 screenshots of control deflection and lights at night. | MUST from pass 3 |
| A4 | Propeller: visible blur disc with tip color when running; faint blades at idle. | Screenshot at idle and at full power. | MUST from pass 1 |
| A5 | Hero model has a smooth silhouette from 3 m to 50 m. LOD switch is not visible. | Chase-cam sunset screenshot. | SHOULD |

### E. Cockpit (C) — pass 2 and later

| ID | Rule | How to check | Level |
|---|---|---|---|
| C1 | Pilot eye view: about 1.25 m above the seat, camera 2.4 m above ground, horizontal FOV 60-70 degrees, horizon near mid-screen. | Cockpit screenshot vs 01, 04. | MUST from pass 2 |
| C2 | Real 3D cockpit: glareshield, window frames, yokes, throttle/mixture, pedals, seats, panel with screws and PBR textures. No flat painted panel overlay. | Cockpit screenshots left/right/up. Compare with 01, 03. | MUST from pass 2 |
| C3 | Working instruments: G1000 style PFD/MFD (or six-pack): airspeed tape, attitude, altitude, HSI, vertical speed, engine RPM/EGT, flap indicator. Values are live and correct at phone size. Glass shows faint reflections. | Read values at known flight states; compare with 02. | MUST from pass 2 |
| C4 | Cockpit lighting at night (dimmable), and small airframe buffet in turbulence. Camera never clips through geometry. | Night cockpit screenshot and a turbulence clip. | MUST from pass 3 |
| C5 | Window arcs, reflections and dirt are subtle and never look like a sticker. | Cockpit into-sun screenshot. | SHOULD |

### F. Flight and feel (F)

| ID | Rule | How to check | Level |
|---|---|---|---|
| F1 | Rigid-body 6DOF flight model with lift, drag, thrust, weight and control surfaces. C172 targets: stall 48 KIAS clean / 40 KIAS full flap, rotation about 55 KIAS, best climb 74-79 KIAS, cruise about 120 KTAS, approach 65-70 KIAS. | In-app telemetry vs targets. | MUST from pass 1 (basic), pass 3 (tuned) |
| F2 | Ground handling: nosewheel steering, brakes, rolling friction, crosswind weathervane, touchdown and bounce. | Landing clip and telemetry. | MUST from pass 3 |
| F3 | Touch controls: yoke drag with smooth nonlinear response, throttle and flap controls reachable, rudder via slider or twist. No accidental abrupt inputs. | Touch recording or described test steps with values. | MUST from pass 2 |
| F4 | Weight and inertia feel: no arcade snap roll or instant stop. | 30 s telemetry log of roll and pitch response. | MUST from pass 3 |
| F5 | Basic systems: throttle, mixture, flaps, trim, lights, parking brake, engine start. Engine responds to mixture at altitude. | Checklist run with values. | MUST from pass 3 |
| F6 | Cameras: cockpit, chase, wing and tower view with smooth damping. FOV control. | One screenshot from each camera. | MUST from pass 2 |

### G. UI and app shell (U)

| ID | Rule | How to check | Level |
|---|---|---|---|
| U1 | Quiet MSFS-like style: charcoal glass panels, thin separators, small caps labels, SF Pro. Apple liquid glass where it fits on iOS 26. No emoji, no comic fonts, no giant bright buttons, no neon. | UI screenshots vs 12, 13. | MUST from pass 1 |
| U2 | World map: real coastlines and terrain, airport markers, route line, aircraft card, live weather tile, "Start flight". No fake map. | World map screenshot vs 13. | MUST from pass 2 |
| U3 | In-flight HUD is hidden by default. One small translucent bar: pause, camera, settings. No clutter in the middle of the screen. | In-flight screenshot. | MUST from pass 1 |
| U4 | Loading screen shows real progress (tiles ready, scenery loaded). No fake splash and no long black screen. | Screen recording of cold launch. | SHOULD |

### H. Performance and platform (P)

| ID | Rule | How to check | Level |
|---|---|---|---|
| P1 | Sustained 30 FPS minimum, 45-60 FPS target, 1% low of 24 FPS or more, on iPhone 15 Pro at render scale 0.75-1.0. | Perf overlay screenshot over 60 s in the acceptance scenarios. | MUST every pass |
| P2 | GPU frame 20 ms or less, CPU frame 8 ms or less at the 30 FPS floor. | Perf overlay and Xcode GPU capture summary. | MUST every pass |
| P3 | App memory 1.5 GB or less. Install size 200 MB or less before cached tiles. Tile cache 2 GB max with eviction. | Xcode memory gauge or in-app meter; IPA size. | MUST every pass |
| P4 | Tile streaming is async with an LRU cache. No main-thread stall over 50 ms. Offline fallback shows low-res world, never blank or checkerboard. | Hitch log and airplane-mode screenshot. | MUST from pass 1 |
| P5 | 10-minute flight keeps FPS within 80% of the first minute (thermal test). | Perf log with timestamps. | SHOULD from pass 2 |
| P6 | GitHub Actions `xcodebuild` is green on every push. Unsigned IPA artifact is built. No release, no TestFlight, and no IPA is sent to the owner until the IPA gate below passes. | Actions run URL and commit. | MUST every pass |

---

## 5. Automatic fail (toy list)

Any one of these fails the pass, even if everything else is good:

1. Vertex-colored or flat-colored terrain, or ground without real imagery.
2. Untextured gray boxes for buildings, or default primitive materials.
3. Sphere, capsule or cone trees; neon green vegetation.
4. 2D sprite clouds, flat white sky, or a visible skybox seam.
5. Oversaturated "mobile game" palette, or crushed black night.
6. Visible repeating texture grid or a hard terrain edge.
7. HUD with emoji, cartoon icons, or comic fonts.
8. Arcade physics: instant roll, instant stop, no inertia.
9. Copying MSFS assets, logos, aircraft models, or sounds. Microsoft and MSFS trademarks must not be used as RMFS branding.
10. Paying for anything: every data source, asset and tool must be free and license-compatible, with credit in `docs/CREDITS.md`.

---

## 6. Required acceptance screenshots

The builder must commit real captures from the built app (not renders from a
separate mockup) to `docs/reviews/evidence/pass-<N>/`. Captures must be taken
by the app itself or through CI (iOS Simulator screenshot job or an offscreen
Metal render tool that runs the same shaders and scene code).

| ID | Scene | When |
|---|---|---|
| S1 | LOWI final RWY 08, 3 nm out, 3,000 ft MSL, 18:10 local, golden hour | Pass 1 |
| S2 | LOWI apron, chase view of C172 at 5 m, 09:00 local | Pass 1 |
| S3 | Weather preset "storm" or "overcast" 4,000 ft over the valley | Pass 1 (one layer), pass 3 (set) |
| S4 | Night approach RWY 08, 2 nm out, 600 ft AGL | Pass 2+ |
| S5 | Cockpit cruise at 2,000 ft AGL over the valley with G1000 live | Pass 2+ |
| S6 | World map with LOWI selected, route and aircraft card | Pass 2+ |

---

## 7. IPA gate

An unsigned IPA may be offered to the owner only when:

1. Passes 1 to 6 are accepted.
2. S1-S6 have been re-captured on the final code and pass every MUST rule.
3. The owner agrees that the screenshots look like MSFS on a phone.

Until then, the owner gets screenshots and numbers, not an IPA.
