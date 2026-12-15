import os
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, PageBreak, Image, Table,
                                TableStyle, KeepTogether, Preformatted)
from reportlab.lib.utils import ImageReader

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "Follow_Me_Cart_Prototype_Build_Guide.pdf")
NAVY, TEAL, GREY, LIGHT, RED = (colors.HexColor(c) for c in ("#0f3d5e", "#1f8a70", "#555555", "#eef4f8", "#c62828"))

ss = getSampleStyleSheet()
H1 = ParagraphStyle("H1", parent=ss["Title"], fontSize=24, leading=29, textColor=NAVY, alignment=0)
PT = ParagraphStyle("PT", parent=ss["Title"], fontSize=17, leading=21, textColor=NAVY, alignment=0, spaceAfter=4)
H2 = ParagraphStyle("H2", parent=ss["Heading2"], fontSize=12, leading=15, textColor=TEAL, spaceBefore=8, spaceAfter=3)
TAG = ParagraphStyle("TAG", parent=ss["Normal"], fontSize=9.5, textColor=GREY, leading=13, spaceAfter=6)
B = ParagraphStyle("B", parent=ss["Normal"], fontSize=9.4, leading=13.2, spaceAfter=4)
BUL = ParagraphStyle("BUL", parent=B, leftIndent=12, bulletIndent=2, spaceAfter=2)
SM = ParagraphStyle("SM", parent=B, fontSize=8.2, leading=10.6, spaceAfter=0)
SMB = ParagraphStyle("SMB", parent=SM, fontName="Helvetica-Bold", textColor=colors.white)
CODE = ParagraphStyle("CODE", parent=ss["Code"], fontSize=7.6, leading=9.6, backColor=colors.HexColor("#f4f6f8"),
                      borderColor=colors.HexColor("#d0d7de"), borderWidth=0.5, borderPadding=5, leftIndent=4, spaceBefore=4, spaceAfter=8)
WARN = ParagraphStyle("WARN", parent=B, backColor=colors.HexColor("#fdecea"), borderColor=RED, borderWidth=0.6,
                      borderPadding=6, spaceBefore=6, spaceAfter=8)


def bl(items):
    return [Paragraph(i, BUL, bulletText="-") for i in items]


def nl(items):
    return [Paragraph(f"{n+1}. {t}", BUL) for n, t in enumerate(items)]


def link(u, text=None):
    return f'<link href="https://{u}" color="#1a5fb4"><u>{text or u}</u></link>'


def table(rows, widths):
    data = [[Paragraph(c, SMB if r == 0 else SM) for c in row] for r, row in enumerate(rows)]
    t = Table(data, colWidths=widths, repeatRows=1)
    t.setStyle(TableStyle([("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#b8c4cc")), ("VALIGN", (0, 0), (-1, -1), "TOP"),
                           ("BACKGROUND", (0, 0), (-1, 0), NAVY), ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT]),
                           ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3)]))
    return t


def img(name, width):
    p = os.path.join(HERE, "img", name)
    w, h = ImageReader(p).getSize()
    return Image(p, width=width, height=width * h / w)


def code(txt):
    return Preformatted(txt.strip("\n"), CODE)


def footer(c, d):
    c.saveState(); c.setFont("Helvetica", 8); c.setFillColor(GREY)
    c.drawString(18 * mm, 10 * mm, "Follow-Me Cart - Prototype Build Guide (Dec 2026)")
    c.drawRightString(A4[0] - 18 * mm, 10 * mm, f"Page {d.page}"); c.restoreState()


def build():
    doc = SimpleDocTemplate(OUT, pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm, topMargin=16 * mm, bottomMargin=18 * mm,
                            title="Follow-Me Cart - Prototype Build Guide")
    FW = A4[0] - 36 * mm
    s = []

    # ------------------------------------------------------------ 1. overview
    s += [Paragraph("Follow-Me Cart<br/>Prototype Build Guide", H1), Spacer(1, 3 * mm),
          Paragraph("An edge-AI cart that locks onto one person, follows them in any direction, and steers around or stops for "
                    "obstacles. Uses only parts you can buy - <b>no 3D printer needed</b>.", TAG)]
    s.append(Paragraph("Prototype targets", H2))
    s.append(table([["Spec", "Target"],
                    ["Follow distance", "1.2 m behind the person (adjustable 0.8 - 3 m)"],
                    ["Direction", "360 deg - person can walk ahead, sideways or behind the cart"],
                    ["Speed", "Walking pace, capped at 1.2 m/s (start testing at 0.5 m/s)"],
                    ["Payload", "~30 kg prototype target (hoverboard motors are made for riders; frame and casters are the limit)"],
                    ["Obstacles", "Slows, steers around and hard-stops at < 35 cm; bumper stop on contact"],
                    ["Who it follows", "Only the person wearing the UWB tag (no confusion in crowds)"],
                    ["Runtime", "~3 - 4 h on a standard 36 V hoverboard pack (depends on load)"],
                    ["Safety", "Hardware E-stop, tag-lost stop, speed limit, low-level ultrasonic + bumper"]],
                   [40 * mm, 134 * mm]))
    s.append(Paragraph("Why this design is the best choice for a prototype", H2))
    s += bl(["<b>UWB tag + 3 anchors = who and where.</b> Radio ranging works in the dark, through bags and in crowds, and gives a "
             "360 deg position - this is what makes 'follow in any direction' reliable. Commercial golf trolleys use the same idea.",
             "<b>Depth camera with on-board AI = precise.</b> The OAK-D Lite runs a person-detection model on the camera itself and gives each "
             "person's 3D position, so the cart can hold an exact distance and keep following for a moment if the tag reading is noisy.",
             "<b>360 deg LiDAR = obstacle map.</b> Cheap, fast and accurate for walls, poles, people and furniture.",
             "<b>Ultrasonic + bumper = last line of safety</b> for low or glass obstacles LiDAR can miss.",
             "<b>Hoverboard drive = cheapest strong base.</b> Two 350 W hub motors, battery, charger and controller for ~$60-150, "
             "with mature open-source firmware and a ROS 2 driver.",
             "<b>Jetson Orin Nano Super = edge AI brain.</b> Runs ROS 2, Nav2 and the tracker locally - nothing in the cloud."])
    s.append(PageBreak())
    s.append(Paragraph("1. System architecture", PT))
    s.append(img("system.png", FW))
    s.append(Paragraph("How it works in one sentence: the UWB system tells the cart <i>which</i> person to follow and roughly where, the camera "
                       "refines the exact position, a Kalman filter merges both, the planner drives toward a point 1.2 m behind that person "
                       "while the LiDAR costmap keeps it clear of obstacles, and a safety layer can always override everything.", B))
    s.append(img("uwb.png", FW * 0.72))
    s.append(Paragraph("<b>UWB maths:</b> with anchors at known points (x<sub>i</sub>, y<sub>i</sub>) and measured ranges r<sub>i</sub>, solve "
                       "(x - x<sub>i</sub>)<super>2</super> + (y - y<sub>i</sub>)<super>2</super> = r<sub>i</sub><super>2</super> for the tag (x, y) by "
                       "least squares. Bearing = atan2(y, x), distance = sqrt(x<super>2</super> + y<super>2</super>). Two anchors cannot tell front from "
                       "back; three in a triangle can - that is why the design uses three.", B))
    s.append(PageBreak())

    # ------------------------------------------------------------ 2. BOM
    s.append(Paragraph("2. Hardware - best picks and what to buy", PT))
    s.append(Paragraph("Prices are approximate US retail checked in Dec 2026 and change often (NVIDIA raised Jetson prices in Jul 2026; "
                       "Luxonis raised OAK-D Lite to $269 in Jul 2026). Check the live store before ordering.", TAG))
    rows = [["Part", "Best pick", "Why", "Qty", "Approx. $"],
            ["Drive base", "Used/new hoverboard (6.5\" wheels) with a <b>single mainboard</b> (STM32F103RCT6 or GD32F103RCT6)",
             "2x 350 W hub motors, 36 V battery, BMS, charger in one box. Split-board models are NOT supported by the FOC firmware - check before buying.", "1", "60 - 150"],
            ["Firmware flasher", "ST-Link V2 (clone is fine)", "Flash the open FOC firmware onto the hoverboard board", "1", "8 - 15"],
            ["Edge AI computer", "NVIDIA Jetson Orin Nano Super Dev Kit (8 GB)", "67 TOPS, CUDA, runs ROS 2 + Nav2 + tracker comfortably", "1", "~399"],
            ["Storage", "NVMe M.2 SSD 256-512 GB", "Fast, reliable OS disk for the Jetson", "1", "30 - 45"],
            ["Depth AI camera", "Luxonis OAK-D Lite", "Stereo depth + on-camera YOLO person detection with 3D position; ROS 2 driver", "1", "~269"],
            ["LiDAR", "Slamtec RPLIDAR C1 (DTOF, 360 deg, 12 m)", "Cheap, accurate obstacle scan; official ROS 2 driver", "1", "69 - 80"],
            ["UWB ranging", "Makerfabs ESP32 UWB DW3000 boards (3 anchors + 1 tag)", "Arduino code on GitHub, ESP32 built in. Alt: Qorvo DWM3001CDK (~$30 each) if out of stock", "4", "~30 - 45 each"],
            ["Close-range sensors", "JSN-SR04T waterproof ultrasonic", "Low obstacles, glass, kerbs", "3", "~8 each"],
            ["Bumper", "Aluminium angle + 2 lever micro-switches", "Physical contact stop", "1 set", "~10"],
            ["IMU (optional)", "BNO085 breakout", "Better heading when wheels slip", "1", "~25"],
            ["USB-serial", "CP2102 / FTDI 3.3 V adapter", "Jetson <-> hoverboard UART", "1", "~8"],
            ["Power", "Buck 36->19 V 10 A, buck 36->5 V 5 A, 15 A fuse + holder, XT60 connectors, 14 AWG wire", "Clean power for computer and sensors", "1 set", "40 - 60"],
            ["Emergency stop", "Latching mushroom E-stop + 36 V DC contactor/relay (20 A+)", "Cuts motor power instantly", "1", "20 - 35"],
            ["Manual control", "Wireless gamepad (e.g. Logitech F710)", "Drive manually, test, act as dead-man switch", "1", "~40"]]
    s.append(table(rows, [24 * mm, 45 * mm, 69 * mm, 11 * mm, 25 * mm]))
    s.append(Spacer(1, 4 * mm))
    s.append(Paragraph("Mechanical parts - no 3D printing", H2))
    s.append(table([["Part", "What to buy", "Approx. $"],
                    ["Base frame (option A, easiest)", "Steel or plywood flatbed / platform hand trolley, ~60 x 90 cm, with 2 swivel casters at one end", "40 - 70"],
                    ["Base frame (option B)", "2020 or 3030 aluminium extrusion (4 x 60 cm, 2 x 90 cm), corner brackets, T-nuts + 12 mm plywood deck cut at a hardware store", "60 - 90"],
                    ["Motor mounts", "Ready-made 'hoverboard motor axle clamp/bracket' pairs, or 2 steel flat bars + U-bolts per axle", "10 - 20"],
                    ["Front casters", "2x heavy-duty 100 mm swivel casters (if the trolley has none)", "15 - 25"],
                    ["Sensor mast", "1 m length of 2020 extrusion + 2 corner brackets; 1/4\"-20 bolt for the camera; small aluminium plate / L-bracket for the LiDAR", "20 - 30"],
                    ["Electronics box", "IP65 ABS junction box ~250 x 200 x 100 mm + cable glands", "15 - 25"],
                    ["Cargo", "Plastic crate or folding basket bolted / zip-tied to the deck", "10 - 20"],
                    ["Fixings", "M5/M6 bolts, nyloc nuts, washers, rubber pads, zip ties, Velcro, double-sided foam tape", "15 - 20"]],
                   [42 * mm, 108 * mm, 24 * mm]))
    s.append(Spacer(1, 3 * mm))
    s.append(table([["Build", "Total (approx.)", "What changes"],
                    ["<b>Recommended (best)</b>", "<b>$1,150 - 1,450</b>", "Everything above"],
                    ["Budget", "$650 - 850", "Raspberry Pi 5 (8 GB) + AI HAT+ 26 TOPS (~$110-130) instead of Jetson; a USB camera + YOLO on the AI HAT, and LiDAR depth only, instead of OAK-D Lite. Slower and less accurate tracking."]],
                   [38 * mm, 32 * mm, 104 * mm]))
    s.append(Paragraph("Tools you need (no printer): drill + metal bits, hacksaw or angle grinder, screwdrivers, hex keys, spanners, soldering iron, "
                       "multimeter, wire stripper/crimper, heat-shrink, a laptop for flashing.", B))
    s.append(PageBreak())

    # ------------------------------------------------------------ 3. mechanical
    s.append(Paragraph("3. Mechanical build", PT))
    s.append(img("layout.png", FW))
    s += nl(["<b>Strip the hoverboard.</b> Unscrew the shell, unplug and keep: both wheel motors (with hall-sensor cables), the mainboard, the battery pack, the power button and the charger port. Photograph the wiring first.",
             "<b>Prepare the base.</b> Option A: remove the trolley's two fixed wheels; keep the swivel casters at the front. Option B: bolt the extrusion rectangle together and screw the plywood deck on top.",
             "<b>Mount the hub motors at the rear.</b> Hoverboard axles have two flat sides - clamp each axle under the deck with the axle brackets (or flat bar + U-bolts). Make sure both wheels are parallel and at the same height, so the deck sits level on the casters.",
             "<b>Fit the mast</b> at the rear centre with two corner brackets. Bolt the OAK-D Lite on top with its 1/4\"-20 thread, about 90-100 cm high, tilted ~10 deg down.",
             "<b>Fit the LiDAR</b> on a small aluminium plate on a short front post at ~40-45 cm (above the crate so it sees 360 deg; the mast blocks only a small slice behind).",
             "<b>Place UWB anchors</b> on three corners as far apart as possible (A1 rear-left, A2 rear-right, A3 front-right), all at the same height, antennas up, away from metal by 3+ cm (use plastic spacers). Measure their exact positions - you will enter them in software.",
             "<b>Bumper and ultrasonics:</b> bolt an aluminium angle across the front at ~15 cm with two micro-switches behind it; mount three JSN-SR04T sensors (left, centre, right) facing forward-outward.",
             "<b>Electronics box</b> on the mast or deck: Jetson, ESP32 anchor-master, buck converters, fuse, contactor. Drill holes for glands; mount boards on nylon standoffs. Battery goes low on the deck centre (Velcro straps + rubber pad) for stability.",
             "<b>Crate</b> on top, bolted or zip-tied. Mount the red E-stop on the mast where you can reach it while walking."])
    s.append(Paragraph("<b>Tip:</b> keep the centre of gravity low and between the wheels; put heavy cargo near the rear axle.", B))
    s.append(PageBreak())

    # ------------------------------------------------------------ 4. electrical
    s.append(Paragraph("4. Power, wiring and hoverboard firmware", PT))
    s.append(img("wiring.png", FW))
    s.append(Paragraph("Flash the hoverboard with open-source FOC firmware", H2))
    s += nl(["Identify the board: one mainboard with an STM32F103RCT6 or GD32F103RCT6 chip and an SWD header (3.3V, SWCLK, GND, SWDIO).",
             "Connect the ST-Link V2 to the SWD pins. Keep the battery connected and hold the power button while flashing (or bridge the latch) so the board stays powered.",
             "Unlock the chip's read protection once (ST-Link Utility, STM32CubeProgrammer or OpenOCD 'stm32f1x unlock 0').",
             "Clone <b>EFeru/hoverboard-firmware-hack-FOC</b>, open it in VS Code + PlatformIO, choose the <b>VARIANT_USART</b> environment so the board takes speed commands over serial.",
             "In config.h set control type FOC, speed mode, and conservative limits (low max speed / current) for the first tests. Build and upload.",
             "Wire the board's USART sensor connector (TX, RX, GND - 3.3 V logic, <b>do not connect its 15 V pin</b>) to the CP2102 adapter, plug it into the Jetson.",
             "Test with the wheels lifted off the ground first: send small speed commands and check direction and that both wheels stop when commands stop (firmware timeout)."])
    s.append(Paragraph("<b>Safety:</b> lithium hoverboard packs store a lot of energy. Keep the original BMS and charger, add the 15 A fuse right at the battery, "
                       "never short the leads, never charge unattended, and always test with wheels off the ground before driving. "
                       "The E-stop must cut motor power in hardware, not just in software.", WARN))
    s.append(PageBreak())

    # ------------------------------------------------------------ 5. software
    s.append(Paragraph("5. Software stack (ROS 2)", PT))
    s.append(img("software.png", FW))
    s.append(Paragraph("Install and set up", H2))
    s += nl(["Flash <b>JetPack 6</b> (Ubuntu 22.04) to the NVMe SSD with NVIDIA SDK Manager; set the power mode to the highest (MAXN Super).",
             "Install <b>ROS 2 Humble</b>, then create a workspace and clone the repos in the table below.",
             "Upload the UWB code to the 4 ESP32 UWB boards: 1 tag (worn on a belt clip or lanyard), 3 anchors. One anchor (the 'master') polls ranges to the tag and also reads the 3 ultrasonic sensors and bumper switches, then prints one line per cycle over USB, e.g. <font face='Courier'>R,1.84,2.10,1.97,U,120,95,140,B,0</font>.",
             "Calibrate UWB: measure the tag at 1 m and 3 m from each anchor and set the antenna-delay value until the error is under ~10 cm."])
    s.append(code("""
mkdir -p ~/cart_ws/src && cd ~/cart_ws/src
git clone https://github.com/DataBot-Labs/hoverboard_ros2_control.git   # ros2_control hardware interface
git clone https://github.com/Slamtec/sllidar_ros2.git                    # RPLIDAR C1 driver
sudo apt install ros-humble-depthai-ros ros-humble-navigation2 ros-humble-nav2-bringup \\
                 ros-humble-twist-mux ros-humble-teleop-twist-joy ros-humble-robot-localization
cd ~/cart_ws && colcon build --symlink-install && source install/setup.bash
"""))
    s.append(Paragraph("Repositories to use", H2))
    s.append(table([["Repository", "Use it for", "Status (checked Dec 2026)"],
                    [link("github.com/EFeru/hoverboard-firmware-hack-FOC"), "Open FOC firmware for the hoverboard board (USART control)", "~1.9k stars, active"],
                    [link("github.com/DataBot-Labs/hoverboard_ros2_control"), "ROS 2 (Humble/Jazzy) ros2_control interface for hoverboard motors; check its README for the matching firmware protocol", "~80 stars"],
                    [link("github.com/hoverboard-robotics/hoverboard-driver"), "Reference hoverboard ROS driver + firmware protocol", "~135 stars"],
                    [link("github.com/Slamtec/sllidar_ros2"), "RPLIDAR C1 ROS 2 driver (/scan)", "Official"],
                    [link("github.com/luxonis/depthai-ros"), "OAK-D Lite ROS 2 driver, spatial YOLO person detection", "~365 stars, active"],
                    [link("github.com/ros-navigation/navigation2"), "Nav2: costmaps, controllers (MPPI / Regulated Pure Pursuit), dynamic following", "~5.2k stars, active"],
                    [link("github.com/Makerfabs/Makerfabs-ESP32-UWB-DW3000"), "UWB ranging examples for the ESP32 DW3000 boards", "~184 stars"],
                    [link("github.com/orisharabi/unitree-go2-follow-system"), "Reference: UWB + YOLO fusion follow system (on a robot dog)", "Small, 2026"],
                    [link("github.com/hp092/Autonomous-Human-Following-Mobile-Robot"), "Reference: ROS 2 Jazzy camera + LiDAR human follower", "Small, 2026"],
                    [link("github.com/open-edge-platform/edge-ai-suites"), "Reference: Intel ADBSCAN LiDAR 'Follow-me' for ROS 2", "Active"]],
                   [72 * mm, 70 * mm, 32 * mm]))
    s.append(PageBreak())

    # ------------------------------------------------------------ 6. follow logic
    s.append(Paragraph("6. The follow-and-avoid logic you will write", PT))
    s.append(Paragraph("You write three small nodes (Python is fine for a prototype). Everything else comes from the repos above.", TAG))
    s.append(Paragraph("A. uwb_serial_node", H2))
    s.append(Paragraph("Reads the ESP32 lines, solves the anchor trilateration (least squares), publishes the tag position (x, y) in the cart frame "
                       "plus ultrasonic distances and bumper state. Reject jumps over 1 m between 10 Hz updates.", B))
    s.append(Paragraph("B. target_tracker", H2))
    s += bl(["Constant-velocity Kalman filter on the person's (x, y, vx, vy).",
             "UWB updates every cycle (larger noise, ~0.1-0.2 m). Camera people detections update it only when a detection lies within ~0.7 m of the UWB estimate - this is how the cart ignores other people.",
             "If the camera loses the person (they walk behind the cart), UWB alone keeps the track alive; if UWB drops out, the camera alone holds it for up to ~2 s."])
    s.append(Paragraph("C. follow_controller (start simple, then upgrade)", H2))
    s.append(code("""
STATES: IDLE -> LOCKED -> FOLLOW <-> AVOID -> SEARCH -> STOP

every 50 ms:
  if estop or bumper or ultrasonic < 0.30 m:      publish zero; state = STOP
  if no target update for > 0.5 s:                publish zero; (> 3 s -> SEARCH: turn slowly toward last bearing)
  d, th = distance, bearing of person (cart frame)
  if |th| > 60 deg:   v = 0;  w = clamp(1.2*th, +-1.2)          # person beside/behind -> turn in place first
  elif d < 1.0 m:     v = 0;  w = clamp(1.0*th, +-0.8)          # close enough, just face them
  else:               v = clamp(0.8*(d - 1.2), 0, VMAX)          # VMAX 0.5 m/s at first, later 1.2
                      w = clamp(1.5*th, +-1.5)
  # obstacle avoidance (vector-field histogram, simplified):
  free_dirs = headings in /scan with no obstacle closer than 1.5 m (cart width + 15 cm margin)
  if obstacle in path: th_goal = free heading closest to th;  w = clamp(1.5*th_goal, +-1.5);  state = AVOID
  v = v * min(1, (nearest_obstacle - 0.35) / 1.0)                 # slow down near anything
  publish (v, w) -> twist_mux -> diff_drive
"""))
    s.append(Paragraph("<b>Upgrade (phase 2):</b> replace the hand-written controller with <b>Nav2</b>: a rolling-window local costmap from LiDAR + "
                       "OAK-D depth, the MPPI or Regulated Pure Pursuit controller, and a goal 1.2 m behind the person updated ~5 times a second "
                       "(see Nav2's dynamic object following tutorial). This handles corners, narrow gaps and moving people much more smoothly.", B))
    s.append(Paragraph("Safety layer (twist_mux priorities)", H2))
    s.append(table([["Priority", "Source", "Behaviour"],
                    ["1 (highest)", "Hardware E-stop", "Motor power physically cut"],
                    ["2", "Bumper / ultrasonic < 30 cm / tag button", "Zero velocity until cleared"],
                    ["3", "Gamepad (hold deadman button)", "Manual drive - overrides following"],
                    ["4", "follow_controller", "Normal autonomous following"],
                    ["Watchdog", "Firmware + twist_mux timeouts", "Wheels stop if commands stop for > 0.3 s"]],
                   [28 * mm, 70 * mm, 76 * mm]))
    s.append(PageBreak())

    # ------------------------------------------------------------ 7. plan
    s.append(Paragraph("7. Build plan, step by step", PT))
    s.append(table([["Phase", "Work", "Done when..."],
                    ["Week 1 - Drive base", "Buy parts. Strip hoverboard, flash FOC firmware, build frame, mount motors and casters, wire battery + fuse + E-stop.",
                     "Cart drives with the gamepad via a simple serial script; E-stop cuts the motors."],
                    ["Week 2 - Computer + ROS 2", "JetPack + ROS 2 on Jetson; hoverboard_ros2_control + diff_drive; teleop through ROS; odometry check.",
                     "Drive 5 m straight by command; odometry error < 5%."],
                    ["Week 3 - Sensors", "Mount and bring up LiDAR, OAK-D Lite, UWB (calibrate), ultrasonics, bumper. View all in RViz.",
                     "Tag position in RViz matches tape-measure within ~15 cm; person boxes visible."],
                    ["Week 4 - Following", "Write uwb_serial_node, target_tracker, follow_controller. Test in an empty hall at 0.5 m/s.",
                     "Follows you around a 10 m loop and in a circle around itself; stops when tag removed."],
                    ["Week 5 - Avoidance + tuning", "Add scan-based avoidance (then Nav2), tune gains, raise speed step by step, load test with 10/20/30 kg.",
                     "Passes chairs/boxes in a corridor, stops for a person stepping in front, 30 min run without intervention."]],
                   [32 * mm, 82 * mm, 60 * mm]))
    s.append(Paragraph("Test checklist before every run", H2))
    s += bl(["E-stop pressed -> motors dead? Released -> needs a deliberate restart?",
             "Wheels lifted: commands stop -> wheels stop within 0.3 s?",
             "Tag switched off -> cart stops within 0.5 s?",
             "Hand in front of bumper / ultrasonic -> stops?",
             "Speed limit set for this test? A second person holds the E-stop or gamepad?",
             "Test area clear of children, pets, stairs and roads."])
    s.append(Paragraph("Common problems and fixes", H2))
    s.append(table([["Problem", "Fix"],
                    ["UWB position jumps", "Calibrate antenna delay; keep anchors away from metal and the battery; median-filter ranges; reject outliers."],
                    ["Cart follows the wrong person", "Tighten the camera-UWB association gate (0.5 m); require UWB to confirm before switching targets."],
                    ["Wobbly / oscillating steering", "Lower the angular gain; add a small deadband (+-5 deg); limit angular acceleration."],
                    ["Hoverboard beeps / cuts out", "Battery low or over-current limit hit - raise current limit carefully or reduce load/acceleration."],
                    ["LiDAR sees the cart itself", "Add a scan footprint filter (laser_filters box filter) for the mast and crate edges."],
                    ["Jetson resets when motors start", "Separate buck converter, thicker ground wires, add a capacitor at the buck input."]],
                   [48 * mm, 126 * mm]))
    s.append(PageBreak())

    # ------------------------------------------------------------ sources
    s.append(Paragraph("Sources and references", PT))
    src = [("www.cnx-software.com/2026/07/22/nvidia-increases-the-price-of-jetson-modules-and-devkits-by-up-to-101/", "Jetson price increase (Jul 2026)"),
           ("shop.luxonis.com/pages/pricing-change-oak-lite-oak-1", "OAK-D Lite price change (Jul 2026)"),
           ("www.dfrobot.com/product-2803.html", "RPLIDAR C1 listing"),
           ("makerfabs.com/esp32-uwb-dw3000.html", "Makerfabs ESP32 UWB DW3000"),
           ("www.qorvo.com/products/p/DWM3001CDK", "Qorvo DWM3001CDK UWB kit"),
           ("www.raspberrypi.com/products/ai-hat/", "Raspberry Pi AI HAT+ (budget option)"),
           ("github.com/EFeru/hoverboard-firmware-hack-FOC", "Hoverboard FOC firmware"),
           ("github.com/DataBot-Labs/hoverboard_ros2_control", "Hoverboard ROS 2 control"),
           ("github.com/ros-navigation/navigation2", "Nav2"),
           ("github.com/luxonis/depthai-ros", "DepthAI ROS"),
           ("github.com/Slamtec/sllidar_ros2", "Slamtec ROS 2 driver"),
           ("docs.openedgeplatform.intel.com/dev/edge-ai-suites/robotics-ai-suite/robotics/dev_guide/tutorials_amr/navigation/follow_me/index.html", "Intel Follow-me tutorial"),
           ("store.foxtech.com/human-following-robot/", "Commercial follow carts (for comparison)"),
           ("piaggiofastforward.com/shop/gitamini", "gitamini (commercial benchmark)")]
    s += [Paragraph(f"{t}: {link(u)}", SM) for u, t in src]
    doc.build(s, onFirstPage=footer, onLaterPages=footer)
    print("wrote", os.path.abspath(OUT))


if __name__ == "__main__":
    build()
