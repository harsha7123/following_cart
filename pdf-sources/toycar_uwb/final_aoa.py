import make_pdf as M
from make_pdf import *

M.OUT = os.path.join(HERE, "..", "Toy_Car_UWB_AOA_Follower_Complete_Guide.pdf")
KIT = "https://www.makerfabs.com/mauwb-stm32-aoa-development-kit.html"
KIT_GH = "https://github.com/Makerfabs/UWB-AOA-with-Display-STM32F103C8T6"

GROUPS = [
    ("A. Electronics", [
        ("<b>Makerfabs MaUWB_STM32 AOA Development Kit</b> (anchor + tag)", "Gives the distance AND angle to your tag from one anchor", "1", "~8,000 - 10,000<br/>(US$69.80 + shipping + duty)", a(KIT, "Makerfabs")),
        ("<b>ESP32-S3 N16R8</b> dev board, 2 USB-C ports (ROBODUINO)", "Main brain: reads the anchor, follow logic, motors, safety", "1", "879", dp("B0H6N9FT62")),
        ("ST-LINK V2 programmer (+ female jumper wires)", "Re-flash / update the kit's STM32 firmware", "1", "~400", srch("ST-LINK V2 programmer")),
        ("USB-C to USB-C short data cable + USB-C OTG adapter", "Connect anchor to the ESP32-S3 USB port", "1 each", "~250", srch("usb c otg adapter")),
        ("<b>TB6612FNG</b> dual motor driver", "Drives the motors (1 + 1 spare)", "2", "438", dp("B07ZFB6MTZ")),
        ("<b>VL53L1X</b> laser distance sensor, 2-pack (FlyRobo)", "Obstacles front-left / front-right, up to 4 m", "1 pack", "1,825", dp("B0DDPHNW5Q")),
        ("HC-SR04 ultrasonic sensor", "Front-centre: glass and low objects (1 + 1 spare)", "2", "~200", srch("HC-SR04 ultrasonic sensor")),
        ("LM393 IR slot speed sensor", "Wheel speed, so it drives straight", "2", "~150", srch("LM393 speed sensor module encoder")),
    ]),
    ("B. Body and mounting", [
        ("<b>Robocraze 4WD robot car chassis kit</b>", "Plates, 4 TT motors, wheels, encoder discs", "1", "729", dp("B077GNR6WQ")),
        ("M3 brass/nylon standoff kit", "Anchor post (~17 cm) + board mounting", "1", "~300", srch("M3 brass standoff kit")),
        ("Small plastic tray / box", "The 'cart' on top", "1", "~200", srch("small plastic storage box organizer")),
    ]),
    ("C. Power and safety", [
        ("2S 7.4 V 2200 mAh LiPo battery", "~1 - 1.5 h of driving", "1", "~1,000 - 1,500", srch("2S 7.4V 2200mAh lipo battery")),
        ("Electrobot B3 Pro LiPo charger", "Safe balance charging", "1", "499", dp("B0F67C28LD")),
        ("XL4015 5 A buck converter (Robocraze)", "7.4 V -> 5.1 V for S3, anchor, sensors", "1", "~130 - 360", dp("B08DXCW5NK")),
        ("Rocker switch + inline fuse holder + 5 A fuses", "On/off and short-circuit protection", "1 set", "~150", srch("inline blade fuse holder 5A")),
        ("XT60 connector pairs", "Plug the battery in/out safely", "2 pairs", "~150", srch("XT60 connector male female pair")),
        ("LiPo voltage checker / low-voltage buzzer", "Never over-discharge the battery", "1", "~150", srch("lipo battery voltage checker buzzer")),
        ("LiPo safe (fire-resistant) bag", "Charging and storage", "1", "~300", srch("lipo safe bag")),
        ("Small USB-C power bank (5,000 mAh)", "Powers the tag in your pocket (the kit may not include a battery)", "1", "~800", srch("small power bank 5000mAh type c")),
    ]),
    ("D. Wiring and consumables", [
        ("Jumper wires 40-pin (M-F, M-M, F-F)", "Connections", "1 set", "~250", srch("jumper wires male female 40 pin")),
        ("Perfboard / zero PCB pack", "Mount the ESP32-S3 and dividers", "1", "~100", srch("perfboard zero pcb pack")),
        ("Resistor kit (1k, 2k, 47k, 100k)", "Ultrasonic echo + battery-sense dividers", "1", "~150", srch("resistor kit 1k 2k")),
        ("470 uF 25 V capacitors", "Stop resets when motors start", "1 pack", "~100", srch("470uF 25V capacitor")),
        ("Heat-shrink tubing kit", "Insulate soldered joints", "1", "~150", srch("heat shrink tube kit")),
        ("Zip ties, double-sided foam tape, Velcro strap", "Fix boards, battery, sensors", "1 set", "~250", srch("double sided foam tape")),
        ("USB-C data cables x2", "Programming the S3, testing the kit on a PC", "2", "~200", srch("usb c data cable")),
    ]),
    ("E. Tools (skip what you already have)", [
        ("Soldering iron kit with stand + solder", "Headers, wires, sensors", "1", "~600", srch("soldering iron kit")),
        ("Digital multimeter", "Set buck to 5.1 V, check wiring", "1", "~500", srch("digital multimeter")),
        ("Precision screwdriver set", "Chassis assembly", "1", "~300", srch("precision screwdriver set")),
        ("Hot glue gun + sticks", "Fix sensors and post", "1", "~300", srch("hot glue gun")),
        ("Wire stripper / cutter", "Wiring", "1", "~250", srch("wire stripper cutter")),
    ]),
]

CODE_TXT = """every new anchor reading (distance d in m, angle a in deg, + = left):
  reject if d jumps > 0.5 m ; d, a = median of last 5, then smooth (alpha 0.3)
  if a is inside +-55 deg:  last_side = sign(a) ; last_seen = now

every 50 ms:
  if button or battery low or obstacle < 150 mm or no reading for 0.5 s: stop(); continue
  if no valid reading for > 0.3 s or |a| > 55 deg:            # SEARCH / U-TURN
      spin in place toward last_side (stop after 8 s, beep)
  elif d < 0.8:   v = 0;                         w = 1.5 * a   # HOLD
  else:           v = clamp(0.6*(d - 1.0), 0, VMAX)            # FOLLOW, VMAX ~0.5 m/s
                  w = 1.5 * a
  # behind check: driving forward to 'a ~ 0' for 1 s but d keeps growing
  if v > 0 and d rose > 0.4 m in the last 1 s:  state = SEARCH toward last_side
  if v > 0 and front obstacle < 350 mm:  w = (tofL > tofR) ? +TURN : -TURN ; v = 0.15
  drive(v, w)                       # wheel-speed PI loop uses the LM393 encoders"""


def build():
    doc = SimpleDocTemplate(M.OUT, pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm, topMargin=14 * mm, bottomMargin=17 * mm,
                            title="Toy-Car UWB AOA Follower - complete guide")
    FW = A4[0] - 36 * mm
    s = [Paragraph("Toy-Car UWB Follower (AOA Kit Version)<br/>Complete Guide and Order List", H1), Spacer(1, 2 * mm),
         Paragraph("Updated for the <b>Makerfabs MaUWB_STM32 AOA Development Kit</b>. One anchor on the car measures both the "
                   "<b>distance and the angle</b> to your tag, so the 4 DW1000 boards, the cross-bar and the 3-anchor maths from the earlier "
                   "guide are no longer needed. Total about <b>" + R + " 19,100 (~US$220)</b> for all parts, or <b>~" + R + " 21,000 (~US$240)</b> "
                   "with tools. Prices seen 7 - 8 Dec 2026.", TAG)]
    s.append(Paragraph("What changed from the 3-anchor guide", H2))
    s.append(table([["Item", "Before", "Now"],
                    ["UWB hardware", "4x Makerfabs ESP32 UWB (DW1000), " + R + " 17,556", "1x AOA kit (anchor + tag, DW3000), ~" + R + " 8,000 - 10,000"],
                    ["Position maths", "Trilateration from 3 ranges + radio time slots (hardest part)", "Kit outputs distance + angle directly"],
                    ["Mounting", "40 cm aluminium bar + 3 posts", "1 post at the front centre"],
                    ["Behind the car", "Known directly (rear anchor)", "Not seen (+-60 deg view) - car turns toward the side you left"],
                    ["New items", "-", "ST-LINK V2, USB-C OTG adapter + cable"]],
                   [30 * mm, 70 * mm, 74 * mm]))
    s.append(Paragraph("The car", H2))
    s.append(img("car_aoa.png", FW))
    s.append(PageBreak())

    s.append(Paragraph("1. Architecture", PT))
    s.append(img("system_aoa.png", FW))
    s.append(table([["Layer", "Parts", "Job", "Talks to"],
                    ["Person", "AOA tag (kit) + power bank", "Answers the anchor's UWB messages", "Anchor by UWB radio"],
                    ["Sensing - person", "AOA anchor (kit): STM32F103 + DW3000", "Distance (time of flight) + angle (phase difference, PDOA)", "ESP32-S3 by USB-C or UART"],
                    ["Sensing - obstacles", "2x VL53L1X + HC-SR04", "Distance to things in front (left, right, centre)", "ESP32-S3 by I2C / GPIO"],
                    ["Sensing - motion", "2x LM393 encoders", "Wheel speed", "ESP32-S3 GPIO"],
                    ["Compute", "ESP32-S3", "Filtering, follow / search state machine, safety, wheel PI loop", "Everything"],
                    ["Actuation", "TB6612FNG + 4 TT motors", "Left/right wheel drive (skid steering)", "ESP32-S3 PWM"],
                    ["Power", "2S LiPo, fuse, switch, XL4015", "7.4 V to motors, 5.1 V to logic", "All"],
                    ["Safety", "Button, battery sense, watchdog", "Stop on button, low battery, lost tag, very close obstacle", "ESP32-S3"]],
                   [28 * mm, 44 * mm, 62 * mm, 40 * mm]))
    s.append(Paragraph("Kit specs (Makerfabs GitHub): angle +-60 deg, angle error +-5 deg, ranging error &lt; 10 cm, coverage ~30 m, "
                       "channels 5 / 9. One anchor works with <b>one tag at a time</b> (you select the tag ID) - exactly what a follower needs.", B))
    s.append(PageBreak())

    s.append(Paragraph("2. How it works", PT))
    s += bl(["<b>Distance:</b> the anchor times the UWB message to and from your tag (time of flight) - accurate to under 10 cm.",
             "<b>Angle:</b> the anchor has two antennas; the tiny difference in when the signal reaches each (phase difference of arrival) gives "
             "your direction, from -60 deg (right) to +60 deg (left).",
             "<b>Forward:</b> keep ~1.0 m away and steer so the angle stays near 0.",
             "<b>Turns:</b> as you turn, the angle moves left or right and the car steers after you.",
             "<b>U-turn:</b> when you walk back past the car, the angle runs to the edge on one side and then the reading is lost. The car "
             "remembers that side and spins toward it until you are back in front, then follows again.",
             "<b>Behind check:</b> an anchor of this type cannot reliably tell front from behind. If the car drives toward 'straight ahead' but "
             "the distance keeps growing, you are behind it, so it turns around.",
             "<b>Only you:</b> the anchor is paired with your tag ID, so other people are ignored."])
    s.append(img("logic_aoa.png", FW))
    s.append(Paragraph("<b>Optional upgrade:</b> a second AOA kit with its anchor facing backward (~" + R + " 8,000 - 10,000 more) lets the car "
                       "see you behind it directly, with no search. Start with one kit; add the second only if the U-turn is not good enough. "
                       "Check that two anchors near each other do not interfere (ask Makerfabs).", WARN))
    s.append(PageBreak())

    s.append(Paragraph("3. Order list - buy once", PT))
    s.append(Paragraph("<b>Order the AOA kit first</b> - it ships from Makerfabs (China) and needs international shipping and import duty; "
                       "check stock and the final price at checkout. Confirm with Makerfabs how many tags come in the box and whether batteries "
                       "or cables are included (not stated on the product page). Amazon.in prices change daily; where one reliable listing was not "
                       "found the link opens an Amazon.in search.", TAG))
    for title, items in GROUPS:
        s.append(Paragraph(title, H2))
        s.append(table([["Part", "Why", "Qty", "Approx. " + R, "Link"]] + [list(r) for r in items],
                       [52 * mm, 54 * mm, 13 * mm, 26 * mm, 29 * mm]))
    s.append(Spacer(1, 3 * mm))
    s.append(table([["Group", "Approx. " + R],
                    ["A. Electronics (kit at ~9,000)", "~13,100"], ["B. Body and mounting", "~1,230"], ["C. Power and safety", "~3,550"],
                    ["D. Wiring and consumables", "~1,200"], ["<b>All parts (A - D)</b>", "<b>~19,100 (~US$220)</b>"],
                    ["E. Tools, if you have none", "~1,950"], ["<b>Everything (A - E)</b>", "<b>~21,000 (~US$240)</b>"],
                    ["Optional: 2nd AOA kit facing backward", "+ ~8,000 - 10,000"]],
                   [90 * mm, 84 * mm]))
    s.append(Paragraph("<b>Do NOT buy any more</b> (from the earlier list): 4x Makerfabs ESP32 UWB DW1000 boards, the 40 cm aluminium bar. "
                       "The kit is DW3000 and cannot work with DW1000 boards, and AirTag / SmartTag / phone UWB will not work with it either.", WARN))
    s.append(PageBreak())

    s.append(Paragraph("4. Wiring and assembly", PT))
    s.append(table([["From", "To ESP32-S3", "Notes"],
                    ["AOA anchor USB-C ('USB-NATIVE' port)", "S3 native USB-C port (USB host) via OTG adapter",
                     "Anchor appears as a USB serial (CDC) device. Program the S3 through its other ('COM'/UART) port."],
                    ["Plan B: anchor UART TX / GND", "RX 11 / GND", "Needs a small change in the open-source STM32 firmware to also print on a UART pin (ST-LINK V2)"],
                    ["TB6612: PWMA, AIN1, AIN2 / PWMB, BIN1, BIN2, STBY", "4, 5, 6 / 7, 15, 16, 17", "Left 2 motors on A, right 2 on B"],
                    ["TB6612: VM / VCC / GND", "Battery 7.4 V (after fuse) / 3.3 V / GND", "470 uF capacitor across VM - GND"],
                    ["2x VL53L1X: SDA, SCL, XSHUT", "8, 9, XSHUT 38 / 39", "Start one at a time and give the second a new I2C address"],
                    ["HC-SR04 TRIG / ECHO", "13 / 14", "ECHO through a 1k + 2k divider (5 V -> 3.3 V)"],
                    ["LM393 speed sensors (left, right)", "18, 10", "Powered from 3.3 V"],
                    ["Button / battery sense (100k / 47k)", "42 to GND / 1 (ADC)", "Stop + beep below 6.8 V"]],
                   [58 * mm, 50 * mm, 66 * mm]))
    s.append(Paragraph("Set the XL4015 to 5.1 V before connecting anything. In USB host mode the S3 must supply 5 V to the anchor: check that your "
                       "board's USB port gets 5 V from its 5V pin (fed by the buck); if not, power the anchor from the buck with a USB-C power lead. "
                       "Avoid GPIO 35-37 and boot pins 0, 3, 45, 46. Common GND for everything.", B))
    s += nl(["Build the 4WD kit; fit encoder discs on the two rear motors and the LM393 sensors around them.",
             "Lower plate: battery (Velcro) with XT60 lead, switch + fuse at battery positive, TB6612 and XL4015 on foam tape.",
             "Upper plate: ESP32-S3 on perfboard in the middle, cargo tray behind it.",
             "Anchor post: M3 standoffs ~17 cm high at the front centre. Mount the anchor with its antenna side facing <b>forward</b>, "
             "upright and level, with nothing metal in front of it. Check the kit's docs for which way is 0 deg.",
             "Front bumper: VL53L1X angled ~20 deg left and right, HC-SR04 in the middle, ~5 cm high.",
             "Label every wire, check voltages with the multimeter, then plug in the boards."])
    s.append(Paragraph("<b>LiPo safety:</b> charge only with the balance charger inside the LiPo bag, never unattended; stop using a swollen battery; "
                       "keep the voltage checker plugged in and never run below 3.3 V per cell.", WARN))
    s.append(PageBreak())

    s.append(Paragraph("5. Software and repos", PT))
    s += nl(["<b>Test the kit on a PC first:</b> install the STM32 VCP driver from the kit's GitHub, plug the anchor's USB-NATIVE port into the PC, "
             "power the tag, open the 'AOA System Application' (Qt demo), select your tag ID. Walk around and check distance and angle.",
             "<b>Read the serial output:</b> open the anchor's COM port in a serial monitor and note the exact line format "
             "(not documented on the product page) - your ESP32-S3 code parses this.",
             "<b>ESP32-S3 reads the anchor:</b> use the ESP-IDF USB Host CDC-ACM driver (Arduino-ESP32 can include it) on the native USB port. "
             "Plan B: change the STM32 firmware (STM32CubeIDE + ST-LINK V2) to also print on a UART pin and wire it to GPIO 11.",
             "<b>Calibrate:</b> tag 1 m straight ahead -> angle should read 0 deg and 1.00 m; fix any offset in code. Check at 3 m and at +-45 deg.",
             "<b>Follow logic</b> below; motor, encoder and sensor code are the same as in the earlier guides."])
    s.append(Preformatted(CODE_TXT, CODE))
    s.append(table([["Repository / doc", "Use", "Notes"],
                    [a(KIT_GH, "Makerfabs/UWB-AOA-with-Display-STM32F103C8T6"), "Kit firmware (anchor + tag .hex), STM32 source, Qt PC app, driver, FAQ", "Official, open source"],
                    [a(KIT, "Makerfabs product page"), "Kit description, price, stock", "US$69.80"],
                    [a("https://github.com/espressif/esp-usb", "espressif/esp-usb"), "USB host CDC-ACM driver for the ESP32-S3", "Official Espressif"],
                    [a("https://github.com/pololu/vl53l1x-arduino", "pololu/vl53l1x-arduino"), "VL53L1X library (works on ESP32)", "~185 stars"]],
                   [66 * mm, 74 * mm, 34 * mm]))
    s.append(PageBreak())

    s.append(Paragraph("6. Build plan and testing (about 2 - 3 weeks)", PT))
    s.append(table([["When", "Work", "Done when..."],
                    ["Day 0", "Order the AOA kit + everything in section 3.", "All ordered once."],
                    ["While the kit ships", "Build chassis; wire power, TB6612, encoders, obstacle sensors; motor + sensor tests.", "Drives straight, spins, stops for a box."],
                    ["Kit arrives, days 1 - 2", "PC test with the Qt app; read the serial format; angle/distance calibration.", "0 deg and 1.00 m at 1 m ahead; +-5 deg at +-45 deg."],
                    ["Days 3 - 5", "ESP32-S3 reads the anchor (USB host or UART plan B).", "S3 prints distance + angle 10+ times/s."],
                    ["Days 6 - 8", "FOLLOW + HOLD + SEARCH / U-TURN + behind check.", "Follows at ~1 m; after you walk back past it, it turns round and follows within ~3 s."],
                    ["Days 9 - 10", "Obstacle avoidance, safety stops, tuning, demo.", "10 minutes following with the tag in a pocket, 3 U-turns, no touching."]],
                   [32 * mm, 76 * mm, 66 * mm]))
    s.append(Paragraph("Problems and fixes", H2))
    s.append(table([["Problem", "Fix"],
                    ["Angle reads wrong side / offset", "Anchor mounted backward or tilted - face antennas forward, level it, add an offset in code."],
                    ["Angle jumps near +-60 deg", "Treat |angle| > 55 deg as 'leaving view'; smooth readings; rely on last_side."],
                    ["Car drives away when you are behind it", "Tune the behind check (distance growing while driving); or add a 2nd kit facing backward."],
                    ["No data on the S3", "Check USB host power (5 V to the anchor), the OTG adapter, and that the anchor shows a COM port on a PC."],
                    ["Readings drop when the tag is in a back pocket", "Your body blocks UWB - carry the tag on a lanyard, belt or bag strap at the front/side."],
                    ["ESP32 resets when motors start", "Separate wires battery->TB6612 and battery->buck; 470 uF capacitor at VM and buck input."]],
                   [54 * mm, 120 * mm]))
    s.append(Spacer(1, 2 * mm))
    s.append(Paragraph("Sources: Makerfabs MaUWB_STM32 AOA Development Kit product page and GitHub (read 8 Dec 2026); Amazon.in product and "
                       "search pages listed above; Espressif esp-usb; Pololu VL53L1X library. Kit contents, serial format and update rate are not "
                       "stated by Makerfabs - confirm before ordering.", SM))
    doc.build(s, onFirstPage=footer, onLaterPages=footer)
    print("wrote", os.path.abspath(M.OUT))


if __name__ == "__main__":
    build()
