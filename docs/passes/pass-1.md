# Pass 1 — Real Earth, real light (Foundation at LOWI Innsbruck)

Status: ready for builder
Depends on: nothing (first pass)
Target device: iPhone 15 Pro. Build: GitHub Actions. No IPA delivery.

Read first:
- `docs/REALISM-BAR.md` (the rules this pass is judged by)
- `docs/research/SOURCES.md` (free data links and credits)
- `docs/reviews/pass-0-review.md` (why this pass is the foundation)
- `docs/research/img/` (reference images; compare 01, 04, 05, 06, 08, 14,
  17, 19, 21, 22, 23)

---

## Goal in one line

Create the RMFS iOS app and make one real place — Innsbruck (LOWI) and its
alpine valley — look like MSFS 2024 from a chase view: real satellite ground,
real elevation, a physically lit sky with a low sun, one volumetric cloud
layer, the real runway 08/26 with correct markings, and a scaled, PBR Cessna
172 flying a short final approach.

---

## 0. Repository setup

1. The repo `github.com/Tyty97299/RFMS` already exists (public, MIT) and
   contains `docs/`. Do not delete or rewrite `docs/REALISM-BAR.md`,
   `docs/research/`, `docs/reviews/pass-0-review.md` or this file.
2. Replace the placeholder `README.md` with a short real one: what RMFS is
   (one paragraph), how to build, how the CI works, where the docs are, and
   the credits link.
3. Keep the MIT `LICENSE`.
4. Add `docs/CREDITS.md` listing every data source and asset with license and
   link (see `docs/research/SOURCES.md`).

---

## 1. App and CI (must work first)

- Xcode project `RMFS.xcodeproj`, Swift 5.10+/6, SwiftUI app shell, bundle id
  `com.tyty97299.rmfs`, deployment target iOS 17.0 or later, family iPhone
  only, portrait and landscape (landscape for flight), no third-party
  paid SDKs.
- Renderer: **Metal 3** with `.metal` shaders in the app target. Do not use
  SceneKit/RealityKit as the main renderer; they cannot reach the look.
- GitHub Actions `.github/workflows/ios.yml` on a macOS runner:
  - `xcodebuild` build for `generic/platform=iOS` with
    `CODE_SIGNING_ALLOWED=NO`.
  - Run unit tests.
  - Package the unsigned `.app` into an unsigned `.ipa` as a build
    **artifact** (never a Release, never sent to the owner).
  - Screenshot job (see section 7): boot the app in the iOS Simulator with a
    scenario launch argument and save PNGs as artifacts. If Simulator Metal
    does not work on the runner, add a small macOS command-line target
    (`rmfs-render`) that links the same renderer and shaders and writes PNGs
    offscreen. Real screenshots from real app code are mandatory.
- No app code exists yet; design the structure as you see fit. Suggested:
  `App/`, `Render/`, `World/`, `Flight/`, `UI/`, `Shaders/`, `Tests/`.

---

## 2. World: real Innsbruck (LOWI)

Default flight: LOWI (47.260 N, 11.344 E), runway 08/26, 2,000 m x 45 m,
asphalt, headings 081/261, threshold elevations 1,913 ft (08) and 1,900 ft
(26). The valley is the Inn river with the city of Innsbruck and the Nordkette
mountains to the north. This gives mountains, a city, a river, an airport and
open sky in one frame — the best MSFS-like test scene.

Implement:

1. **Geodesy.** WGS84 to local tangent-plane meters; slippy XYZ tile math;
   coordinate conversion to/from lat/lon for runway thresholds and the
   aircraft. Unit tested.
2. **Elevation.** Stream AWS Terrain Tiles (Terrarium PNG), decode height in
   meters, build a heightfield per terrain chunk. 1.0x scale (no inflation).
3. **Imagery.** Stream Esri World Imagery tiles (z17-19 near the airport,
   z12-14 for the valley, z9-10 for far mountains) with Sentinel-2 cloudless
   2024 as fallback. Correct UV mapping onto the heightfield, mipmaps,
   anisotropic filtering, and a cross-fade between zoom levels so no seam or
   pop is visible.
4. **Terrain mesh.** Frustum-clipped chunk LOD around the camera, skirts to
   hide cracks, smooth normals from the heightfield. Chunk sizes tuned for
   the phone (for example 256 m, 1 km, 4 km rings). Budget: terrain draw 6 ms
   or less.
5. **Airport.** Flatten the heightfield under the LOWI airfield to the real
   apron/runway elevation. Build the runway from OurAirports data as its own
   high-detail mesh with a PBR asphalt material:
   - 2,000 m x 45 m, heading 081/261, threshold coordinates above.
   - Markings at the real sizes (ICAO/FAA): threshold bars, runway
     designators "08" and "26" about 6 m x 18 m, centreline 0.9 m wide,
     touchdown-zone pairs, aiming points, edge lines.
   - Runway edge white lines, asphalt grain, tire rubber near touchdown,
     grass strips with uneven color, connected taxiway/apron.
   - PAPI: 4 light units on the left of RWY 08, about 300 m past the
     threshold, showing red/white.
6. **Buildings and vegetation (basic but not toy-like).** OSM building
   footprints near the airport/valley where available (pre-fetch with
   Overpass during build or fetch at runtime with cache; if offline, skip
   them without crashing). Extrude with real heights (default 3-4 floors when
   missing), muted roof/wall PBR material and soft shadows. Tree clusters
   from OSM forest/wood/grass landuse: soft alpha cards with varied heights
   and olive/mid-green colors. No sphere/capsule trees. Trees may be simple
   in pass 1; they may not look like toys.
7. **Water.** The Inn river and any lakes inside the area: animated normal
   map, Fresnel sky reflection, subtle sun glitter, smooth shore blend.
8. **Streaming.** Async tile fetch with an LRU cache on disk and memory. Low
   priority for far tiles. Show a real loading state until the tiles around
   the start position are ready. Offline fallback: low-res packed terrain
   and flat muted ground, never a blank or checkerboard screen.

Attribution: show small credits text ("Imagery © Esri, Maxar, Earthstar
Geographics, CNES/Airbus DS, USDA, USGS, AeroGRID, IGN, GIS User Community ·
Map data © OpenStreetMap contributors · Terrain: AWS Terrain Tiles ·
Sentinel-2 cloudless by EOX") on the loading/settings screen.

---

## 3. Sky, sun and clouds

1. **Sky.** Analytic atmospheric scattering (Rayleigh + Mie; Preetham or
   Hosek-Wilkie style, or a single-scattering raymarch) rendered as a
   fullscreen sky pass. Blue zenith, pale horizon, warm scattering near the
   sun, deep blue twilight. Dither to kill banding.
2. **Sun.** Position from the real date, time and lat/lon (solar ephemeris,
   accuracy about 0.5 degrees) with a visible sun disc and soft bloom.
   Default scene S1: 2026-06-21, 18:10 local (CEST) at LOWI — a low golden
   sun. Directional light, ambient/sky light from the sky model.
3. **Shadows.** Cascaded shadow maps (2-3 cascades, 2048 px) on terrain,
   the aircraft, runway and buildings. Soft PCF. Tune bias to avoid acne and
   peter-panning.
4. **Aerial perspective.** Distance haze with blue shift and contrast loss;
   near mountains slightly hazy, far ridges blue-grey, horizon seamless.
5. **Tone mapping.** ACES or similar filmic curve with gentle exposure
   adaptation. Natural saturation. White paint and clouds stay below clip.
6. **Clouds.** One layer of **ray-marched volumetric clouds**:
   - 3D noise density field (Perlin-Worley style), sun scattering with
     self-shadowing (lit tops, shaded blue-grey bases, silver lining when
     backlit), soft feathered edges.
   - Render at half resolution with a depth-aware upsample, budget 8 ms GPU
     or less. If it is too slow, reduce steps or resolution, not the look.
   - Default S1: scattered cumulus (about 35% cover), cloud base about
     4,500 ft AGL. Also support a second, flat high stratus layer.
   - Clouds must receive the sun color and cast a soft darkening on the
     ground optionally (nice, not required in pass 1).
   - No 2D sprite clouds, no flat blurred noise, no repeating pattern.

---

## 4. Aircraft: Cessna 172 Skyhawk exterior

1. Model a C172 to real size: wingspan 11.00 m, length 8.28 m, height
   2.72 m; high wing with struts, two-blade prop, fixed tricycle gear, swept
   fin. Use a free CC0/CC-BY model (credit it) or build it procedurally to
   those dimensions. Smooth normals; no faceted silhouette at 5 m.
2. PBR materials: glossy white paint with a simple accent stripe, metallic
   spinner, dark rubber tires, glass canopy that reflects the sky, subtle
   panel lines/rivets in the normal map. Livery text "RMFS" is fine, not
   Microsoft/Asobo marks.
3. Propeller: at power, a translucent blur disc with painted tip arc and a
   faint blade ghost; at idle, visible slow blades.
4. Lights: landing light (white cone/glow at night), red/green nav lights,
   red beacon, white strobes.
5. Basic flight model for pass 1 (a real 6DOF rigid body with lift, drag,
   thrust, weight, control surfaces; tune later):
   - C172 targets: stall 48 KIAS clean, 40 KIAS full flaps; rotation 55
     KIAS; cruise about 120 KTAS; approach 65-70 KIAS.
   - Controls: throttle, pitch, roll, yaw, flaps (0/10/20/30), parking
     brake, engine start.
6. Start states:
   - **S1 approach:** 3 nm final for RWY 08, 3,000 ft MSL, about 75 KIAS,
     gear fixed, flaps 20, prop disc spinning, slightly nose-up.
   - **S2 ramp:** on the LOWI apron, engine at idle, prop slowly turning,
     chase camera 5 m from the aircraft at 09:00 local.
7. Camera: chase (behind/above, smooth damped) and wing view. No cockpit
   interior in this pass. Do not fake a cockpit.

---

## 5. UI (quiet, MSFS-like, no clutter)

- Launch -> short loading screen with real tile progress and credits text ->
  flight view.
- Top-left: one small translucent pill: "LOWI · C172 · 3,000 ft". Bottom:
  compact throttle and flaps controls. Top-right: pause, camera, settings.
- Use Apple liquid glass (`.glassEffect` on iOS 26 SDK, fallback ultra-thin
  Material on older iOS) only for these overlays. Charcoal glass, thin
  separators, SF Pro, small caps. No emoji, no thick outlines, no bright
  gradients.
- Settings sheet: time of day slider (05:00-22:00), weather: "S1 golden
  hour", "S2 morning", "S3 overcast", quality preset (Performance /
  Balanced / Quality), FPS + frame time overlay toggle, credits.
- Performance overlay: FPS, 1% low, GPU ms, CPU ms, memory, tiles in cache.
  Needed for the acceptance numbers.

---

## 6. Performance targets (iPhone 15 Pro)

- 30 FPS minimum sustained, 45-60 FPS target, 1% low 24 FPS or more.
- GPU frame 20 ms or less; CPU frame 8 ms or less at the 30 FPS floor.
- Memory 1.5 GB or less. Install size 200 MB or less. Tile cache bounded.
- Tile streaming never blocks the main thread for more than 50 ms.
- Provide a quality preset that holds 30 FPS first on the real device.

---

## 7. Evidence the builder must commit (so the pass can be reviewed)

Add a way for CI or a test target to launch the app in a fixed scenario and
capture PNGs. Put real captures in `docs/reviews/evidence/pass-1/`:

| File | Scene |
|---|---|
| `s1-lowi-approach-golden-hour.png` | Final RWY 08, 3 nm, 3,000 ft, 18:10 local, chase view, S1 start |
| `s2-lowi-apron-morning.png` | Apron, chase view 5 m, 09:00 local, runway and valley behind |
| `s3-lowi-overcast-4000ft.png` | 4,000 ft over the valley, stratus/overcast preset |
| `s4-lowi-runway-closeup.png` | 2 m above RWY 08 threshold looking down the runway |
| `s5-lowi-perf-overlay.png` | S1 view with the performance overlay visible |

Also commit `docs/reviews/pass-1-builder-notes.md` with:
- The Actions run URL, commit SHA, build result, IPA artifact size.
- Measured numbers on iPhone 15 Pro if the owner runs it, or simulator/CI
  numbers if not, clearly labeled.
- What is still rough (honest list).

If the iOS Simulator cannot render Metal on the CI runner, the offscreen
macOS render tool must produce these PNGs with the same scene and shader
code. Mark them as "offscreen" in the notes.

---

## 8. Done checklist

- [ ] `RFMS` builds green in GitHub Actions; unsigned IPA artifact built
      (not released, not sent to the owner).
- [ ] Unit tests pass: WGS84 <-> local meters, tile x/y/z <-> lat/lon,
      sun position at LOWI for 2026-06-21 18:10 CEST matches NOAA solar
      calculator within 0.5 degrees, LOWI runway geometry matches 2,000 m x
      45 m and headings 081/261 from OurAirports.
- [ ] S1: satellite detail (roads, fields, roofs) visible; Nordkette ridge
      with sun shadows; blue-to-warm sky; haze on distant ridges; cumulus
      with bright tops and shaded bases; runway numbers, centreline and PAPI
      visible at correct size; C172 with smooth silhouette and PBR paint.
- [ ] S2: runway slab looks like worn asphalt, not a gray box; C172 shows
      prop blur, glass reflection, tires, spinner; apron and background look
      like reference 22 and 05.
- [ ] S3: cloud layer shows volumetric form and shadowing (not sprites);
      overcast lighting is soft, not flat gray.
- [ ] S4: runway close-up passes W3, L1, L5; markings are crisp and correctly
      scaled.
- [ ] S5: FPS 30 or more, GPU 20 ms or less, CPU 8 ms or less at the 30 FPS
      floor, memory 1.5 GB or less; numbers written in the notes.
- [ ] No automatic-fail item from `docs/REALISM-BAR.md` section 5 is present.
- [ ] `docs/CREDITS.md` lists every source and asset.
- [ ] No app icon or brand uses Microsoft/Asobo/MSFS marks.

---

## 9. Out of scope for pass 1

- Cockpit interior, G1000 instruments, touch flight controls UI polish
  (pass 2).
- World map and menu flow (pass 2), ATC, traffic, audio, mission/career,
  multiplayer, App Store, TestFlight, IPA delivery to the owner.

---

## 10. Notes and risks

- **Imagery terms.** Esri World Imagery is free to display with attribution
  but has usage terms; keep the credits and be ready to switch to Sentinel-2
  cloudless (CC BY 4.0) or another open source before public release.
- **Tile etiquette.** Set a real User-Agent, use a disk cache, do not bulk
  download tile servers; fetch on demand and keep requests low during CI.
- **Licenses only.** CC0, CC-BY, MIT, BSD, Apache, public domain. No GPL
  assets in the app bundle. No paid assets. Credit everything.
- **One thing at a time inside the pass.** Build order that works: CI and
  screenshot loop first, then geodesy and terrain, then imagery, then sky and
  sun, then runway, then clouds, then aircraft, then polish and captures.
