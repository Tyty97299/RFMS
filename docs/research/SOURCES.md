# Research Sources and Credits

Round 1 — 2026-12-31. Collected with BrowserOS Neo (Bing searches and page
visits) on PC-Tylian, plus direct downloads.

## Search trail (Bing via BrowserOS Neo)

Queries used on `bing.com/images` and `bing.com/search`:

- Microsoft Flight Simulator 2024 Cessna 172 cockpit view screenshot
- MSFS 2024 approach runway airport screenshot
- MSFS 2024 clouds sunset sky screenshot
- MSFS 2024 photogrammetry city aerial screenshot
- MSFS 2024 mountains terrain bush flying screenshot
- MSFS 2024 water ocean coast screenshot
- MSFS 2024 night city lights approach screenshot
- MSFS 2024 rain weather storm clouds screenshot
- MSFS 2024 Airbus A320 cockpit view screenshot
- MSFS 2024 flight planning world map menu UI screenshot
- MSFS 2024 graphics volumetric clouds photogrammetry lighting improvements
- MSFS 2024 performance FPS DLSS frame generation ray tracing
- Apple A17 Pro iPhone 15 Pro specs / Metal 3 hardware ray tracing

Pages read:

- Microsoft Flight Simulator 2024 store page data (Steam app 2537590) for the
  official screenshots.
- Apple iPhone 15 Pro Tech Specs: https://support.apple.com/en-us/111829
  (display, chip, refresh rate).
- Bing result snippets for MSFS 2024 graphics settings guides: Terrain LOD,
  Volumetric Clouds, Trees and Raytraced Shadows are named as the main GPU
  cost items; MSFS 2024 on PC has no ray-traced reflections by default and
  reflections are screen-space based. RTX shadows are optional on PC.

Note: several forum threads mixed in screenshots from other simulators
(FlightGear HUD visible). Those images were removed and are not part of the
reference set.

## Reference image sources

| File | Source |
|---|---|
| 01-c172-cockpit-msfs2024.jpg | forums.flightsimulator.com, MSFS 2024 C172 thread |
| 02-c172-g1000-panel-msfs2024.jpg | forums.flightsimulator.com, MSFS 2024 C172 G1000 |
| 03-a320-cockpit-fenix-msfs2024.jpg | simpictures.com (Fenix A320 in MSFS 2024) |
| 04-a320-cockpit-pov-msfs2024.jpg | MSFS 2024 key art (YouTube store thumbnail) |
| 05-runway-airport-enal-msfs2024.jpg | Orbx, ENAL Alesund for MSFS 2024 |
| 06-sunset-light-msfs2024.jpg | forums.flightsimulator.com, sunset screenshots |
| 07-photogrammetry-city-paris-msfs.jpg | flyawaysimulation.com (MSFS city photogrammetry) |
| 08-mountains-jet-alps-msfs2024.jpg | forums.flightsimulator.com, screenshot challenge |
| 09-water-coast-vessels-msfs2024.jpg | Mudspike forums, MSFS 2024 screenshots |
| 10-night-approach-los-angeles-msfs2024.jpg | flightsimulator.com forums, MSFS 2024 night view |
| 11-weather-ui-cloud-layer-msfs.jpg | forums.flightsimulator.com, cloud rendering thread (MSFS 2020 UI) |
| 12-flight-planner-route-msfs2024.jpg | forums.flightsimulator.com, MSFS 2024 flight planner |
| 13-world-map-ui-msfs2024.webp | msfsaddons.com, MSFS 2024 flight planner UI |
| 14-24 (official-*) | Official Microsoft Flight Simulator 2024 store screenshots, Steam app 2537590 |

## Free data and assets for the build

All links were checked and returned HTTP 200 on 2026-12-31 unless noted.

| Need | Source | License / terms |
|---|---|---|
| Elevation (DEM) | AWS Terrain Tiles (Terrarium PNG), `https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png`, docs at https://github.com/tilezen/joerd | Open data, attribution in registry (https://registry.opendata.aws/terrain-tiles/) |
| Satellite imagery (global) | Esri World Imagery, `https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}` | Free with attribution to Esri and imagery partners; keep the credit line in app and README. Check terms before public release. |
| Satellite imagery (fallback/alternate) | Sentinel-2 cloudless 2024, `https://tiles.maps.eox.at/wmts/1.0.0/s2cloudless-2024_3857/default/g/{z}/{y}/{x}.jpg` | CC BY 4.0 (EOX, s2maps.eu), credit required |
| Close-up airport imagery | Esri World Imagery at zoom 17-19 | As above |
| Runways and airports | OurAirports data, `https://davidmegginson.github.io/ourairports-data/runways.csv` and `airports.csv` | Public domain |
| Buildings, roads, landuse, water | OpenStreetMap via Overpass API, `https://overpass-api.de/api/interpreter` | ODbL, credit "© OpenStreetMap contributors" |
| Coastlines, lakes (offline fallback) | Natural Earth, https://www.naturalearthdata.com/ | Public domain |
| Weather (clouds, wind, temp) | Open-Meteo, `https://api.open-meteo.com/v1/forecast` | Free, no key, attribution required |
| Weather (aviation) | aviationweather.gov METAR/TAF API | US government, public domain |
| PBR textures | Poly Haven https://polyhaven.com/ (CC0), ambientCG https://ambientcg.com/ (CC0) | CC0 |
| Sky/IBL reference | Poly Haven HDRIs (CC0) | CC0 |
| Aircraft model | Use only a CC0 or CC-BY model (for example a CC-licensed Cessna 172 on Sketchfab, credit in docs/CREDITS.md) or build a procedural C172 to real dimensions | Must be free and credited; no MSFS or payware assets |
| Runway marking reference | FAA AIM / ICAO Annex 14; runway designators 6 m wide x 18 m tall on code 3/4 runways; centreline 0.9 m wide | Reference only |

## LOWI Innsbruck baseline (from OurAirports runways.csv)

- Runway 08/26: 6,562 ft x 148 ft = 2,000 m x 45 m, asphalt, lighted.
- Threshold 08: 47.258801 N, 11.330922 E, elevation 1,913 ft.
- Threshold 26: 47.261632 N, 11.357028 E, elevation 1,900 ft.
- Headings: 081 and 261 degrees (as published by the data).
- Grass runway 08G/26G also exists (not needed for pass 1).
