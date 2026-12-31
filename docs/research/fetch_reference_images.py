#!/usr/bin/env python3
"""Download the curated MSFS 2024 reference images into docs/research/img/.
Sources are documented in docs/research/SOURCES.md. Run from the repo root:
    python3 docs/research/fetch_reference_images.py
"""
import os
import sys
import urllib.request

OUT = os.path.join("docs", "research", "img")
STEAM = "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2537590/"
STEAM_Q = ".1920x1080.jpg?t=1791557822"

REFS = {
    "01-c172-cockpit-msfs2024.jpg": "https://forums.flightsimulator.com/uploads/default/original/4X/d/9/0/d90d0e90ee27cbb43485e59291f8d9123f866d3b.jpeg",
    "02-c172-g1000-panel-msfs2024.jpg": "https://forums.flightsimulator.com/uploads/default/original/4X/5/3/a/53a11c7dafff2739056481c19250cc59ec337d7a.jpeg",
    "03-a320-cockpit-fenix-msfs2024.jpg": "https://cdn.simpictures.com/pictures/v2/5444be90-039a-4455-bc16-55fd2788504a/full.jpg",
    "04-a320-cockpit-pov-msfs2024.jpg": "https://i.ytimg.com/vi/08Xk1PO4ub8/maxresdefault.jpg",
    "05-runway-airport-enal-msfs2024.jpg": "https://cdn.orbxdirect.com/products/2214/6913015c46fa2.jpg",
    "06-sunset-light-msfs2024.jpg": "https://forums.flightsimulator.com/uploads/default/original/4X/c/9/7/c97000663288066e84ecf0ce87a633b215fe8cf3.jpeg",
    "07-photogrammetry-city-paris-msfs.jpg": "https://flyawaysimulation.com/images/add-ons/24985/tours-msfs-photozip-15-screen-5.jpg",
    "08-mountains-jet-alps-msfs2024.jpg": "https://forums.flightsimulator.com/uploads/default/original/4X/1/a/2/1a2f93d18b9860ad5258af779ba7c90cd57cf07c.jpeg",
    "09-water-coast-vessels-msfs2024.jpg": "https://uploads.mudspike.com/original/3X/4/7/471341918bf2540ddf2c0056622c858d38126c89.jpeg",
    "10-night-approach-los-angeles-msfs2024.jpg": "https://forums.flightsimulator.com/uploads/default/optimized/4X/2/d/b/2db5393e67316620bdd80a35c48fa1893cfa7f83_2_1380x776.jpeg",
    "11-weather-ui-cloud-layer-msfs.jpg": "https://forums.flightsimulator.com/uploads/default/original/4X/3/d/7/3d7e0f059ae28976446aef251ecad8d0179b1c90.jpeg",
    "12-flight-planner-route-msfs2024.jpg": "https://forums.flightsimulator.com/uploads/default/original/4X/e/f/9/ef95fea80418d771675ee1d1fd57543fe127bc28.jpeg",
    "13-world-map-ui-msfs2024.webp": "https://msfsaddons.com/wp-content/uploads/2024/11/MSFS-2024-flight-planner-3.webp",
    "14-official-yosemite-valley-river-msfs2024.jpg": STEAM + "ss_868397f04f4b30ffca3e76f42a6ebc252f954777" + STEAM_Q,
    "15-official-cropduster-sunset-msfs2024.jpg": STEAM + "ss_860e895e1e8ada3b3db5d85743d1caff35650704" + STEAM_Q,
    "16-official-balloons-sunset-msfs2024.jpg": STEAM + "ss_d3edc204e690a40538dc8f91171b8ba52497d42f" + STEAM_Q,
    "17-official-storm-clouds-silhouette-msfs2024.jpg": STEAM + "ss_d9ee5342a23df208728bc2d062e34c2fcdc6194f" + STEAM_Q,
    "18-official-helicopter-forest-msfs2024.jpg": STEAM + "ss_9539a4b6c09539dc61adcb06bc01e4f72785d106" + STEAM_Q,
    "19-official-glider-pinnacle-msfs2024.jpg": STEAM + "ss_5ec36e4ebb03c43fcc5d659d9a2d6d55384541e7" + STEAM_Q,
    "20-official-rio-blimp-msfs2024.jpg": STEAM + "ss_95930ffacabdc250ae4b00c4229da1b279d53766" + STEAM_Q,
    "21-official-helicopter-mountains-msfs2024.jpg": STEAM + "ss_632088560168c4be6e1b8c6b85fbf6901220ca71" + STEAM_Q,
    "22-official-airliner-ramp-sunset-msfs2024.jpg": STEAM + "ss_b031d4853f9ec7bb4b353410a75cabc5d770b9a0" + STEAM_Q,
    "23-official-xcub-shed-msfs2024.jpg": STEAM + "ss_36d622f53dcfb8b1564a1edff4647bd487b10958" + STEAM_Q,
    "24-official-bush-strip-crew-msfs2024.jpg": STEAM + "ss_d60dc790af18a3aa6fd71b1ba835b39a4add84bc" + STEAM_Q,
}

UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0 Safari/537.36")


def fetch(url):
    req = urllib.request.Request(url, headers={
        "User-Agent": UA,
        "Accept": "image/avif,image/webp,image/*,*/*;q=0.8",
        "Referer": "https://www.bing.com/",
    })
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()


def main():
    os.makedirs(OUT, exist_ok=True)
    ok = 0
    for name, url in REFS.items():
        dst = os.path.join(OUT, name)
        if os.path.exists(dst) and os.path.getsize(dst) > 20000:
            ok += 1
            print("have", name)
            continue
        try:
            data = fetch(url)
            if len(data) < 20000:
                raise ValueError("too small: %d bytes" % len(data))
            with open(dst, "wb") as f:
                f.write(data)
            ok += 1
            print("ok  ", name, len(data))
        except Exception as e:
            print("FAIL", name, repr(e)[:140])
    print("done: %d/%d" % (ok, len(REFS)))
    return 0 if ok == len(REFS) else 1


if __name__ == "__main__":
    sys.exit(main())
