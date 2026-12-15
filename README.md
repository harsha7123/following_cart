# Following cart

A cart that follows only the person carrying its UWB tag: forward, through turns and back the other way (U-turn), while avoiding obstacles.

This repo holds the planning work: an interactive 3D explainer website, build guides as PDFs, and the Python scripts that generate those PDFs.

## Website: interactive 3D model

`website/index.html` is a single-page site (Three.js) for the 50 kg cart:

- **Assembled / Exploded:** turn the cart and pull it apart; every part is labelled.
- **Wiring:** colour-coded runs for 36 V power, 5 V power, serial/USB data, I2C/GPIO and motor phases.
- **Follow simulation:** a walker with a UWB tag goes through turns, a U-turn past the cart and obstacles. You can see the anchor's ±60° view, the lidar and the live state (follow, hold, search, avoid, stop). There's also a payload slider and an E-stop.
- **Click any part** for what it does, why it was chosen, what it connects to and whether it is bought, to change, or to add.

Open the file in a browser (it loads Three.js r128 from a CDN). To host it, enable GitHub Pages on this repo and open `/website/`.

## 50 kg cart: main parts

| Part | Status |
|---|---|
| Hoverboard hub motors + 36 V battery | Bought |
| Hoverboard mainboard + [EFeru FOC firmware](https://github.com/EFeru/hoverboard-firmware-hack-FOC) (flashed with ST-Link V2) | Change (instead of 2x 400 W BLDC controllers, kept as backup) |
| ESP32-S3 | Bought |
| MaUWB_AOA Gen2 anchor + tag (DW3000, distance + angle) | Bought |
| 360° 2D lidar | Bought |
| 60 V to 5 V buck converter | Bought |
| 2040 aluminium frame, plywood deck, handle, anchor mast | Add (not 3D printed: load-bearing) |
| 4 in polyurethane ball-bearing casters | Change (instead of 2 in cast iron) |
| XT90-S anti-spark connector | Change (instead of XT60) |
| 2x VL53L1X low front sensors, bumper with limit switches | Add |
| E-stop, 30 A DC breaker, key switch, 42 V charger | Add |
| Power bank for the tag | Change (instead of a loose 3.7 V LiPo) |

All of these are off-the-shelf parts. No custom chip or PCB design is needed for the prototype. The 3D printer is for sensor mounts, the electronics box and covers only.

## Build guides (`docs/`)

| File | What it covers |
|---|---|
| `Follow_Cart_50kg_Parts_Review_and_Alternatives.pdf` | Review of the 50 kg cart parts list, alternatives and why, safety parts, costs |
| `Follow_Me_Cart_Prototype_Build_Guide.pdf` | First full-size follow-me cart prototype (no 3D printer) |
| `Toy_Car_Follower_India_Budget_Build.pdf` | Toy-car scale prototype, India budget, Amazon.in links |
| `Toy_Car_Tag_Follower_Build_Guide.pdf` | Toy car following a printed AprilTag with an AI camera |
| `Toy_Car_UWB_Follower_Build_Guide.pdf` | Toy car following a UWB tag with 3 anchors |
| `Toy_Car_UWB_Follower_Minimum_Parts.pdf` | Minimum-parts version of the 3-anchor build |
| `Toy_Car_UWB_Follower_Complete_Guide.pdf` | Complete 3-anchor guide with an order-once list |
| `Toy_Car_UWB_AOA_Follower_Complete_Guide.pdf` | Version using one angle-of-arrival (AOA) UWB kit |

Prices in the guides are estimates from December 2026 and change often.

## PDF sources (`pdf-sources/`)

Each folder has `diagrams.py` (matplotlib, draws `img/*.png`) and a `make_pdf.py` or similar (reportlab) that builds the PDF next to the folder.

```
pip install reportlab matplotlib
cd pdf-sources/cart50 && python make_pdf.py
```

`cart50/make_pdf.py` reuses the styles in `toycar_uwb/make_pdf.py`, so keep the two folders side by side.

## Safety

A 50 kg moving cart can hurt people. Limit speed to walking pace (~1.2 m/s), fit the E-stop, breaker and bumper before the first powered test, and test empty, then 10, 25 and 50 kg in an open area.
