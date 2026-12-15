import os
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Image, Table, TableStyle, Preformatted
from reportlab.lib.utils import ImageReader

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "Toy_Car_Follower_India_Budget_Build.pdf")
NAVY, TEAL, GREY, LIGHT, RED = (colors.HexColor(c) for c in ("#0f3d5e", "#1f8a70", "#555555", "#eef4f8", "#c62828"))
ss = getSampleStyleSheet()
H1 = ParagraphStyle("H1", parent=ss["Title"], fontSize=23, leading=28, textColor=NAVY, alignment=0)
PT = ParagraphStyle("PT", parent=ss["Title"], fontSize=17, leading=21, textColor=NAVY, alignment=0, spaceAfter=4)
H2 = ParagraphStyle("H2", parent=ss["Heading2"], fontSize=12, leading=15, textColor=TEAL, spaceBefore=8, spaceAfter=3)
TAG = ParagraphStyle("TAG", parent=ss["Normal"], fontSize=9.5, textColor=GREY, leading=13, spaceAfter=6)
B = ParagraphStyle("B", parent=ss["Normal"], fontSize=9.4, leading=13.2, spaceAfter=4)
BUL = ParagraphStyle("BUL", parent=B, leftIndent=12, bulletIndent=2, spaceAfter=2)
SM = ParagraphStyle("SM", parent=B, fontSize=8.0, leading=10.3, spaceAfter=0)
SMB = ParagraphStyle("SMB", parent=SM, fontName="Helvetica-Bold", textColor=colors.white)
CODE = ParagraphStyle("CODE", parent=ss["Code"], fontSize=7.5, leading=9.4, leftIndent=4, spaceBefore=4, spaceAfter=8)
WARN = ParagraphStyle("WARN", parent=B, backColor=colors.HexColor("#fdecea"), borderColor=RED, borderWidth=0.6, borderPadding=6, spaceBefore=6, spaceAfter=8)
R = "Rs."  # rupee symbol is missing from the built-in PDF fonts


def bl(items):
    return [Paragraph(i, BUL, bulletText="-") for i in items]


def nl(items):
    return [Paragraph(f"{n+1}. {t}", BUL) for n, t in enumerate(items)]


def a(url, text):
    return f'<link href="{url}" color="#1a5fb4"><u>{text}</u></link>'


def dp(asin, text="Open on Amazon.in"):
    return a(f"https://www.amazon.in/dp/{asin}", text)


def srch(q, text="Search on Amazon.in"):
    return a("https://www.amazon.in/s?k=" + q.replace(" ", "+"), text)


def table(rows, widths):
    data = [[Paragraph(c, SMB if r == 0 else SM) for c in row] for r, row in enumerate(rows)]
    t = Table(data, colWidths=widths, repeatRows=1)
    t.setStyle(TableStyle([("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#b8c4cc")), ("VALIGN", (0, 0), (-1, -1), "TOP"),
                           ("BACKGROUND", (0, 0), (-1, 0), NAVY), ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT]),
                           ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3)]))
    return t


def img(n, w):
    p = os.path.join(HERE, "img", n)
    iw, ih = ImageReader(p).getSize()
    return Image(p, width=w, height=w * ih / iw)


def footer(c, d):
    c.saveState(); c.setFont("Helvetica", 8); c.setFillColor(GREY)
    c.drawString(18 * mm, 10 * mm, "Toy-Car Person Follower - India budget build (Dec 2026)")
    c.drawRightString(A4[0] - 18 * mm, 10 * mm, f"Page {d.page}"); c.restoreState()


SHOP = [
    # part, why, qty, approx price, link
    ("<b>Sipeed MaixCAM</b> (AI camera, 1 TOPS NPU, Linux + Python)", "The 'eyes and brain' for people: runs YOLO11 person detection + tracking on the camera itself", "1", "14,519", dp("B0D45LXHMD")),
    ("<b>RPLIDAR C1</b> 360 deg LiDAR, 12 m (youyeetoo or WayPonDEV listing)", "Sees all around: obstacles + tracks your legs when you are beside/behind the car", "1", "15,140 - 16,600", dp("B0CNXLJJ61", "youyeetoo") + " / " + dp("B0CMTXV5RC", "WayPonDEV")),
    ("<b>ESP32-S3 N16R8</b> dev board (ROBODUINO, dual USB-C)", "Main controller: motors, LiDAR, fusion, follow logic, safety", "1", "879", dp("B0H6N9FT62")),
    ("<b>Robocraze 4WD robot car chassis kit</b> (2 acrylic plates, 4 TT motors, encoder discs)", "The toy-car body - no 3D printing, all holes pre-cut", "1", "729", dp("B077GNR6WQ")),
    ("<b>TB6612FNG</b> dual motor driver", "Drives the motors; much more efficient than L298N", "1", "219", dp("B07ZFB6MTZ")),
    ("LM393 IR slot speed sensor (for the encoder discs)", "Measures wheel speed for smooth control", "2", "~150", srch("LM393 speed sensor module encoder")),
    ("2S 7.4 V 2200 mAh LiPo (XT60 or JST)", "Battery, ~1 - 1.5 h of driving", "1", "~1,000 - 1,500", srch("2S 7.4V 2200mAh lipo battery")),
    ("Electrobot B3 Pro LiPo balance charger (2S/3S)", "Safe charging", "1", "499", dp("B0F67C28LD")),
    ("XL4015 5 A buck converter (Robocraze)", "7.4 V -> 5.1 V for ESP32, MaixCAM, LiDAR, sensors", "1", "~130 - 360", dp("B08DXCW5NK")),
    ("HC-SR04 ultrasonic sensor", "Low obstacles / glass the LiDAR may miss", "2", "~200", srch("HC-SR04 ultrasonic sensor")),
    ("Rocker switch + inline blade fuse holder + 5 A fuse", "Main power switch and protection", "1 set", "~150", srch("inline blade fuse holder 5A")),
    ("M3 brass standoff + screw kit", "Raise the LiDAR above everything, mount boards", "1", "~300", srch("M3 brass standoff kit")),
    ("Jumper wires (M-F, F-F), small perfboard, JST/XT60 connectors", "Wiring without a custom PCB", "1 set", "~400", srch("jumper wires male female 40 pin")),
    ("Resistor kit (1k + 2k for ultrasonic echo divider)", "Protects ESP32 3.3 V pins", "1", "~150", srch("resistor kit 1k 2k")),
    ("MicroSD card 32 GB (if MaixCAM kit has none) + 2 USB-C data cables", "MaixCAM OS + programming", "1 + 2", "~550", srch("sandisk 32gb microsd")),
    ("Small plastic tray / pencil box (~12 x 10 x 4 cm)", "The 'cart' on top for small loads", "1", "~200", srch("small plastic storage box organizer")),
]


def build():
    doc = SimpleDocTemplate(OUT, pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm, topMargin=16 * mm, bottomMargin=18 * mm,
                            title="Toy-Car Person Follower - India budget build")
    FW = A4[0] - 36 * mm
    s = [Paragraph("Toy-Car Person Follower<br/>Budget Prototype (India)", H1), Spacer(1, 2 * mm),
         Paragraph("A small 4WD toy-car robot that locks onto one person, follows them in any direction, and avoids obstacles - "
                   "with every part orderable on Amazon.in, no 3D printer, total around " + R + " 37,000 (about US$420), under the US$500 budget.", TAG)]
    s.append(Paragraph("What this prototype proves", H2))
    s.append(table([["Feature", "How", "Target"],
                    ["Recognises and locks onto YOU", "MaixCAM runs YOLO11 person detection + ByteTrack on its 1 TOPS NPU", "Lock in 2 s, ignores other people"],
                    ["Follows in any direction", "LiDAR tracks your legs 360 deg; the car turns toward you, the camera re-confirms", "Keeps ~0.8 m from you"],
                    ["Avoids obstacles", "LiDAR gap-finding + 2 ultrasonic sensors for low objects", "Steers around; hard stop at 15 cm"],
                    ["Edge AI, no cloud", "All AI on the camera; control on ESP32-S3", "Works offline"],
                    ["Toy-car size", "Robocraze 4WD kit, ~26 x 15 x 20 cm, ~1 kg", "Indoor floors, slow walking pace (~0.5 m/s)"]],
                   [42 * mm, 86 * mm, 46 * mm]))
    s.append(Spacer(1, 3 * mm))
    s.append(img("car.png", FW))
    s.append(Paragraph("<b>Why this combination:</b> a camera alone only sees in front, so the car loses you when you walk beside or behind it. "
                       "A 360 deg LiDAR fixes that and also gives exact distance and obstacles. The MaixCAM is the cheapest board on Amazon.in "
                       "that runs a real YOLO model fast on-device. UWB radio tags would be even better for 'who', but on Amazon.in single DWM1000 "
                       "modules list at around " + R + " 14,000 each, so they do not fit this budget.", B))
    s.append(PageBreak())

    s.append(Paragraph("1. Shopping list - Amazon.in", PT))
    s.append(Paragraph("Prices are from Amazon.in listings seen on 7 Dec 2026 and change daily; sellers can run out of stock. Where one exact listing "
                       "was not reliable, the link opens an Amazon.in search - pick an item with good ratings and Prime/fast delivery. "
                       "Links are clickable in the PDF.", TAG))
    rows = [["Part", "Why you need it", "Qty", "Approx. " + R, "Link"]] + [[p, w, q, pr, l] for p, w, q, pr, l in SHOP]
    s.append(table(rows, [52 * mm, 56 * mm, 10 * mm, 24 * mm, 32 * mm]))
    s.append(Spacer(1, 3 * mm))
    s.append(table([["Total", "Approx. " + R, "Notes"],
                    ["<b>Recommended build (above)</b>", "<b>~36,000 - 38,500</b>", "About US$410 - 440; leaves ~" + R + " 5,000 for price changes and spares"],
                    ["Optional upgrade", "+ ~1,800", "2x VL53L1X laser ToF sensors instead of HC-SR04 (" + dp("B0DDPHNW5Q", "FlyRobo 2-pack") + ")"],
                    ["Cheaper test version", "~10,000 - 13,000", "Skip the LiDAR and use a cheaper AI camera (e.g. HuskyLens, ~" + R + " 4,500 - 10,000, " + dp("B085NL4XCB", "listing") + "). Follows only when you are in front of it."]],
                   [44 * mm, 32 * mm, 98 * mm]))
    s.append(Paragraph("Tools: small screwdriver set, soldering iron + solder, wire stripper, multimeter, double-sided foam tape, zip ties, hot glue gun.", B))
    s.append(PageBreak())

    s.append(Paragraph("2. Wiring", PT))
    s.append(img("system.png", FW))
    s.append(table([["From", "To ESP32-S3 pin", "Notes"],
                    ["TB6612: PWMA, AIN1, AIN2 / PWMB, BIN1, BIN2, STBY", "4, 5, 6 / 7, 15, 16, 17", "Left motors on A (wire 2 left TT motors in parallel), right motors on B"],
                    ["TB6612: VM / VCC / GND", "LiPo 7.4 V (after fuse) / 3.3 V / GND", "Motor power comes straight from the battery"],
                    ["LM393 speed sensors OUT (left, right)", "18, 8", "Sensor power 3.3 V"],
                    ["RPLIDAR C1: TX, RX, 5V, GND", "RX1 = 9, TX1 = 10, 5 V buck, GND", "UART 460800 baud, 3.3 V logic"],
                    ["MaixCAM UART TX, RX, GND", "RX2 = 11, TX2 = 12, GND", "115200 baud; power MaixCAM from the 5 V buck (USB-C or 5V pin)"],
                    ["HC-SR04 #1 TRIG/ECHO, #2 TRIG/ECHO", "13 / 14, 21 / 47", "ECHO through 1k (series) + 2k (to GND) divider"],
                    ["Push button (start/pair/stop)", "42 to GND", "Use internal pull-up"],
                    ["Battery sense (100k/47k divider)", "1 (ADC)", "Stop and beep below 6.8 V"]],
                   [62 * mm, 50 * mm, 62 * mm]))
    s.append(Paragraph("Set the XL4015 output to 5.1 V with a multimeter <b>before</b> connecting anything to it. Do not use GPIO 35-37 "
                       "(used by the PSRAM on N16R8 boards) or the boot-strapping pins 0, 3, 45, 46.", B))
    s.append(Paragraph("<b>LiPo safety:</b> charge only with the balance charger, on a non-flammable surface, never unattended; stop using a puffy battery; "
                       "never let it go below 3.3 V per cell. Put the 5 A fuse right at the battery's positive lead.", WARN))
    s.append(PageBreak())

    s.append(Paragraph("3. Assembly (no 3D printer)", PT))
    s += nl(["<b>Build the chassis kit</b> as its manual shows: motors under the lower plate, slot the encoder discs on the two rear motor shafts, fit the LM393 sensors so the disc spins through their slot.",
             "<b>Lower plate:</b> battery (Velcro strap), TB6612 and XL4015 on foam tape, fuse + switch. Keep power wires short and twisted.",
             "<b>Upper plate</b> on the kit's spacers: ESP32-S3 on a small perfboard (headers soldered so you can remove it), cargo tray at the rear on foam tape.",
             "<b>LiDAR tower:</b> stack M3 brass standoffs to ~55 mm on 4 of the plate holes (drill with a 3 mm bit if needed), screw the RPLIDAR C1 on top so it sees over the tray and camera. Mark which way its 0 deg faces.",
             "<b>MaixCAM</b> at the front edge, facing forward, slightly tilted up (~10 deg) so it sees a standing person's body at 1 - 3 m. Mount with an M3 standoff + its screw holes, or foam tape + zip tie.",
             "<b>Ultrasonics</b> at the front bumper, one angled ~20 deg left and one ~20 deg right, hot-glued or zip-tied.",
             "Route all wires under the upper plate; label each one. Check every voltage with the multimeter before plugging boards in."])
    s.append(Paragraph("4. How the software works", PT))
    s.append(img("logic.png", FW))
    s.append(PageBreak())

    s.append(Paragraph("On the MaixCAM (Python, MaixPy)", H2))
    s += bl(["Flash the latest MaixPy image to the microSD card (Sipeed docs), connect with MaixVision on your PC.",
             "Start from the MaixPy <b>tracker_bytetrack.py</b> example (YOLO person detection + ByteTrack, class 0 = person).",
             "<b>Pairing:</b> the person whose box stays in the centre for 2 s becomes the locked track ID. Add a re-lock rule: if that ID is lost and a person "
             "reappears close to where the LiDAR says the target is, adopt the new ID.",
             "Send one line per frame to the ESP32 over UART: target ID, box centre x, box width/height, and whether it is the locked person."])
    s.append(Preformatted('''# sketch - adapt the names to the MaixPy version you install
# UART pins: set them with maix.pinmap as shown in the MaixPy UART docs
ser = uart.UART(PORT, 115200)
locked_id, centre_since = None, None
while not app.need_exit():
    img = cam.read()
    people = tracker.update(detector.detect(img))        # person tracks with ids
    if locked_id is None:                                 # PAIR: person in centre for 2 s
        locked_id = pick_centre_person(people, hold_s=2.0)
    t = find(people, locked_id)
    if t:
        cx = (t.x + t.w / 2) / img.width()                # 0..1 across the image
        ser.write_str(f"P,{locked_id},{cx:.3f},{t.w},{t.h}\\n")
    else:
        ser.write_str("N\\n")                              # not visible this frame''', CODE))
    s.append(Paragraph("On the ESP32-S3 (Arduino / PlatformIO, C++)", H2))
    s += bl(["<b>LiDAR:</b> read the RPLIDAR C1 standard-scan packets at 460800 baud (protocol in Slamtec's rplidar_sdk; robopeak's Arduino library is a starting point - change its baud rate). Keep one 360-slot distance array, refreshed ~10 times a second.",
             "<b>Leg/person tracking:</b> group neighbouring scan points into clusters; a person is a cluster 10 - 60 cm wide. When the camera sees the locked person, "
             "bearing = (cx - 0.5) x camera field of view; take the LiDAR cluster nearest that bearing as the target. When the camera cannot see them, follow the cluster "
             "nearest to the last target position (allow max ~25 cm jump per scan).",
             "<b>Control (20 Hz):</b> if the target is more than 40 deg off-centre, turn in place; else speed = 0.8 x (distance - 0.8 m), capped at 0.5 m/s, turn rate = 2 x bearing.",
             "<b>Avoidance:</b> if anything is closer than 35 cm inside the driving corridor, steer toward the nearest free 20 deg gap that is closest to the person's bearing; scale speed down near obstacles; stop below 15 cm (LiDAR or ultrasonic).",
             "<b>Safety:</b> no target for 0.5 s -> stop; 3 s -> SEARCH (turn slowly toward the side they were last seen); no MaixCAM or LiDAR data for 0.5 s -> stop; button press -> stop / re-pair; low battery -> stop + beep.",
             "<b>Wheel PID:</b> encoder counts give each side's speed; a small PI loop keeps left/right speeds equal so it drives straight."])
    s.append(Paragraph("GitHub repositories", H2))
    s.append(table([["Repository", "Use", "Status (checked Dec 2026)"],
                    [a("https://github.com/sipeed/MaixPy", "github.com/sipeed/MaixPy"), "MaixCAM Python SDK + YOLO and tracker examples", "~880 stars, active"],
                    [a("https://github.com/Slamtec/rplidar_sdk", "github.com/Slamtec/rplidar_sdk"), "Official RPLIDAR protocol + reference code", "~600 stars"],
                    [a("https://github.com/robopeak/rplidar_arduino", "github.com/robopeak/rplidar_arduino"), "Arduino RPLIDAR reader to adapt for ESP32 (old, set baud to 460800)", "~126 stars, not updated since 2021"],
                    [a("https://github.com/micro-ROS/micro_ros_arduino", "github.com/micro-ROS/micro_ros_arduino"), "Optional later: connect the ESP32 to ROS 2 for mapping/visualisation", "~580 stars"],
                    [a("https://wiki.sipeed.com/maixpy/doc/en/vision/object_track.html", "MaixPy object tracking docs"), "ByteTrack person tracking example", "Official docs"]],
                   [62 * mm, 78 * mm, 34 * mm]))
    s.append(PageBreak())

    s.append(Paragraph("5. Build and test plan (about 3 weeks)", PT))
    s.append(table([["Days", "Work", "Done when..."],
                    ["1 - 3", "Order parts. Build chassis, wire power, motors, TB6612, encoders.", "ESP32 drives forward/back/turn from a test sketch; both sides same speed."],
                    ["4 - 6", "LiDAR on ESP32: read scans, print nearest obstacle per direction.", "Moving a hand around the car changes the right direction's distance."],
                    ["7 - 9", "MaixCAM: person detection + tracking + pairing; UART to ESP32.", "ESP32 prints your bearing; the locked ID survives another person walking past."],
                    ["10 - 13", "Follow logic in front (camera + LiDAR distance).", "Follows you down a corridor at 0.8 m and stops when you stop."],
                    ["14 - 17", "Any-direction: LiDAR leg tracking when out of camera view; SEARCH state.", "Walk a full circle around the car - it turns and keeps following."],
                    ["18 - 21", "Obstacle avoidance + safety tuning.", "Goes around a box and chair legs; stops for a foot in front; 15 min run without help."]],
                   [16 * mm, 84 * mm, 74 * mm]))
    s.append(Paragraph("Common problems", H2))
    s.append(table([["Problem", "Fix"],
                    ["Car follows a chair leg / table leg", "Only accept clusters that were matched to the camera at least once; reject clusters that do not move for 5 s."],
                    ["Loses you in a crowd", "Keep the camera ID lock; require the camera to confirm before switching to a new LiDAR cluster."],
                    ["LiDAR sees the car itself", "Mask the angles where the camera and standoffs sit (ignore points closer than 12 cm)."],
                    ["Zig-zag steering", "Lower turn gain, add a +-5 deg dead-band, smooth the bearing with a small low-pass filter."],
                    ["ESP32 resets when motors start", "Separate wires from the battery to TB6612 and to the buck; add a 470 uF capacitor at the buck input."],
                    ["TT motors too weak for carpet / load", "Upgrade later to 2-4 JGB37-520 encoder motors (~" + R + " 1,650 - 1,800 each on Amazon.in)."]],
                   [52 * mm, 122 * mm]))
    s.append(Paragraph("From prototype to product", H2))
    s += bl(["Replace the acrylic kit with a custom PCB (ESP32-S3 + motor driver + power on one board) and an injection-moulded or sheet-metal body.",
             "If the product needs reliable 'who' in crowds, add UWB (tag + 3 anchors) once you can buy modules in volume at lower cost.",
             "Move to ROS 2 (micro-ROS on the ESP32 or a small Linux board) when you need mapping and smarter path planning."])
    s.append(Spacer(1, 4 * mm))
    s.append(Paragraph("Sources: Amazon.in product and search pages listed above (prices seen 7 Dec 2026); Sipeed MaixPy docs (YOLO, object tracking); "
                       "Slamtec RPLIDAR C1 documentation and SDK.", SM))
    doc.build(s, onFirstPage=footer, onLaterPages=footer)
    print("wrote", os.path.abspath(OUT))


if __name__ == "__main__":
    build()
