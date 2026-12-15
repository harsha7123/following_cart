import os
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Image, Table, TableStyle, Preformatted, KeepTogether
from reportlab.lib.utils import ImageReader

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "Toy_Car_Tag_Follower_Build_Guide.pdf")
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
R = "Rs."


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
    c.drawString(18 * mm, 10 * mm, "Toy-Car Tag Follower - prototype build guide (Dec 2026)")
    c.drawRightString(A4[0] - 18 * mm, 10 * mm, f"Page {d.page}"); c.restoreState()


SHOP = [
    ("<b>Sipeed MaixCAM</b> AI camera (1 TOPS NPU, Linux + Python)", "Finds YOUR tag, its direction and distance, on the camera itself", "1", "14,519", dp("B0D45LXHMD")),
    ("<b>ESP32-S3 N16R8</b> dev board (ROBODUINO)", "Runs the follow logic, motors and safety", "1", "879", dp("B0H6N9FT62")),
    ("<b>Robocraze 4WD robot car chassis kit</b>", "The toy-car body: plates, 4 TT motors, wheels, encoder discs", "1", "729", dp("B077GNR6WQ")),
    ("<b>TB6612FNG</b> dual motor driver", "Drives left and right motors", "1", "219", dp("B07ZFB6MTZ")),
    ("LM393 IR slot speed sensor", "Wheel speed, so it drives straight", "2", "~150", srch("LM393 speed sensor module encoder")),
    ("<b>VL53L1X</b> laser distance sensor, 2-pack (FlyRobo)", "Obstacles front-left / front-right, up to 4 m", "1 pack", "1,825", dp("B0DDPHNW5Q")),
    ("HC-SR04 ultrasonic sensor", "Front-centre: glass and low objects", "1", "~100", srch("HC-SR04 ultrasonic sensor")),
    ("2S 7.4 V 2200 mAh LiPo battery", "~1 - 1.5 h of driving", "1", "~1,000 - 1,500", srch("2S 7.4V 2200mAh lipo battery")),
    ("Electrobot B3 Pro LiPo charger", "Safe balance charging", "1", "499", dp("B0F67C28LD")),
    ("XL4015 5 A buck converter (Robocraze)", "7.4 V -> 5.1 V for camera, ESP32, sensors", "1", "~130 - 360", dp("B08DXCW5NK")),
    ("Rocker switch + inline fuse holder + 5 A fuse", "Power switch and protection", "1 set", "~150", srch("inline blade fuse holder 5A")),
    ("M3 brass standoff kit", "Camera post + board mounting (no 3D printing)", "1", "~300", srch("M3 brass standoff kit")),
    ("Jumper wires, small perfboard, JST/XT60 connectors", "Wiring", "1 set", "~400", srch("jumper wires male female 40 pin")),
    ("Resistor kit (1k, 2k, 100k, 47k)", "Ultrasonic echo + battery-sense dividers", "1", "~150", srch("resistor kit 1k 2k")),
    ("MicroSD 32 GB (if not included) + 2 USB-C data cables", "MaixCAM OS + programming", "1 + 2", "~550", srch("sandisk 32gb microsd")),
    ("ID-card holder with lanyard / clip (pack)", "Holds the printed tag badges", "1", "~150", srch("id card holder lanyard pack")),
    ("Small plastic tray / pencil box", "The 'cart' on top", "1", "~200", srch("small plastic storage box organizer")),
]


def build():
    doc = SimpleDocTemplate(OUT, pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm, topMargin=16 * mm, bottomMargin=18 * mm,
                            title="Toy-Car Tag Follower - prototype build guide")
    FW = A4[0] - 36 * mm
    s = [Paragraph("Toy-Car Tag Follower<br/>Prototype Build Guide", H1), Spacer(1, 2 * mm),
         Paragraph("A small toy-car robot that follows <b>only the person wearing its tag</b> - forward, around turns and back "
                   "the other way (U-turn) - using one forward-facing AI camera, no 360 deg sensor. Every part is on Amazon.in, no 3D printer needed. "
                   "Total about " + R + " 22,500 (~US$255), well under the US$500 budget.", TAG)]
    s.append(Paragraph("The idea in one picture", H2))
    s.append(img("car.png", FW))
    s.append(Paragraph("Why this is the best way for your prototype", H2))
    s.append(table([["Option", "Follows only the tag holder?", "Direction + distance", "On Amazon.in, in budget?", "Verdict"],
                    ["<b>AI camera + printed AprilTag badge</b>", "Yes - only one tag ID", "Yes, from one camera", "Yes (~" + R + " 22,500 total)", "<b>Best for this prototype</b>"],
                    ["UWB tag + 2 anchors (radio)", "Yes", "Yes, even if the tag is hidden", "No - modules list at ~" + R + " 8,600 - 14,400 each or are out of stock", "Best for the final product (phase 2)"],
                    ["Camera + person AI (no tag)", "Hard - may follow anyone", "Yes", "Yes", "Not what you want"],
                    ["Bluetooth phone/beacon signal", "Yes", "Distance only, very noisy", "Yes", "Not accurate enough to steer"],
                    ["IR beacon", "Yes", "Rough direction", "Yes", "Fails in sunlight"]],
                   [38 * mm, 32 * mm, 32 * mm, 42 * mm, 30 * mm]))
    s.append(Paragraph("An AprilTag is a printed square code (like a QR code) built for robots. The camera reads its <b>ID</b> (so it ignores "
                       "everyone else), its <b>position in the image</b> (left/right = which way to steer) and its <b>size</b> (= how far away). "
                       "The MaixCAM detects AprilTags on the device, so no phone, cloud or laptop is needed.", B))
    s.append(PageBreak())

    s.append(Paragraph("1. How it follows forward and through a U-turn", PT))
    s.append(img("uturn.png", FW))
    s += bl(["<b>Forward:</b> tag in view -> drive to keep ~1 m behind, steer to keep the tag in the centre of the image.",
             "<b>Person stops or turns to face the car:</b> the front badge is seen, distance drops below 0.8 m -> the car stops and keeps facing them.",
             "<b>Person walks back past the car:</b> the tag leaves the image on one side. The car remembers that side.",
             "<b>U-turn:</b> the car spins in place toward that side until it sees the tag again (now the back badge), then follows. No 360 deg sensor is needed because the car always turns toward where you went.",
             "<b>Wear two badges with the same ID</b> (chest and back), or one on a bag strap that is visible from front and back."])
    s.append(img("logic.png", FW))
    s.append(PageBreak())

    s.append(Paragraph("2. Shopping list - Amazon.in", PT))
    s.append(Paragraph("Prices from Amazon.in listings seen on 7 Dec 2026; they change daily. Where one reliable listing was not found the link opens an "
                       "Amazon.in search - pick a well-rated, fast-delivery item. Links are clickable.", TAG))
    rows = [["Part", "Why you need it", "Qty", "Approx. " + R, "Link"]] + [list(r) for r in SHOP]
    s.append(table(rows, [52 * mm, 56 * mm, 11 * mm, 24 * mm, 31 * mm]))
    s.append(Spacer(1, 3 * mm))
    s.append(table([["Total", "Approx. " + R, "Notes"],
                    ["<b>Recommended build</b>", "<b>~22,000 - 23,500</b>", "About US$250 - 270; leaves room for spares or the upgrades below"],
                    ["Cheaper camera option", "~12,000 - 18,000", "DFRobot HuskyLens (" + dp("B085NL4XCB", "listing") + ", ~" + R + " 4,500 - 10,000) in its 'Tag Recognition' mode instead of MaixCAM. Easier, but lower resolution = shorter range."],
                    ["Stronger motors (optional)", "+ ~7,000", "4x JGB37-520 encoder motors (~" + R + " 1,650 - 1,800 each) if the TT motors struggle on carpet or with a load"],
                    ["Badges", "~50", "Print 2 copies of the same AprilTag at any print shop, ~12 - 15 cm square, laminate"]],
                   [40 * mm, 32 * mm, 102 * mm]))
    s.append(Paragraph("Tools: small screwdriver set, soldering iron, wire stripper, multimeter, double-sided foam tape, zip ties, hot glue gun.", B))
    s.append(PageBreak())

    s.append(Paragraph("3. Wiring", PT))
    s.append(img("system.png", FW))
    s.append(table([["From", "To ESP32-S3 pin", "Notes"],
                    ["TB6612: PWMA, AIN1, AIN2 / PWMB, BIN1, BIN2, STBY", "4, 5, 6 / 7, 15, 16, 17", "Left 2 motors in parallel on A, right 2 on B"],
                    ["TB6612: VM / VCC / GND", "Battery 7.4 V (after fuse) / 3.3 V / GND", ""],
                    ["MaixCAM UART TX, RX, GND", "RX 11, TX 12, GND", "115200 baud; power MaixCAM from the 5 V buck"],
                    ["2x VL53L1X: SDA, SCL, XSHUT", "8, 9, XSHUT 38 / 39", "Start one at a time and give the second a new I2C address"],
                    ["HC-SR04 TRIG / ECHO", "13 / 14", "ECHO through a 1k + 2k divider (5 V -> 3.3 V)"],
                    ["LM393 speed sensors (left, right)", "18, 10", "Powered from 3.3 V"],
                    ["Button (start / stop)", "42 to GND", "Internal pull-up"],
                    ["Battery sense (100k / 47k divider)", "1 (ADC)", "Stop + beep below 6.8 V"]],
                   [62 * mm, 52 * mm, 60 * mm]))
    s.append(Paragraph("Set the XL4015 to 5.1 V with a multimeter before connecting anything. Avoid GPIO 35-37 (PSRAM on N16R8) and boot pins 0, 3, 45, 46.", B))
    s.append(Paragraph("<b>LiPo safety:</b> charge only with the balance charger, on a non-flammable surface, never unattended; stop using a swollen battery; "
                       "do not run it below 3.3 V per cell; put the 5 A fuse right at the battery positive lead.", WARN))
    s.append(Paragraph("4. Assembly (no 3D printer)", H2))
    s += nl(["Build the 4WD kit as its manual shows; fit encoder discs on the two rear motors and the LM393 sensors around them.",
             "Lower plate: battery (Velcro strap), TB6612 and XL4015 on foam tape, switch + fuse.",
             "Upper plate: ESP32-S3 on a small perfboard at the rear, cargo tray on top of the rear half.",
             "Camera post: stack M3 brass standoffs ~70-80 mm at the front centre; screw or tape the MaixCAM on top, facing forward and tilted up ~10-15 deg so it sees a badge at chest height from 1 - 4 m.",
             "Front bumper area: VL53L1X sensors angled ~20 deg left and right, HC-SR04 in the middle, low (~5 cm). Hot glue or zip ties.",
             "Label every wire, check voltages with the multimeter, then plug in the boards."])
    s.append(PageBreak())

    s.append(Paragraph("5. Software", PT))
    s.append(Paragraph("On the MaixCAM (Python, MaixPy)", H2))
    s += bl(["Flash the MaixPy image to the microSD and open MaixVision on your PC (Sipeed docs).",
             "Print tag family <b>tag36h11</b>, e.g. ID 7, from the AprilRobotics image set. Use the same ID on both badges.",
             "<b>Calibrate distance once:</b> hold the badge 50 cm from the camera, read its width in pixels w<sub>0</sub>; then K = 500 x w<sub>0</sub> and distance (mm) = K / w. "
             "(This is the method shown in the MaixPy AprilTag docs.)",
             "<b>Calibrate direction once:</b> move the badge to the image edge, measure the real angle -> that is half the camera's field of view (HFOV). bearing = (cx - 0.5) x HFOV."])
    s.append(Preformatted('''# sketch - check exact names in the MaixPy AprilTag + UART docs for your version
from maix import camera, image, uart, app
MY_ID, K = 7, 500 * 43            # K from your own 50 cm calibration
cam = camera.Camera(320, 240)
ser = uart.UART(PORT, 115200)     # set the UART pins with maix.pinmap first
while not app.need_exit():
    img = cam.read()
    tags = [t for t in img.find_apriltags() if t.id() == MY_ID]
    if tags:
        t = max(tags, key=lambda t: t.w())          # nearest badge
        ser.write_str(f"T,{t.cx()/320:.3f},{K/t.w():.0f}\\n")   # centre 0..1, distance mm
    else:
        ser.write_str("N\\n")''', CODE))
    s.append(Paragraph("On the ESP32-S3 (Arduino / PlatformIO)", H2))
    s.append(Preformatted('''every 50 ms:
  read UART line -> tag_seen, cx (0..1), dist_mm ; read ToF L/R and ultrasonic
  if button or battery low or any sensor < 150 mm:            stop(); state = STOP
  if tag_seen:
      last_side = (cx < 0.5) ? LEFT : RIGHT ;  lost_time = 0
      bearing = (cx - 0.5) * HFOV
      if dist < 800:     v = 0                                   # HOLD: too close, wait
      else:              v = min(0.6 * (dist - 1000)/1000 + 0.15, VMAX)   # VMAX ~0.5 m/s
      w = 2.0 * bearing                                          # steer to centre the tag
      if front obstacle < 350 mm:                                # simple avoidance
          w = (tofL > tofR) ? +TURN : -TURN ;  v = 0.15
      drive(v, w)                                                # wheel PI loop uses encoders
  else:
      lost_time += 50
      if lost_time < 300:   keep last command, slowing down      # short blink, e.g. tag tilted
      elif lost_time < 8000: spin in place toward last_side        # SEARCH = the U-turn
      else:                  stop(); beep()''', CODE))
    s.append(Paragraph("GitHub repositories and docs", H2))
    s.append(table([["Repository / doc", "Use", "Status (checked Dec 2026)"],
                    [a("https://github.com/sipeed/MaixPy", "github.com/sipeed/MaixPy"), "MaixCAM Python SDK and examples", "~880 stars, active"],
                    [a("https://wiki.sipeed.com/maixpy/doc/en/vision/apriltag.html", "MaixPy AprilTag docs"), "Tag detection + distance calibration method", "Official docs"],
                    [a("https://github.com/AprilRobotics/apriltag-imgs", "github.com/AprilRobotics/apriltag-imgs"), "Ready-to-print tag36h11 images", "~630 stars"],
                    [a("https://github.com/pololu/vl53l1x-arduino", "github.com/pololu/vl53l1x-arduino"), "VL53L1X Arduino library (works on ESP32)", "~180 stars"],
                    [a("https://github.com/jremington/UWB-Indoor-Localization_Arduino", "github.com/jremington/UWB-Indoor-Localization_Arduino"), "Phase 2 reference: UWB ranging code for ESP32 + DW1000", "~260 stars"]],
                   [72 * mm, 68 * mm, 34 * mm]))
    s.append(PageBreak())

    s.append(Paragraph("6. Build and test plan (about 2 weeks)", PT))
    s.append(table([["Days", "Work", "Done when..."],
                    ["1 - 3", "Parts arrive; build chassis; wire power, TB6612, encoders.", "Test sketch drives forward, back and spins; both sides same speed."],
                    ["4 - 5", "MaixCAM: AprilTag detection, distance + direction calibration, UART to ESP32.", "ESP32 prints the right side and distance within ~10 cm at 1 - 3 m."],
                    ["6 - 8", "FOLLOW + HOLD states.", "Follows you down a corridor at ~1 m and stops when you stop."],
                    ["9 - 10", "SEARCH (U-turn) state.", "Walk back past the car on either side - it turns around and follows again."],
                    ["11 - 13", "Obstacle sensors + avoidance + safety.", "Goes around a box; stops for a foot; ignores another person's tag ID."],
                    ["14", "Tuning + demo run", "10 minutes of following through a room, including 3 U-turns, without touching it."]],
                   [16 * mm, 84 * mm, 74 * mm]))
    s.append(Paragraph("Common problems", H2))
    s.append(table([["Problem", "Fix"],
                    ["Tag not detected beyond ~2 - 3 m", "Print it bigger (15 - 20 cm), add light, raise camera resolution, keep the badge flat (laminated card)."],
                    ["Loses the tag when you turn sideways", "Wear front + back badges; let the car keep its last command for ~0.3 s before searching."],
                    ["Car spins the wrong way in SEARCH", "Check last_side sign and the camera's left/right (image may be mirrored)."],
                    ["Zig-zag steering", "Lower the turn gain, add +-3 deg dead-band, smooth the bearing (average last 3 readings)."],
                    ["ESP32 resets when motors start", "Separate wires battery->TB6612 and battery->buck; 470 uF capacitor at buck input."],
                    ["Strong sunlight / dark room", "Camera needs normal light; for outdoor/dark use, move to UWB in phase 2."]],
                   [52 * mm, 122 * mm]))
    s.append(Paragraph("Phase 2: from prototype to product", H2))
    s += bl(["<b>Swap the printed tag for a UWB tag</b> (a small radio badge in the pocket): it works when the tag is hidden, in the dark and in crowds - "
             "this is how commercial follow-me suitcases and golf trolleys work. Two UWB anchors on the car give distance + left/right; "
             "the same follow logic and U-turn search still apply. Source UWB modules from an electronics distributor in volume - Amazon.in listings are currently "
             "expensive or out of stock.",
             "Keep the camera for obstacle detection, or replace the ToF sensors with a small depth sensor.",
             "Custom PCB (ESP32-S3 + motor driver + power) and a moulded body for the product version."])
    s.append(Spacer(1, 3 * mm))
    s.append(Paragraph("Sources: Amazon.in product and search pages listed above (seen 7 Dec 2026); Sipeed MaixPy AprilTag docs; "
                       "AprilRobotics apriltag-imgs; Pololu VL53L1X library; UWB follow-robot projects (Hackaday, UIUC ECE445).", SM))
    doc.build(s, onFirstPage=footer, onLaterPages=footer)
    print("wrote", os.path.abspath(OUT))


if __name__ == "__main__":
    build()
