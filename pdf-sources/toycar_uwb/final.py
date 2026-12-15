import make_pdf as M
from make_pdf import *
from content import CODE_TXT, FAB

M.OUT = os.path.join(HERE, "..", "Toy_Car_UWB_Follower_Complete_Guide.pdf")

# (part, why, qty, approx Rs, link)
GROUPS = [
    ("A. Electronics", [
        ("<b>Makerfabs ESP32 UWB</b> (DW1000) board", "3 anchors on the car + 1 as your tag", "4", "17,556", a(FAB, "Fabtolab (India)")),
        ("<b>ESP32-S3 N16R8</b> dev board (ROBODUINO)", "Main brain: position maths, follow logic, motors, safety", "1", "879", dp("B0H6N9FT62")),
        ("<b>TB6612FNG</b> dual motor driver", "Drives the motors (1 + 1 spare)", "2", "438", dp("B07ZFB6MTZ")),
        ("<b>VL53L1X</b> laser distance sensor, 2-pack (FlyRobo)", "Obstacles front-left / front-right, up to 4 m", "1 pack", "1,825", dp("B0DDPHNW5Q")),
        ("HC-SR04 ultrasonic sensor", "Front-centre: glass and low objects (1 + 1 spare)", "2", "~200", srch("HC-SR04 ultrasonic sensor")),
        ("LM393 IR slot speed sensor", "Wheel speed, so it drives straight", "2", "~150", srch("LM393 speed sensor module encoder")),
    ]),
    ("B. Body and mounting", [
        ("<b>Robocraze 4WD robot car chassis kit</b>", "Plates, 4 TT motors, wheels, encoder discs", "1", "729", dp("B077GNR6WQ")),
        ("M3 brass/nylon standoff kit", "Anchor posts (~17 cm) + board mounting", "1", "~300", srch("M3 brass standoff kit")),
        ("40 cm aluminium flat bar", "Front cross-bar for anchors A1 and A2", "1", "~200", srch("aluminium flat bar 40cm")),
        ("Small plastic tray / box", "The 'cart' on top", "1", "~200", srch("small plastic storage box organizer")),
    ]),
    ("C. Power and safety", [
        ("2S 7.4 V 2200 mAh LiPo battery", "~1 - 1.5 h of driving", "1", "~1,000 - 1,500", srch("2S 7.4V 2200mAh lipo battery")),
        ("Electrobot B3 Pro LiPo charger", "Safe balance charging", "1", "499", dp("B0F67C28LD")),
        ("XL4015 5 A buck converter (Robocraze)", "7.4 V -> 5.1 V for all logic boards", "1", "~130 - 360", dp("B08DXCW5NK")),
        ("Rocker switch + inline fuse holder + 5 A fuses", "On/off and short-circuit protection", "1 set", "~150", srch("inline blade fuse holder 5A")),
        ("XT60 connector pairs", "Plug the battery in/out safely", "2 pairs", "~150", srch("XT60 connector male female pair")),
        ("LiPo voltage checker / low-voltage buzzer", "Never over-discharge the battery", "1", "~150", srch("lipo battery voltage checker buzzer")),
        ("LiPo safe (fire-resistant) bag", "Charging and storage", "1", "~300", srch("lipo safe bag")),
        ("Small USB power bank (5,000 mAh)", "Powers your tag board in your pocket", "1", "~800", srch("small power bank 5000mAh")),
    ]),
    ("D. Wiring and consumables", [
        ("Jumper wires 40-pin (M-F, M-M, F-F)", "Connections", "1 set", "~250", srch("jumper wires male female 40 pin")),
        ("Perfboard / zero PCB pack", "Mount the ESP32-S3 and dividers", "1", "~100", srch("perfboard zero pcb pack")),
        ("Resistor kit (1k, 2k, 47k, 100k)", "Ultrasonic echo + battery-sense dividers", "1", "~150", srch("resistor kit 1k 2k")),
        ("470 uF 25 V capacitors", "Stop ESP32 resets when motors start", "1 pack", "~100", srch("470uF 25V capacitor")),
        ("Heat-shrink tubing kit", "Insulate soldered joints", "1", "~150", srch("heat shrink tube kit")),
        ("Zip ties, double-sided foam tape, Velcro strap", "Fix boards, battery, sensors", "1 set", "~250", srch("double sided foam tape")),
        ("USB data cables (micro-USB x3, USB-C x1)", "Programming the 5 boards", "4", "~300", srch("micro usb data cable pack")),
    ]),
    ("E. Tools (skip what you already have)", [
        ("Soldering iron kit with stand + solder", "Headers, wires, encoder sensors", "1", "~600", srch("soldering iron kit")),
        ("Digital multimeter", "Set buck to 5.1 V, check wiring", "1", "~500", srch("digital multimeter")),
        ("Precision screwdriver set", "Chassis assembly", "1", "~300", srch("precision screwdriver set")),
        ("Hot glue gun + sticks", "Fix sensors and posts", "1", "~300", srch("hot glue gun")),
        ("Wire stripper / cutter", "Wiring", "1", "~250", srch("wire stripper cutter")),
    ]),
]


def build():
    doc = SimpleDocTemplate(M.OUT, pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm, topMargin=14 * mm, bottomMargin=17 * mm,
                            title="Toy-Car UWB Follower - complete guide")
    FW = A4[0] - 36 * mm
    s = [Paragraph("Toy-Car UWB Follower<br/>Complete Guide: Architecture, Plan and Order List", H1), Spacer(1, 2 * mm),
         Paragraph("A small toy-car robot that follows <b>only the person carrying its UWB radio tag</b> - forward, around turns and back "
                   "the other way (U-turn) - and avoids obstacles. This guide has everything in one place so you can <b>order once</b>: "
                   "architecture, how it works, the build plan, every product with links, wiring, software and testing. "
                   "Total about <b>" + R + " 27,300 (~US$310)</b> for all parts, or <b>~" + R + " 29,300 (~US$330)</b> including tools - "
                   "under the US$500 budget. Prices seen 7 Dec 2026.", TAG)]
    s.append(Paragraph("Contents", H2))
    s += nl(["Architecture", "How it works", "Complete order list (order once)", "Wiring and assembly",
             "Software and GitHub repos", "Build plan and testing", "Problems, fixes and next steps"])
    s.append(Paragraph("The car", H2))
    s.append(img("car.png", FW))
    s.append(PageBreak())

    # 1 architecture
    s.append(Paragraph("1. Architecture", PT))
    s.append(img("system.png", FW))
    s.append(table([["Layer", "Parts", "Job", "Talks to"],
                    ["Person", "UWB board 4 + power bank", "Answers range requests (runs ANCHOR sketch)", "A1, A2, A3 by UWB radio"],
                    ["Sensing - position", "A1, A2, A3 UWB boards on the car", "Each measures its distance to the tag, 10 - 20 times/s", "ESP32-S3 by ESP-NOW"],
                    ["Sensing - obstacles", "2x VL53L1X + HC-SR04", "Distance to things in front (left, right, centre)", "ESP32-S3 by I2C / GPIO"],
                    ["Sensing - motion", "2x LM393 encoders", "Wheel speed", "ESP32-S3 GPIO"],
                    ["Compute", "ESP32-S3", "Trilateration, filtering, follow state machine, safety, wheel speed PI loop", "Everything"],
                    ["Actuation", "TB6612FNG + 4 TT motors", "Left/right wheel drive (skid steering)", "ESP32-S3 PWM"],
                    ["Power", "2S LiPo, fuse, switch, XL4015", "7.4 V to motors, 5.1 V to logic", "All"],
                    ["Safety", "Button, battery sense, watchdog", "Stop on button, low battery, lost tag, very close obstacle", "ESP32-S3"]],
                   [28 * mm, 42 * mm, 64 * mm, 40 * mm]))
    s.append(Paragraph("Data flow, 20 times a second: <b>UWB ranges</b> -> filter -> <b>(x, y) of the tag</b> -> bearing + distance -> "
                       "<b>state machine</b> (+ obstacle check) -> target speed and turn -> <b>wheel PI loop</b> -> motor PWM.", B))
    s.append(PageBreak())

    # 2 how it works
    s.append(Paragraph("2. How it works", PT))
    s.append(img("geometry.png", FW))
    s += bl(["<b>Ranging:</b> UWB radios time a short radio pulse between two boards (two-way ranging), giving distance to about 10 cm. "
             "Anchors A1, A2, A3 each give a distance r1, r2, r3 to your tag.",
             "<b>Position:</b> least-squares trilateration turns r1, r2, r3 into your (x, y) relative to the car (x forward, y left). "
             "<b>bearing = atan2(y, x)</b>, <b>distance = sqrt(x*x + y*y)</b>.",
             "<b>Why 3 anchors:</b> with 2, a point in front and its mirror behind look the same. A3 at the rear tells them apart, so the car "
             "knows at once you walked behind it and turns the short way - no searching.",
             "<b>Only you:</b> it only ranges with your tag's address, so other people are ignored.",
             "<b>Noise:</b> with a ~36 cm baseline, expect about +-15 deg of bearing noise at 2 m; a median filter and smoothing handle it."])
    s.append(img("logic.png", FW))
    s.append(Paragraph("<b>Important:</b> AirTag, SmartTag and phone UWB will <b>not</b> work - they use closed protocols. The tag must be a "
                       "<b>DW1000</b> board like the car's (DW1000 and DW3000 cannot talk to each other). This list includes one.", WARN))
    s.append(PageBreak())

    # 3 order list
    s.append(Paragraph("3. Complete order list (order once)", PT))
    s.append(Paragraph("Everything for one working prototype, with spares of the cheap parts that most often fail. Amazon.in prices change daily; "
                       "where one reliable listing was not found the link opens an Amazon.in search - pick a well-rated, fast-delivery item. "
                       "The UWB boards come from Fabtolab (Indian distributor) because Amazon.in UWB listings are ~" + R + " 8,600 - 14,400 or out of stock. "
                       "<b>Order the UWB boards first</b> - they may take longest.", TAG))
    for title, items in GROUPS:
        s.append(Paragraph(title, H2))
        s.append(table([["Part", "Why", "Qty", "Approx. " + R, "Link"]] + [list(r) for r in items],
                       [52 * mm, 56 * mm, 13 * mm, 22 * mm, 31 * mm]))
    s.append(Spacer(1, 3 * mm))
    s.append(table([["Group", "Approx. " + R],
                    ["A. Electronics", "~21,050"], ["B. Body and mounting", "~1,430"], ["C. Power and safety", "~3,550"],
                    ["D. Wiring and consumables", "~1,300"], ["<b>All parts (A - D)</b>", "<b>~27,300 (~US$310)</b>"],
                    ["E. Tools, if you have none", "~1,950"], ["<b>Everything (A - E)</b>", "<b>~29,300 (~US$330)</b>"]],
                   [90 * mm, 84 * mm]))
    s.append(Paragraph("Totals can move by about +-" + R + " 1,000 with battery and buck prices. Optional later upgrade: "
                       "4x JGB37-520 encoder motors (~" + R + " 7,000) if the TT motors struggle on carpet or with a load.", SM))
    s.append(PageBreak())

    # 4 wiring + assembly
    s.append(Paragraph("4. Wiring and assembly", PT))
    s.append(table([["From", "To ESP32-S3 pin", "Notes"],
                    ["TB6612: PWMA, AIN1, AIN2 / PWMB, BIN1, BIN2, STBY", "4, 5, 6 / 7, 15, 16, 17", "Left 2 motors in parallel on A, right 2 on B"],
                    ["TB6612: VM / VCC / GND", "Battery 7.4 V (after fuse) / 3.3 V / GND", "470 uF capacitor across VM - GND"],
                    ["3 anchor boards (A1, A2, A3)", "Wireless: ESP-NOW", "Each sends e.g. 'A1,1.234' (metres). Power from 5.1 V buck on 5V/VIN pin."],
                    ["2x VL53L1X: SDA, SCL, XSHUT", "8, 9, XSHUT 38 / 39", "Start one at a time and give the second a new I2C address"],
                    ["HC-SR04 TRIG / ECHO", "13 / 14", "ECHO through a 1k + 2k divider (5 V -> 3.3 V)"],
                    ["LM393 speed sensors (left, right)", "18, 10", "Powered from 3.3 V"],
                    ["Button (start / stop)", "42 to GND", "Internal pull-up"],
                    ["Battery sense (100k / 47k divider)", "1 (ADC)", "Stop + beep below 6.8 V"]],
                   [62 * mm, 42 * mm, 70 * mm]))
    s.append(Paragraph("Set the XL4015 to 5.1 V with the multimeter before connecting anything. Avoid GPIO 35-37 (PSRAM on N16R8) and boot pins 0, 3, 45, 46. "
                       "Common GND for everything.", B))
    s += nl(["Build the 4WD kit as its manual shows; fit encoder discs on the two rear motors and the LM393 sensors around them.",
             "Lower plate: battery (Velcro strap) with XT60 lead, switch + fuse right at battery positive, TB6612 and XL4015 on foam tape.",
             "Upper plate: ESP32-S3 on perfboard in the middle (with the dividers), cargo tray on top.",
             "Front cross-bar: drill two holes near the ends of the 40 cm bar (~36 cm apart), bolt it across the front.",
             "Anchor posts: M3 standoffs ~17 cm high at each bar end (A1 right, A2 left) and at the rear centre (A3). UWB boards on top, antenna up, "
             "all the <b>same height</b>, 3+ cm above metal.",
             "Front bumper: VL53L1X angled ~20 deg left and right, HC-SR04 in the middle, ~5 cm high.",
             "Measure the real anchor positions (x, y from car centre) with a ruler for the code.",
             "Label every wire, check voltages with the multimeter, then plug in the boards."])
    s.append(Paragraph("<b>LiPo safety:</b> charge only with the balance charger inside the LiPo bag, never unattended; stop using a swollen battery; "
                       "keep the voltage checker plugged in and never run below 3.3 V per cell.", WARN))
    s.append(PageBreak())

    # 5 software
    s.append(Paragraph("5. Software and GitHub repos", PT))
    s += bl(["Arduino IDE (or PlatformIO) with the ESP32 board package. Install the DW1000 library from the Makerfabs repo and the Pololu VL53L1X library.",
             "<b>Role reversal:</b> in the DW1000Ranging examples the board running the TAG sketch reports distances. So <b>your</b> board runs the "
             "ANCHOR sketch and the 3 car boards run the TAG sketch - each car board then knows its own distance to you.",
             "<b>Time slots:</b> give A1, A2, A3 separate slots (e.g. 0 / 30 / 60 ms in a 90 ms cycle, synced by ESP-NOW from the S3). "
             "This is the hardest part - allow 3 - 4 days.",
             "<b>Antenna delay:</b> calibrate each board at exactly 1.00 m, check at 3 m.",
             "The ESP32-S3 runs the logic below."])
    s.append(Preformatted(CODE_TXT, CODE))
    s.append(table([["Repository", "Use", "Status (checked 7 Dec 2026)"],
                    [a("https://github.com/Makerfabs/Makerfabs-ESP32-UWB", "Makerfabs/Makerfabs-ESP32-UWB"), "Board docs, pinout, DW1000 library, anchor/tag examples", "~290 stars; last update 2023"],
                    [a("https://github.com/thotro/arduino-dw1000", "thotro/arduino-dw1000"), "Original DW1000 library + DW1000Ranging", "~575 stars; reference"],
                    [a("https://github.com/jremington/UWB-Indoor-Localization_Arduino", "jremington/UWB-Indoor-Localization_Arduino"), "Multi-anchor ranging, antenna-delay calibration, trilateration", "~265 stars; updated Jan 2026"],
                    [a("https://github.com/F-Army/arduino-dw1000-ng", "F-Army/arduino-dw1000-ng"), "Alternative DW1000 library", "~130 stars"],
                    [a("https://github.com/pololu/vl53l1x-arduino", "pololu/vl53l1x-arduino"), "VL53L1X library (works on ESP32)", "~185 stars"]],
                   [62 * mm, 74 * mm, 38 * mm]))
    s.append(PageBreak())

    # 6 plan
    s.append(Paragraph("6. Build plan and testing (about 3 weeks)", PT))
    s.append(table([["When", "Work", "Done when..."],
                    ["Day 0", "Place ALL orders from section 3 (UWB boards first).", "Everything ordered once."],
                    ["Week 1, days 1 - 3", "Build chassis; wire power, TB6612, encoders; motor test sketch.", "Drives forward, back, spins; both sides same speed."],
                    ["Week 1, days 4 - 5", "UWB: one anchor + one tag range example; antenna-delay calibration of all 4 boards.", "Each pair within +-10 cm at 1 m and 3 m."],
                    ["Week 2, days 6 - 8", "Role reversal, 3 car boards with time slots, ESP-NOW to S3, trilateration.", "S3 prints bearing within ~15 deg and distance within ~15 cm, front AND behind."],
                    ["Week 2, days 9 - 10", "FOLLOW + HOLD + TURN states.", "Follows at ~1 m, stops when you stop, turns when you walk behind."],
                    ["Week 2, days 11 - 13", "Obstacle sensors, avoidance, safety stops.", "Goes around a box; stops for a foot; stops if the tag is switched off."],
                    ["Week 3", "Tuning, battery-life test, demo videos, notes for version 2.", "10 minutes following with the tag in a pocket, 3 U-turns, no touching."]],
                   [30 * mm, 76 * mm, 68 * mm]))
    s.append(Paragraph("Test checklist", H2))
    s += bl(["Buck output 5.1 V before connecting boards; fuse in place; no hot parts after 5 minutes.",
             "Each anchor's range correct at 1 m and 3 m; all 3 arrive at the S3 at least 10 times/s.",
             "Bearing correct at 0, 90, 180 and 270 deg around the car at 1.5 m.",
             "Stops: button, tag off (within 0.5 s), obstacle < 15 cm, battery < 6.8 V.",
             "A second person without the tag walking past does not change its path."])
    s.append(Paragraph("7. Problems, fixes and next steps", PT))
    s.append(table([["Problem", "Fix"],
                    ["Distances off by 20 - 50 cm", "Antenna delay not calibrated - redo at exactly 1 m for each board."],
                    ["Ranges drop out / only one anchor works", "Collisions - add time slots, slow polling, same channel and mode on all boards."],
                    ["Bearing jumps around", "Median filter + smoothing; reject jumps > 0.5 m; widen the anchor triangle; same anchor height."],
                    ["Wrong at certain angles", "Your body blocks the signal - carry the tag on a shoulder strap or bag, not a back pocket."],
                    ["Car turns the wrong way", "Check the anchor coordinates and the sign of y (left = +)."],
                    ["ESP32 resets when motors start", "Separate wires battery->TB6612 and battery->buck; 470 uF capacitor at buck input and VM."]],
                   [52 * mm, 122 * mm]))
    s.append(Paragraph("From prototype to product", H2))
    s += bl(["Version 2: one custom PCB with bare UWB modules, ESP32-S3, motor driver and power.",
             "Tag as a small badge with its own battery and a pair button.",
             "Smoother bearing with a 4th anchor or angle-of-arrival UWB (DW3000).",
             "Stronger geared motors and a moulded body for real loads."])
    s.append(Spacer(1, 2 * mm))
    s.append(Paragraph("Sources: Fabtolab and Amazon.in product and search pages listed above (seen 7 Dec 2026); Makerfabs ESP32 UWB docs; "
                       "thotro arduino-dw1000; jremington UWB-Indoor-Localization_Arduino; Pololu VL53L1X library.", SM))
    doc.build(s, onFirstPage=footer, onLaterPages=footer)
    print("wrote", os.path.abspath(M.OUT))


if __name__ == "__main__":
    build()
