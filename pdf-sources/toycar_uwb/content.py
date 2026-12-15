from make_pdf import *

FAB = "https://fabtolab.com/makerfabs-esp32uwb-esp32-uwb-ultra-wideband"
SHOP = [
    ("<b>Makerfabs ESP32 UWB</b> (DW1000) board - the 3 car anchors", "Measures the distance from the car to your tag (~10 cm accuracy)", "3", "13,167<br/>(4,389 each)", a(FAB, "Fabtolab (India)")),
    ("<b>ESP32-S3 N16R8</b> dev board (ROBODUINO)", "Main brain: position maths, follow logic, motors, safety", "1", "879", dp("B0H6N9FT62")),
    ("<b>Robocraze 4WD robot car chassis kit</b>", "The toy-car body: plates, 4 TT motors, wheels, encoder discs", "1", "729", dp("B077GNR6WQ")),
    ("<b>TB6612FNG</b> dual motor driver", "Drives left and right motors", "1", "219", dp("B07ZFB6MTZ")),
    ("LM393 IR slot speed sensor", "Wheel speed, so it drives straight", "2", "~150", srch("LM393 speed sensor module encoder")),
    ("<b>VL53L1X</b> laser distance sensor, 2-pack (FlyRobo)", "Obstacles front-left / front-right, up to 4 m", "1 pack", "1,825", dp("B0DDPHNW5Q")),
    ("HC-SR04 ultrasonic sensor", "Front-centre: glass and low objects", "1", "~100", srch("HC-SR04 ultrasonic sensor")),
    ("2S 7.4 V 2200 mAh LiPo battery", "~1 - 1.5 h of driving", "1", "~1,000 - 1,500", srch("2S 7.4V 2200mAh lipo battery")),
    ("Electrobot B3 Pro LiPo charger", "Safe balance charging", "1", "499", dp("B0F67C28LD")),
    ("XL4015 5 A buck converter (Robocraze)", "7.4 V -> 5.1 V for ESP32-S3, 3 anchors, sensors", "1", "~130 - 360", dp("B08DXCW5NK")),
    ("Rocker switch + inline fuse holder + 5 A fuse", "Power switch and protection", "1 set", "~150", srch("inline blade fuse holder 5A")),
    ("M3 brass/nylon standoff kit", "Anchor posts (~17 cm) + board mounting, no 3D printing", "1", "~300", srch("M3 brass standoff kit")),
    ("40 cm aluminium flat bar (or a 30 cm wooden scale)", "Cross-bar that holds A1 and A2 wide apart at the front", "1", "~200", srch("aluminium flat bar 40cm")),
    ("Jumper wires, small perfboard, JST/XT60 connectors", "Wiring", "1 set", "~400", srch("jumper wires male female 40 pin")),
    ("Resistor kit (1k, 2k, 100k, 47k)", "Ultrasonic echo + battery-sense dividers", "1", "~150", srch("resistor kit 1k 2k")),
    ("Small plastic tray / pencil box", "The 'cart' on top", "1", "~200", srch("small plastic storage box organizer")),
    ("USB cables (micro-USB + USB-C, data)", "Programming the 4 boards", "3 - 4", "~300", srch("micro usb data cable pack")),
]

CODE_TXT = """anchors (metres, car centre = 0,0; x forward, y left) - measure your own:
  A1 = ( 0.12, -0.18)   A2 = ( 0.12, 0.18)   A3 = (-0.10, 0.00)

on every new range:  r[i] = median of last 5 ; reject if it jumped > 0.5 m

every 50 ms:
  if button or battery low or any obstacle sensor < 150 mm or no range for 0.5 s:
      stop(); state = STOP ; continue
  # least squares: subtract the A3 circle equation from A1 and A2 -> 2 linear equations
  for i in (1, 2):
      a_i = 2*(Ai.x - A3.x);  b_i = 2*(Ai.y - A3.y)
      c_i = r3^2 - ri^2 + Ai.x^2 - A3.x^2 + Ai.y^2 - A3.y^2
  solve [a1 b1; a2 b2] * [x y] = [c1 c2]
  x, y      = smooth(x, y, alpha = 0.3)
  bearing   = atan2(y, x)            # 0 = straight ahead, + = left, 180 = behind
  dist      = sqrt(x*x + y*y)
  if   abs(bearing) > 35 deg:  v = 0;  w = sign(bearing) * TURN      # TURN (U-turn)
  elif dist < 0.8:             v = 0;  w = 1.5 * bearing             # HOLD
  else:                        v = clamp(0.6*(dist - 1.0), 0, VMAX)  # FOLLOW, VMAX ~0.5 m/s
                               w = 1.5 * bearing
  if v > 0 and front obstacle < 350 mm:                              # avoidance
      w = (tofL > tofR) ? +TURN : -TURN ;  v = 0.15
  drive(v, w)                 # wheel-speed PI loop uses the LM393 encoders"""


def build():
    doc = SimpleDocTemplate(OUT, pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm, topMargin=16 * mm, bottomMargin=18 * mm,
                            title="Toy-Car UWB Follower - prototype build guide")
    FW = A4[0] - 36 * mm
    s = [Paragraph("Toy-Car UWB Follower<br/>Prototype Build Guide", H1), Spacer(1, 2 * mm),
         Paragraph("A small toy-car robot that follows <b>only the person carrying its UWB radio tag</b> - forward, around turns and "
                   "back the other way (U-turn). The tag can be in a pocket or bag: UWB works in the dark, in sunlight and in crowds, "
                   "with no camera. No 3D printer needed. Total about " + R + " 20,800 (~US$235) if you already have a "
                   "DW1000 tag, or about " + R + " 26,000 (~US$295) if you buy one - well under the US$500 budget.", TAG)]
    s.append(Paragraph("The car", H2))
    s.append(img("car.png", FW))
    s.append(Paragraph("Why UWB is the best following method", H2))
    s.append(table([["Method", "Only follows the tag holder?", "Works if tag is hidden / dark?", "Knows if you are behind (U-turn)?", "Verdict"],
                    ["<b>UWB tag + 3 anchors on car</b>", "Yes - unique tag ID", "Yes", "Yes - direct, no searching", "<b>Best - used in this guide</b>"],
                    ["UWB tag + 2 anchors", "Yes", "Yes", "No - front/back mirror ambiguity", "Cheaper but must guess at U-turns"],
                    ["Camera + printed AprilTag", "Yes", "No - needs line of sight + light", "No - must search", "Good low-cost demo"],
                    ["Bluetooth RSSI", "Yes", "Yes", "No", "Too noisy to steer"]],
                   [38 * mm, 32 * mm, 32 * mm, 36 * mm, 36 * mm]))
    s.append(Paragraph("<b>What makes it possible:</b> Ultra-Wideband (UWB) radios time how long a short radio pulse takes to travel between two "
                       "boards (two-way ranging). Timing to a fraction of a nanosecond gives distance to about 10 cm. Three anchors on the car each "
                       "measure their distance to your tag; from three distances the car calculates where you are around it.", B))
    s.append(Paragraph("<b>Important:</b> phone and consumer tags (Apple AirTag, Samsung SmartTag, phone UWB) will <b>not</b> work with DIY anchors - "
                       "they use closed protocols. Your tag must be a <b>DW1000</b> board running compatible firmware. DW1000 and the newer DW3000 "
                       "chips cannot talk to each other, so all 4 boards must use the same chip.", WARN))
    s.append(PageBreak())

    s.append(Paragraph("1. How it finds you - including behind it", PT))
    s.append(img("geometry.png", FW))
    s += bl(["<b>Ranging:</b> anchors A1, A2, A3 each give a distance r1, r2, r3 to your tag, about 10 - 20 times a second.",
             "<b>Position:</b> least-squares trilateration turns r1, r2, r3 into your (x, y) relative to the car centre "
             "(x = forward, y = left). Then <b>bearing = atan2(y, x)</b> and <b>distance = sqrt(x*x + y*y)</b>.",
             "<b>Why 3 anchors:</b> with only 2, a point in front and its mirror point behind give the same distances. A3 at the rear breaks the "
             "tie, so the car knows at once that you went behind it and turns the short way.",
             "<b>Forward:</b> keep ~1.0 m from you, steer to bearing 0.",
             "<b>U-turn:</b> you walk back past the car -> bearing grows past 35 deg -> the car turns in place toward you, then follows again.",
             "<b>Noise:</b> with a ~36 cm baseline, 10 cm range noise becomes roughly +-15 deg of bearing noise at 2 m. "
             "Use a median filter + smoothing and make the anchor triangle as wide as the car allows."])
    s.append(img("logic.png", FW))
    s.append(PageBreak())

    s.append(Paragraph("2. Shopping list", PT))
    s.append(Paragraph("Prices seen on 7 Dec 2026; they change daily. UWB boards on Amazon.in are currently expensive (~" + R + " 8,600 - 14,400) "
                       "or out of stock, so the Makerfabs board is from Fabtolab, an Indian distributor. Where one reliable Amazon listing was not "
                       "found, the link opens an Amazon.in search - pick a well-rated item. Links are clickable.", TAG))
    rows = [["Part", "Why you need it", "Qty", "Approx. " + R, "Link"]] + [list(r) for r in SHOP]
    s.append(table(rows, [52 * mm, 56 * mm, 11 * mm, 24 * mm, 31 * mm]))
    s.append(Spacer(1, 3 * mm))
    s.append(table([["Total", "Approx. " + R, "Notes"],
                    ["<b>With your own DW1000 tag</b>", "<b>~20,800</b>", "About US$235"],
                    ["<b>Buying the tag too</b>", "<b>~26,000</b>", "+1 Makerfabs ESP32 UWB (" + R + " 4,389) + small USB power bank (~" + R + " 800) as the tag; about US$295"],
                    ["Stronger motors (optional)", "+ ~7,000", "4x JGB37-520 encoder motors if the TT motors struggle on carpet or with a load"]],
                   [40 * mm, 32 * mm, 102 * mm]))
    s.append(Paragraph("Tools: small screwdriver set, soldering iron, wire stripper, multimeter, drill (for the cross-bar), double-sided foam tape, zip ties, hot glue gun.", B))
    s.append(PageBreak())

    s.append(Paragraph("3. Wiring", PT))
    s.append(img("system.png", FW * 0.86))
    s.append(table([["From", "To ESP32-S3 pin", "Notes"],
                    ["TB6612: PWMA, AIN1, AIN2 / PWMB, BIN1, BIN2, STBY", "4, 5, 6 / 7, 15, 16, 17", "Left 2 motors in parallel on A, right 2 on B"],
                    ["TB6612: VM / VCC / GND", "Battery 7.4 V (after fuse) / 3.3 V / GND", ""],
                    ["3 anchor boards (A1, A2, A3)", "Wireless: ESP-NOW", "Each sends e.g. 'A1,1.234' (metres) after every range. Power from the 5 V buck on the 5V/VIN pin. "
                     "Option: wire their TX pins to S3 RX pins instead (UART)."],
                    ["2x VL53L1X: SDA, SCL, XSHUT", "8, 9, XSHUT 38 / 39", "Start one at a time and give the second a new I2C address"],
                    ["HC-SR04 TRIG / ECHO", "13 / 14", "ECHO through a 1k + 2k divider (5 V -> 3.3 V)"],
                    ["LM393 speed sensors (left, right)", "18, 10", "Powered from 3.3 V"],
                    ["Button (start / stop)", "42 to GND", "Internal pull-up"],
                    ["Battery sense (100k / 47k divider)", "1 (ADC)", "Stop + beep below 6.8 V"]],
                   [62 * mm, 42 * mm, 70 * mm]))
    s.append(Paragraph("Set the XL4015 to 5.1 V with a multimeter before connecting anything. Avoid GPIO 35-37 (PSRAM on N16R8) and boot pins 0, 3, 45, 46. "
                       "Common GND for everything.", B))
    s.append(Paragraph("<b>LiPo safety:</b> charge only with the balance charger, on a non-flammable surface, never unattended; stop using a swollen battery; "
                       "do not run it below 3.3 V per cell; put the 5 A fuse right at the battery positive lead.", WARN))
    s.append(Paragraph("4. Assembly (no 3D printer)", H2))
    s += nl(["Build the 4WD kit as its manual shows; fit encoder discs on the two rear motors and the LM393 sensors around them.",
             "Lower plate: battery (Velcro strap), TB6612 and XL4015 on foam tape, switch + fuse.",
             "Upper plate: ESP32-S3 on a small perfboard in the middle, cargo tray on top.",
             "Front cross-bar: drill two holes near the ends of the 40 cm flat bar (~36 cm apart) and bolt it across the front of the upper plate.",
             "Anchor posts: stack M3 standoffs ~17 cm high at each bar end (A1 right, A2 left) and at the rear centre (A3). Mount each UWB board on top, "
             "antenna pointing up, all at the <b>same height</b> and at least 3 cm above any metal or battery.",
             "Front bumper area: VL53L1X sensors angled ~20 deg left and right, HC-SR04 in the middle, low (~5 cm).",
             "Measure the real anchor positions (x, y in cm from the car centre) with a ruler - you need them in the code.",
             "Label every wire, check voltages with the multimeter, then plug in the boards."])
    s.append(PageBreak())

    s.append(Paragraph("5. Software", PT))
    s.append(Paragraph("UWB ranging (4 boards, Arduino IDE)", H2))
    s += bl(["Install the ESP32 board package and the DW1000 library from the Makerfabs-ESP32-UWB repo. Run its range examples first: "
             "one board as anchor, one as tag, and print the distance.",
             "<b>Role reversal (key trick):</b> in the DW1000Ranging examples the board running the <b>TAG</b> sketch reports the distances. "
             "So the person carries a board running the <b>ANCHOR</b> sketch, and each of the 3 car boards runs the <b>TAG</b> sketch. "
             "Then every car board knows its own distance to you.",
             "<b>Avoid collisions:</b> 3 car boards polling one person board will clash. Give each a time slot (e.g. A1 at 0 ms, A2 at 30 ms, A3 at 60 ms in a "
             "90 ms cycle, synced by ESP-NOW from the S3) or poll one after another. <b>This is the hardest part - allow 3 - 4 days for it.</b>",
             "<b>Calibrate antenna delay:</b> place tag and anchor exactly 1.00 m apart, adjust the antenna delay value until it reads 1.00, then check at 3 m. "
             "Do it for each board (the jremington repo has a calibration sketch).",
             "Each car board sends its range to the ESP32-S3 by ESP-NOW (or UART)."])
    s.append(Paragraph("Position + follow logic on the ESP32-S3", H2))
    s.append(Preformatted(CODE_TXT, CODE))
    s.append(Paragraph("GitHub repositories", H2))
    s.append(table([["Repository", "Use", "Status (checked 7 Dec 2026)"],
                    [a("https://github.com/Makerfabs/Makerfabs-ESP32-UWB", "Makerfabs/Makerfabs-ESP32-UWB"), "Board docs, pinout, DW1000 library, anchor/tag range examples", "~290 stars; last update 2023"],
                    [a("https://github.com/thotro/arduino-dw1000", "thotro/arduino-dw1000"), "Original DW1000 Arduino library + DW1000Ranging", "~575 stars; reference"],
                    [a("https://github.com/jremington/UWB-Indoor-Localization_Arduino", "jremington/UWB-Indoor-Localization_Arduino"), "ESP32 + DW1000 multi-anchor ranging, antenna-delay calibration, trilateration", "~265 stars; updated Jan 2026"],
                    [a("https://github.com/F-Army/arduino-dw1000-ng", "F-Army/arduino-dw1000-ng"), "Alternative DW1000 library with cleaner ranging code", "~130 stars"],
                    [a("https://github.com/pololu/vl53l1x-arduino", "pololu/vl53l1x-arduino"), "VL53L1X library (works on ESP32)", "~185 stars"]],
                   [62 * mm, 74 * mm, 38 * mm]))
    s.append(PageBreak())

    s.append(Paragraph("6. Build and test plan (about 2 weeks)", PT))
    s.append(table([["Days", "Work", "Done when..."],
                    ["1 - 3", "Parts arrive; build chassis; wire power, TB6612, encoders.", "Test sketch drives forward, back and spins; both sides same speed."],
                    ["4 - 5", "UWB: one anchor + one tag range example; antenna-delay calibration of all 4 boards.", "Each pair reads within +-10 cm at 1 m and 3 m."],
                    ["6 - 8", "Role reversal, 3 car boards with time slots, ESP-NOW to the S3, trilateration.", "S3 prints your bearing within ~15 deg and distance within ~15 cm, in front AND behind."],
                    ["9 - 10", "FOLLOW + HOLD + TURN states.", "Follows you down a corridor at ~1 m, stops when you stop, turns when you walk behind."],
                    ["11 - 13", "Obstacle sensors + avoidance + safety stops.", "Goes around a box; stops for a foot; stops if the tag is switched off."],
                    ["14", "Tuning + demo run", "10 minutes of following with the tag in a pocket, including 3 U-turns, without touching it."]],
                   [16 * mm, 84 * mm, 74 * mm]))
    s.append(Paragraph("Common problems and fixes", H2))
    s.append(table([["Problem", "Fix"],
                    ["Distances off by 20 - 50 cm", "Antenna delay not calibrated - redo at exactly 1 m for each board."],
                    ["Ranges drop out / only one anchor works", "Collisions - add time slots, slow the polling rate, check all boards use the same channel and mode."],
                    ["Bearing jumps around", "Median filter + smoothing; reject jumps > 0.5 m; widen the anchor triangle; keep anchors at the same height."],
                    ["Wrong at certain angles", "Your body blocks the signal - carry the tag on a shoulder strap or bag, not in a back pocket."],
                    ["Car turns the wrong way", "Check the anchor coordinates and the sign of y (left = +)."],
                    ["Readings bad near the battery/motors", "Raise the anchors; keep 3+ cm clear of metal; route wires away from the antennas."],
                    ["ESP32 resets when motors start", "Separate wires battery->TB6612 and battery->buck; 470 uF capacitor at buck input."]],
                   [52 * mm, 122 * mm]))
    s.append(Paragraph("From prototype to product", H2))
    s += bl(["Replace the three dev boards with bare UWB modules on one custom PCB with the ESP32-S3 and motor driver.",
             "Make the tag a small badge with its own battery and a button to pair it with one car.",
             "Add a 4th anchor, or angle-of-arrival UWB (DW3000 with two antennas), for smoother bearing.",
             "Moulded body and stronger geared motors for real loads."])
    s.append(Spacer(1, 3 * mm))
    s.append(Paragraph("Sources: Fabtolab and Amazon.in product and search pages listed above (seen 7 Dec 2026); Makerfabs ESP32 UWB docs; "
                       "thotro arduino-dw1000; jremington UWB-Indoor-Localization_Arduino; Pololu VL53L1X library.", SM))
    doc.build(s, onFirstPage=footer, onLaterPages=footer)
    print("wrote", os.path.abspath(OUT))


if __name__ == "__main__":
    build()
