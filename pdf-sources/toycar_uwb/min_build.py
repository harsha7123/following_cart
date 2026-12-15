import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
import make_pdf as M
from make_pdf import *

M.OUT = os.path.join(HERE, "..", "Toy_Car_UWB_Follower_Minimum_Parts.pdf")


def box(ax, x, y, w, h, title, sub, ec, fc):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.15", ec=ec, fc=fc, lw=2))
    ax.text(x + w / 2, y + h * 0.64, title, ha="center", va="center", fontsize=12, weight="bold", color=ec)
    ax.text(x + w / 2, y + h * 0.3, sub, ha="center", va="center", fontsize=8.6, color="#333")


def arrow(ax, x1, y1, x2, y2, c, label=None, lx=0, ly=0, ls="-"):
    ax.annotate("", (x2, y2), (x1, y1), arrowprops=dict(arrowstyle="-|>", color=c, lw=2, ls=ls, mutation_scale=14))
    if label:
        ax.text((x1 + x2) / 2 + lx, (y1 + y2) / 2 + ly, label, fontsize=8.5, color=c, ha="center")


def diagram():
    fig, ax = plt.subplots(figsize=(13, 6.2))
    ax.set_xlim(0, 13); ax.set_ylim(0, 6.2); ax.axis("off")
    ax.text(0.1, 5.9, "Minimum system - one UWB board is also the brain", fontsize=17, weight="bold", color="#0f3d5e")
    box(ax, 0.2, 4.1, 2.6, 1.2, "Your UWB tag", "UWB board 4 + power bank", "#e08a1e", "#fff6e8")
    box(ax, 0.2, 1.7, 2.6, 1.2, "A2 (left front)", "UWB board 2", "#7e57c2", "#f3effb")
    box(ax, 0.2, 0.2, 2.6, 1.2, "A3 (rear)", "UWB board 3", "#7e57c2", "#f3effb")
    box(ax, 4.2, 1.2, 3.6, 3.4, "", "", "#1f8a70", "#f1f8f5")
    ax.text(6.0, 4.25, "A1 = MAIN", ha="center", fontsize=13, weight="bold", color="#1f8a70")
    for i, t in enumerate(["UWB board 1 (right front)", "measures its own range", "gets A2, A3 ranges by ESP-NOW",
                           "(x, y) -> bearing + distance", "follow / U-turn / stop logic", "drives motors"]):
        ax.text(6.0, 3.65 - i * 0.38, t, ha="center", fontsize=9, color="#333")
    box(ax, 9.2, 3.7, 1.8, 1.1, "TB6612FNG", "see pin table", "#2e7d4f", "#eef7f1")
    box(ax, 11.3, 3.7, 1.6, 1.1, "4x TT motors", "from chassis kit", "#0f3d5e", "#eef4f8")
    box(ax, 9.2, 2.0, 3.7, 1.1, "2x HC-SR04", "L: TRIG 13 / ECHO 35   R: TRIG 14 / ECHO 36", "#d84343", "#fdecec")
    box(ax, 9.2, 0.2, 1.8, 1.1, "2S LiPo 7.4 V", "switch + 5 A fuse", "#d84343", "#fdecec")
    box(ax, 11.3, 0.2, 1.6, 1.1, "XL4015 buck", "set to 5.1 V", "#6b7b8a", "#ffffff")
    for y in (4.1,):
        pass
    ax.plot([1.5, 1.5], [4.1, 2.9], ls=":", color="#7e57c2", lw=2.4)
    ax.plot([1.5, 4.2], [4.1, 3.6], ls=":", color="#7e57c2", lw=2.4)
    ax.text(2.9, 4.45, "UWB ranging", color="#7e57c2", fontsize=9)
    arrow(ax, 2.8, 2.3, 4.2, 2.3, "#7e57c2", "ESP-NOW", 0, 0.12)
    arrow(ax, 2.8, 0.8, 4.2, 1.6, "#7e57c2")
    arrow(ax, 7.8, 4.25, 9.2, 4.25, "#2e7d4f")
    arrow(ax, 11.0, 4.25, 11.3, 4.25, "#0f3d5e")
    arrow(ax, 9.2, 2.55, 7.8, 2.55, "#d84343")
    arrow(ax, 10.1, 1.3, 10.1, 2.0, "#d84343")
    ax.plot([10.1, 10.1], [3.1, 3.7], color="#d84343", lw=2)
    ax.text(10.0, 1.6, "7.4 V to\nTB6612 VM", ha="right", color="#d84343", fontsize=8.3)
    arrow(ax, 11.0, 0.75, 11.3, 0.75, "#d84343")
    arrow(ax, 12.1, 1.3, 7.8, 1.35, "#e08a1e")
    ax.text(4.3, 0.8, "5 V from buck to A1, A2, A3, sensors", color="#e08a1e", fontsize=8.5)
    ax.text(0.2, -0.2, "STBY of TB6612 tied to 3.3 V. HC-SR04 ECHO through 1k/2k dividers. Common GND. Check free pins on the Makerfabs pinout first.",
            fontsize=8.5, color="#333")
    os.makedirs(os.path.join(HERE, "img"), exist_ok=True)
    fig.savefig(os.path.join(HERE, "img", "min_system.png"), dpi=150, bbox_inches="tight")


FAB = "https://fabtolab.com/makerfabs-esp32uwb-esp32-uwb-ultra-wideband"
MUST = [
    ("<b>Makerfabs ESP32 UWB</b> (DW1000) board", "3 on the car (one is also the brain) + 1 as your tag", "4", "17,556<br/>(4,389 each)", a(FAB, "Fabtolab (India)")),
    ("<b>Robocraze 4WD robot car chassis kit</b>", "Body, 4 TT motors, wheels", "1", "729", dp("B077GNR6WQ")),
    ("<b>TB6612FNG</b> dual motor driver", "Drives left and right motors", "1", "219", dp("B07ZFB6MTZ")),
    ("HC-SR04 ultrasonic sensor", "Obstacles front-left and front-right", "2", "~200", srch("HC-SR04 ultrasonic sensor")),
    ("2S 7.4 V 2200 mAh LiPo battery", "Power for motors and boards", "1", "~1,000 - 1,500", srch("2S 7.4V 2200mAh lipo battery")),
    ("Electrobot B3 Pro LiPo charger", "Safe balance charging (do not skip)", "1", "499", dp("B0F67C28LD")),
    ("XL4015 5 A buck converter", "7.4 V -> 5.1 V for the 3 car boards + sensors", "1", "~130 - 360", dp("B08DXCW5NK")),
    ("Rocker switch + inline fuse holder + 5 A fuse", "On/off and protection", "1 set", "~150", srch("inline blade fuse holder 5A")),
    ("Jumper wires (M-F, M-M) + 1k and 2k resistors", "Wiring + ultrasonic echo dividers", "1 set", "~250", srch("jumper wires male female 40 pin")),
    ("Small USB power bank", "Powers the tag board in your pocket", "1", "~800", srch("small power bank 5000mAh")),
]
HAVE = [
    ("Micro-USB data cables (x2)", "Programming the boards"),
    ("30 cm wooden or steel ruler", "Cross-bar for the two front anchors"),
    ("Pens / dowels / old plastic bottles + zip ties, rubber bands, double-sided tape", "Anchor posts ~15 - 17 cm high (instead of standoffs)"),
    ("Hot glue gun, screwdriver, soldering iron, multimeter", "Assembly and setting the buck to 5.1 V"),
    ("Laptop with Arduino IDE", "Programming"),
]
REMOVED = [
    ["ESP32-S3 main board", "879", "A1 UWB board already has an ESP32 - it runs the follow logic too."],
    ["2x VL53L1X laser sensors", "1,825", "2x HC-SR04 do the job at short range (weaker on soft fabric and at angles)."],
    ["2x LM393 wheel encoders", "~150", "Drive without speed feedback; add a left/right trim value in code."],
    ["Standoff kit, aluminium bar, tray", "~700", "Use household items (ruler, pens, a box)."],
]


def build():
    diagram()
    doc = SimpleDocTemplate(M.OUT, pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm, topMargin=12 * mm, bottomMargin=16 * mm,
                            title="Toy-Car UWB Follower - minimum parts")
    FW = A4[0] - 36 * mm
    s = [Paragraph("Toy-Car UWB Follower<br/>Minimum Parts Build", H1), Spacer(1, 2 * mm),
         Paragraph("The smallest set of parts that still follows only your tag, forward and through U-turns, with obstacle stop. "
                   "Total about <b>" + R + " 21,500 - 22,500 (~US$250)</b> including the tag. Already have a DW1000 tag and a power bank? "
                   "Subtract about " + R + " 5,200 -> <b>~" + R + " 16,300 - 17,100</b>. Prices seen 7 Dec 2026.", TAG)]
    s.append(Paragraph("1. Must buy", H2))
    s.append(table([["Part", "Why", "Qty", "Approx. " + R, "Link"]] + [list(r) for r in MUST], [52 * mm, 56 * mm, 11 * mm, 24 * mm, 31 * mm]))
    s.append(Spacer(1, 2 * mm))
    s.append(table([["Total", "Approx. " + R, "Notes"],
                    ["<b>Everything incl. tag</b>", "<b>~21,500 - 22,500</b>", "~US$245 - 255"],
                    ["If you already have a DW1000 tag + power bank", "<b>~16,300 - 17,100</b>", "~US$190"]],
                   [62 * mm, 40 * mm, 72 * mm]))
    s.append(Paragraph("2. Use what you already have (no cost)", H2))
    s.append(table([["Item", "Used for"]] + [list(r) for r in HAVE], [90 * mm, 84 * mm]))
    s.append(Paragraph("3. Removed from the full guide (saves ~" + R + " 3,500)", H2))
    s.append(table([["Removed", R, "Why it is OK"]] + REMOVED, [52 * mm, 18 * mm, 104 * mm]))
    s.append(Paragraph("<b>Do not cut further:</b> 3 UWB boards on the car is the minimum for knowing if you are in front or behind. "
                       "With only 2 the car cannot tell front from back and must search after a U-turn (saves " + R + " 4,389, but worse). "
                       "Do not skip the LiPo charger or the fuse. Your tag must be a DW1000 board - AirTag, SmartTag or phone UWB will not work.", WARN))
    s.append(PageBreak())

    s.append(Paragraph("4. Wiring (minimum)", PT))
    s.append(img("min_system.png", FW * 0.85))
    s.append(table([["From", "To A1 (main UWB board) pin", "Notes"],
                    ["TB6612: PWMA, AIN1, AIN2", "25, 26, 32", "Left 2 motors in parallel"],
                    ["TB6612: PWMB, BIN1, BIN2", "33, 16, 17", "Right 2 motors in parallel"],
                    ["TB6612: STBY / VCC / VM / GND", "3.3 V / 3.3 V / battery 7.4 V after fuse / GND", "STBY tied high saves a pin"],
                    ["HC-SR04 left: TRIG / ECHO", "13 / 35", "ECHO through 1k + 2k divider (5 V -> 3.3 V)"],
                    ["HC-SR04 right: TRIG / ECHO", "14 / 36", "Same divider"],
                    ["A1, A2, A3 power", "5V / VIN pin from the 5.1 V buck", "Set the buck with a multimeter first"],
                    ["Tag (board 4)", "USB power bank", "Carried by you"]],
                   [52 * mm, 64 * mm, 58 * mm]))
    s.append(Paragraph("The DW1000 chip uses some of the ESP32's pins (SPI 18, 19, 23 and its CS/RST/IRQ pins). Check the board pinout in the "
                       "Makerfabs repo and move any of the pins above if they clash. Avoid boot pins 0, 2, 5, 12, 15. GPIO 34 - 39 are input-only "
                       "(fine for ECHO).", B))
    s.append(Paragraph("5. Software changes from the full guide", H2))
    s += bl(["<b>A1 does everything:</b> it runs the UWB TAG sketch (to measure its own range), receives A2/A3 ranges by ESP-NOW, "
             "calculates bearing and distance, and drives the motors with the same follow logic.",
             "A2 and A3 run the TAG sketch too and only send 'A2,1.234' by ESP-NOW. Your tag runs the ANCHOR sketch (role reversal).",
             "Keep the loop non-blocking: call the DW1000 loop function often, read one ultrasonic per cycle with a 20 ms timeout, "
             "and use the ESP32's hardware PWM (LEDC) for the motors.",
             "No encoders: add LEFT_TRIM / RIGHT_TRIM numbers and adjust until the car drives straight.",
             "Repos: " + a("https://github.com/Makerfabs/Makerfabs-ESP32-UWB", "Makerfabs-ESP32-UWB") + ", " +
             a("https://github.com/jremington/UWB-Indoor-Localization_Arduino", "jremington/UWB-Indoor-Localization_Arduino") + ", " +
             a("https://github.com/thotro/arduino-dw1000", "thotro/arduino-dw1000") + "."])
    s.append(Paragraph("6. Order of work", H2))
    s += nl(["Order the 4 UWB boards first - they come from a distributor and may take longest.",
             "Build the chassis, wire battery, fuse, switch, buck (5.1 V) and TB6612; test the motors from A1.",
             "UWB: one tag + one anchor range test; calibrate antenna delay at 1 m on all 4 boards.",
             "Add A2, A3 + ESP-NOW + time slots; print bearing and distance while you walk around the car.",
             "Turn on FOLLOW / HOLD / TURN, then the ultrasonic stop and avoid.",
             "Upgrade later only if needed: VL53L1X sensors, wheel encoders, a separate ESP32-S3."])
    s.append(Paragraph("<b>LiPo safety:</b> charge only with the balance charger, never unattended; stop using a swollen battery; "
                       "never run below 3.3 V per cell; fuse right at the battery positive lead.", WARN))
    doc.build(s, onFirstPage=footer, onLaterPages=footer)
    print("wrote", os.path.abspath(M.OUT))


if __name__ == "__main__":
    build()
