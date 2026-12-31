# Pass 0 Review — What exists before Pass 1

Date: 2026-12-31
Reviewer: realism orchestrator

## What was checked

- Tylian's GitHub account `Tyty97299` (connected GitHub app, 2026-12-31):
  - Repository `RFMS`: **did not exist** (search for `RFMS user:Tyty97299`
    returned 0 results; `git ls-remote https://github.com/Tyty97299/RFMS.git`
    returned "Repository not found").
  - The only flight-sim repo is `Flight-SImulator-2026`, created 2026-02-10,
    size 0 KB, no language, no commits. It is an empty placeholder.
- Local PC: no `RFMS` folder and no git repo for the project anywhere under
  the user profile, Documents, Desktop or `D:`.
- Freebuff project "Real Mobile Flight Simulator": this orchestrator chat and
  one builder thread ("New chat", created 2026-12-31 11:43). The builder
  thread's local workspace is empty. Its messages are stored in the cloud and
  could not be read from this chat (the thread was not shared with me), so no
  builder turns, screenshots, clips, changed files or build logs were
  available.
- GitHub Actions: no repository, so no workflow runs.

Because `RFMS` did not exist, the orchestrator created the repository
(public, MIT) and pushed the research, the realism bar, the pass-1 spec and
the reference images, so the builder has a home and a target.

## Verdict

**Pass 0 = nothing delivered yet.** No app, no renderer, no aircraft, no
screenshots, no CI. Every rule in `docs/REALISM-BAR.md` is currently unmet.

## Top realism gaps (from the bar, before any code)

1. **No project or CI.** No Xcode project, no GitHub Actions build, no
   unsigned IPA artifact. Nothing can be tested.
2. **No world.** No real elevation, no satellite imagery, no airport layout,
   no water. The biggest MSFS signature is real Earth, and it is absent.
3. **No sky or light.** No scattering sky, no real sun position, no haze, no
   clouds. Without this, even good ground looks like a toy.
4. **No aircraft.** No Cessna 172 model to scale, no PBR paint, no prop
   blur.
5. **No runway.** Runway 08/26 at LOWI (2,000 m x 45 m) and its markings,
   PAPI and apron are the closest ground detail in view and must be right.
6. **No flight.** No 6DOF model, no touch controls, no ground handling.
7. **No cockpit.** No 3D cockpit and no live G1000 instruments (pass 2).
8. **No evidence loop.** The builder cannot hand over screenshots from a
   Mac-only device build. The pipeline must produce real captures (CI iOS
   Simulator screenshot job, or an offscreen Metal render tool in CI) so
   every pass can be judged from images in `docs/reviews/evidence/`.

## What good looks like for the next pass

See `docs/passes/pass-1.md`: a bootable RMFS on iPhone 15 Pro that opens on
a real alpine valley at Innsbruck (LOWI) with real imagery, real elevation,
a scattering sky with a low sun, one volumetric cloud layer, the LOWI runway
with correct markings, and a scaled, PBR Cessna 172 in chase view — with real
captures committed and a green GitHub Actions build.
