"""Diagrams for the follow-me cart build guide."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle, Circle, Polygon, FancyArrowPatch, Wedge

OUT = os.path.join(os.path.dirname(__file__), "img")
os.makedirs(OUT, exist_ok=True)

NAVY, TEAL, ORANGE, RED, GREY, GREEN, PURPLE, BLUE = "#0f3d5e", "#1f8a70", "#e08a1e", "#d64545", "#7a8691", "#2e7d4f", "#7e57c2", "#1e88e5"


def box(ax, x, y, w, h, title, sub="", fc="#eef4f8", ec=NAVY, tc=NAVY, fs=8):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.12", fc=fc, ec=ec, lw=1.3))
    ax.text(x + w / 2, y + h / 2 + (0.16 if sub else 0), title, ha="center", va="center", fontsize=fs, fontweight="bold", color=tc)
    if sub:
        ax.text(x + w / 2, y + h / 2 - 0.2, sub, ha="center", va="center", fontsize=6.0, color="#333")


def arrow(ax, a, b, label="", color=GREY, lw=1.4, ls="-", fs=6.8, off=(0, 0.1)):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle="-|>", mutation_scale=11, color=color, lw=lw, linestyle=ls))
    if label:
        ax.text((a[0] + b[0]) / 2 + off[0], (a[1] + b[1]) / 2 + off[1], label, fontsize=fs, color=color, ha="center")


def save(fig, name):
    fig.savefig(os.path.join(OUT, name), bbox_inches="tight", pad_inches=0.08, facecolor="white", dpi=200)
    plt.close(fig)


# 1 ---------------------------------------------------------------- system block diagram
def system():
    fig, ax = plt.subplots(figsize=(9, 5.6))
    ax.set_xlim(0, 13); ax.set_ylim(0, 8.2); ax.axis("off")
    ax.text(0.1, 7.95, "System architecture - sense, think, act", fontsize=13, fontweight="bold", color=NAVY, va="top")
    # sensors
    ax.text(1.4, 7.1, "SENSE", fontsize=9, fontweight="bold", color=TEAL, ha="center")
    box(ax, 0.2, 5.75, 2.5, 1.05, "UWB tag (worn)", "who to follow + distance", fc="#f3eefc", ec=PURPLE, tc=PURPLE)
    box(ax, 0.2, 4.45, 2.5, 1.05, "3x UWB anchors", "on cart -> 360 deg bearing", fc="#f3eefc", ec=PURPLE, tc=PURPLE)
    box(ax, 0.2, 3.15, 2.5, 1.05, "OAK-D Lite camera", "person AI + stereo depth", fc="#e8f1fd", ec=BLUE, tc=BLUE)
    box(ax, 0.2, 1.85, 2.5, 1.05, "RPLIDAR C1", "360 deg obstacle scan, 12 m", fc="#e8f1fd", ec=BLUE, tc=BLUE)
    box(ax, 0.2, 0.55, 2.5, 1.05, "Ultrasonic + bumper", "close-range safety", fc="#fdecea", ec=RED, tc=RED)
    # esp32
    box(ax, 3.4, 4.5, 2.1, 1.4, "ESP32 UWB", "anchor master\n+ ultrasonics", fc="#fff6e8", ec=ORANGE, tc=ORANGE)
    arrow(ax, (2.7, 6.25), (3.4, 5.5), "", PURPLE)
    ax.text(3.3, 6.3, "UWB radio", fontsize=6.5, color=PURPLE)
    arrow(ax, (2.7, 4.95), (3.4, 5.0), "", PURPLE)
    arrow(ax, (2.7, 1.1), (3.6, 4.5), "GPIO", RED, off=(-0.2, 0))
    # jetson
    ax.text(7.6, 7.1, "THINK (edge AI)", fontsize=9, fontweight="bold", color=TEAL, ha="center")
    ax.add_patch(FancyBboxPatch((6.1, 1.0), 3.1, 5.8, boxstyle="round,pad=0.02,rounding_size=0.15", fc="#f2f8f5", ec=TEAL, lw=1.6))
    ax.text(7.65, 6.45, "Jetson Orin Nano Super", fontsize=8.5, fontweight="bold", color=TEAL, ha="center")
    ax.text(7.65, 6.12, "ROS 2 Humble  |  JetPack 6", fontsize=7, color="#333", ha="center")
    for i, (t, s) in enumerate([("Target tracker", "UWB + camera Kalman filter"), ("Follow planner", "Nav2 / pure-pursuit, keep 1.2 m"),
                                ("Costmap", "LiDAR + depth obstacles"), ("Safety mux", "E-stop, lost-tag stop, speed cap")]):
        box(ax, 6.35, 4.95 - i * 1.0, 2.6, 0.8, t, s, fc="white", ec=TEAL, tc=NAVY, fs=8)
    arrow(ax, (5.5, 5.2), (6.1, 5.2), "USB", ORANGE, off=(0, 0.1))
    arrow(ax, (2.7, 3.65), (6.1, 3.9), "USB 3", BLUE, off=(0.6, 0.12))
    arrow(ax, (2.7, 2.35), (6.1, 2.9), "USB", BLUE, off=(0.6, 0.12))
    # act
    ax.text(11.4, 7.1, "ACT", fontsize=9, fontweight="bold", color=TEAL, ha="center")
    box(ax, 10.0, 4.3, 2.8, 1.4, "Hoverboard board", "FOC firmware (STM32/GD32)", fc="#fff6e8", ec=ORANGE, tc=ORANGE)
    box(ax, 10.0, 2.3, 2.8, 1.3, "2x 350 W hub motors", "wheels + hall-sensor odometry", fc="#eef4f8")
    box(ax, 10.0, 0.5, 2.8, 1.2, "36 V Li-ion battery", "+ E-stop + fuse", fc="#fdecea", ec=RED, tc=RED)
    arrow(ax, (9.2, 4.9), (10.0, 4.95), "UART", ORANGE, off=(0, 0.12))
    arrow(ax, (10.0, 4.6), (9.2, 4.45), "odom", GREY, off=(0, -0.3))
    arrow(ax, (11.4, 4.3), (11.4, 3.6), "", ORANGE)
    arrow(ax, (11.4, 1.7), (11.4, 2.3), "", RED)
    save(fig, "system.png")


# 2 ---------------------------------------------------------------- cart layout (side + top)
def layout():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(10, 4.9), gridspec_kw={"width_ratios": [1.15, 1]})
    for a in (a1, a2):
        a.set_aspect("equal"); a.axis("off")
    # side view
    a1.set_xlim(-10, 95); a1.set_ylim(-8, 105)
    a1.set_title("Side view (cm, approx.)", fontsize=10, color=NAVY, fontweight="bold", loc="left")
    a1.add_patch(Rectangle((0, 12), 70, 4, fc="#b0bec5", ec="#333"))                       # deck / frame
    a1.add_patch(Circle((8, 8.5), 8.5, fc="#333")); a1.add_patch(Circle((8, 8.5), 3, fc="#999"))  # hub motor rear
    a1.add_patch(Circle((63, 4), 4, fc="#555"))                                             # caster front
    a1.add_patch(Rectangle((61, 8), 4, 4, fc="#777"))
    a1.add_patch(Rectangle((5, 16), 58, 30, fc="#cfe3d7", ec=GREEN, lw=1.2))                # crate
    a1.text(34, 31, "Cargo crate\n(store-bought)", ha="center", fontsize=7.5, color=GREEN)
    a1.add_patch(Rectangle((-4, 16), 9, 70, fc="#90a4ae", ec="#333"))                       # mast
    a1.text(-6, 50, "2020 alu\nmast", fontsize=6.5, ha="right", color="#333")
    a1.add_patch(Rectangle((63, 16), 8, 24, fc="#78909c", ec="#333"))                       # front post
    a1.add_patch(Rectangle((60, 40), 16, 6, fc="#1e88e5", ec="#333"))                       # lidar
    a1.text(78, 44, "RPLIDAR C1\n~45 cm high", fontsize=6.8, color=BLUE, va="center")
    a1.add_patch(Rectangle((-4, 86), 14, 5, fc="#0d47a1", ec="#333"))                       # camera
    a1.text(12, 93, "OAK-D Lite ~95 cm,\ntilted 10 deg down", fontsize=6.8, color=BLUE)
    a1.add_patch(Rectangle((10, 47), 28, 10, fc="#ffe0b2", ec=ORANGE))
    a1.text(24, 52, "ABS box on mast:\nJetson, ESP32, DC-DC", fontsize=6.3, ha="center", color="#8a4b00")
    a1.add_patch(Circle((-1, 100), 3, fc=RED, ec="#333"))
    a1.text(4, 99, "E-stop", fontsize=6.8, color=RED)
    a1.add_patch(Rectangle((71, 14), 3, 6, fc=RED))
    a1.text(76, 12, "bumper + ultrasonic\n~15 cm high", fontsize=6.3, color=RED)
    a1.annotate("", xy=(90, 30), xytext=(60, 30), arrowprops=dict(arrowstyle="-|>", color=GREY))
    a1.text(83, 33, "front", fontsize=7, color=GREY)
    a1.text(8, -6, "hub motors (rear)", fontsize=6.8, ha="center"); a1.text(63, -6, "swivel casters", fontsize=6.8, ha="center")
    # top view
    a2.set_xlim(-30, 110); a2.set_ylim(-40, 80)
    a2.set_title("Top view - sensor placement", fontsize=10, color=NAVY, fontweight="bold", loc="left")
    a2.add_patch(Rectangle((0, 0), 70, 45, fc="#eceff1", ec="#333", lw=1.2))
    a2.add_patch(Rectangle((-4, -6), 12, 6, fc="#333")); a2.add_patch(Rectangle((-4, 45), 12, 6, fc="#333"))
    a2.add_patch(Circle((64, 4), 3, fc="#555")); a2.add_patch(Circle((64, 41), 3, fc="#555"))
    a2.add_patch(Circle((68, 22.5), 5, fc=BLUE)); a2.text(68, 22.5, "L", color="white", ha="center", va="center", fontsize=7, fontweight="bold")
    a2.add_patch(Wedge((68, 22.5), 30, -360, 0, fc=BLUE, alpha=0.06))
    for (x, y, n) in [(2, 2, "A1"), (2, 43, "A2"), (70, 43, "A3")]:
        a2.add_patch(Circle((x, y), 3.2, fc=PURPLE)); a2.text(x, y, n, color="white", ha="center", va="center", fontsize=6, fontweight="bold")
    a2.add_patch(Rectangle((-3, 19), 6, 7, fc="#0d47a1"))
    for (x, y) in [(72, 8), (72, 37), (72, 22.5)]:
        a2.add_patch(Rectangle((x, y - 1.5), 3, 3, fc=RED))
    a2.add_patch(Circle((100, 60), 4, fc=PURPLE, ec="#333")); a2.text(100, 68, "Tag (on person)", fontsize=7, ha="center", color=PURPLE)
    for (x, y) in [(2, 2), (2, 43), (70, 43)]:
        a2.plot([x, 100], [y, 60], ls=":", color=PURPLE, lw=.9)
    a2.text(35, -16, "A1-A3 = UWB anchors as far apart as the frame allows (triangle\n= no front/back ambiguity, so it can follow you in any direction)\nL = LiDAR on front post   red = ultrasonic sensors   blue = camera",
            fontsize=6.6, ha="center", va="top", color="#333")
    save(fig, "layout.png")


# 3 ---------------------------------------------------------------- power & wiring
def wiring():
    fig, ax = plt.subplots(figsize=(9, 5.2))
    ax.set_xlim(0, 13); ax.set_ylim(0, 7.6); ax.axis("off")
    ax.text(0.1, 7.45, "Power and wiring", fontsize=13, fontweight="bold", color=NAVY, va="top")
    box(ax, 0.2, 3.0, 2.2, 1.4, "36 V battery", "hoverboard pack\n10S Li-ion + BMS", fc="#fdecea", ec=RED, tc=RED)
    box(ax, 2.9, 3.15, 1.4, 1.1, "15 A fuse", "", fc="white", ec=RED, tc=RED, fs=8)
    box(ax, 4.8, 3.0, 1.9, 1.4, "E-stop", "latching mushroom\nswitch (NC)", fc="#fdecea", ec=RED, tc=RED, fs=8.5)
    arrow(ax, (2.4, 3.7), (2.9, 3.7), "", RED, lw=2); arrow(ax, (4.3, 3.7), (4.8, 3.7), "", RED, lw=2)
    # branches
    box(ax, 7.6, 5.3, 2.6, 1.3, "Hoverboard board", "36 V direct (motor power)", fc="#fff6e8", ec=ORANGE, tc=ORANGE, fs=8.5)
    box(ax, 7.6, 3.05, 2.6, 1.3, "Buck 36 -> 19 V", "10 A, isolated if possible", fc="white", ec=GREY, tc=NAVY, fs=8.5)
    box(ax, 7.6, 0.8, 2.6, 1.3, "Buck 36 -> 5 V", "5 A (ESP32, ultrasonics)", fc="white", ec=GREY, tc=NAVY, fs=8.5)
    arrow(ax, (6.7, 3.9), (7.6, 5.8), "motor power", RED, lw=1.8, off=(-0.4, 0.15))
    ax.plot([6.7, 7.0, 7.0], [3.5, 3.5, 3.7], color="#999", lw=1.2)
    arrow(ax, (7.0, 3.7), (7.6, 3.7), "", GREY)
    ax.plot([7.0, 7.0], [3.5, 1.45], color="#999", lw=1.2)
    arrow(ax, (7.0, 1.45), (7.6, 1.45), "", GREY)
    ax.text(6.45, 2.4, "logic power is NOT\ncut by E-stop, so\nthe computer stays on", fontsize=6.5, color=GREY, ha="center")
    box(ax, 10.8, 3.05, 2.0, 1.3, "Jetson", "DC barrel 19 V", fc="#f2f8f5", ec=TEAL, tc=TEAL)
    box(ax, 10.8, 0.8, 2.0, 1.3, "ESP32+sensors", "5 V / 3.3 V", fc="#fff6e8", ec=ORANGE, tc=ORANGE, fs=8.5)
    arrow(ax, (10.2, 3.7), (10.8, 3.7), "", TEAL); arrow(ax, (10.2, 1.45), (10.8, 1.45), "", ORANGE)
    arrow(ax, (11.8, 4.35), (10.2, 5.6), "UART 3.3 V via\nUSB-serial (TX/RX/GND)", ORANGE, ls="--", off=(0.65, 0.05))
    ax.text(0.2, 1.9, "Rules\n- Wire the E-stop into the motor power line (switch it in\n  series with the board's power latch, or a 36 V DC contactor).\n- Common ground between Jetson, USB-serial and hoverboard.\n- Never 5 V on the hoverboard UART pins (3.3 V only).\n- Keep the original BMS and charger; never charge unattended.",
            fontsize=6.9, color="#333", va="top", linespacing=1.4)
    save(fig, "wiring.png")


# 4 ---------------------------------------------------------------- ROS 2 software graph
def software():
    fig, ax = plt.subplots(figsize=(9, 4.6))
    ax.set_xlim(0, 13); ax.set_ylim(0, 6.6); ax.axis("off")
    ax.text(0.1, 6.45, "ROS 2 software graph (nodes and topics)", fontsize=13, fontweight="bold", color=NAVY, va="top")
    nodes = {
        "uwb": (0.2, 4.5, "uwb_serial_node", "/uwb/target (range, bearing)"),
        "cam": (0.2, 2.9, "depthai_ros (OAK-D)", "/people (3D YOLO boxes)"),
        "lid": (0.2, 1.3, "sllidar_ros2", "/scan"),
        "trk": (4.3, 3.7, "target_tracker", "Kalman: UWB + camera"),
        "cst": (4.3, 1.3, "Nav2 local costmap", "obstacle layer"),
        "fol": (8.0, 3.7, "follow_controller", "Nav2 dynamic following\nor pure-pursuit + VFH"),
        "mux": (8.0, 1.3, "safety twist_mux", "E-stop, lost tag, bumper"),
        "hb": (11.2, 2.45, "hoverboard", "ros2_control\ndiff_drive"),
    }
    for k, (x, y, t, s) in nodes.items():
        w = 1.6 if k == "hb" else 3.0
        box(ax, x, y, w, 1.1, t, s, fc="#f2f8f5" if k in ("trk", "fol") else "#eef4f8", ec=TEAL if k in ("trk", "fol") else NAVY, fs=8)
    arrow(ax, (3.2, 5.05), (4.3, 4.4), "", PURPLE)
    arrow(ax, (3.2, 3.45), (4.3, 4.0), "", BLUE)
    arrow(ax, (3.2, 1.85), (4.3, 1.85), "", BLUE)
    arrow(ax, (3.2, 3.2), (4.3, 2.1), "depth", BLUE, off=(0.1, 0.05))
    arrow(ax, (7.3, 4.25), (8.0, 4.25), "", TEAL)
    ax.text(7.65, 4.95, "/target\n_pose", fontsize=6.3, color=TEAL, ha="center")
    arrow(ax, (7.3, 2.0), (8.6, 3.7), "costmap", GREY, off=(0.05, 0.05))
    arrow(ax, (9.5, 3.7), (9.5, 2.4), "/cmd_vel_follow", TEAL, off=(0.75, 0))
    arrow(ax, (11.0, 1.85), (11.4, 2.45), "", ORANGE)
    ax.text(11.1, 1.55, "/cmd_vel", fontsize=6.8, color=ORANGE)
    arrow(ax, (11.2, 3.3), (7.3, 4.0), "/odom", GREY, ls="--", off=(1.6, -0.45))
    save(fig, "software.png")


# 5 ---------------------------------------------------------------- UWB geometry
def uwb():
    fig, ax = plt.subplots(figsize=(6.2, 3.6))
    ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(-60, 200); ax.set_ylim(-30, 120)
    ax.add_patch(Rectangle((0, 0), 70, 45, fc="#eceff1", ec="#333"))
    A = [(0, 0), (0, 45), (70, 45)]
    T = (170, 95)
    for i, (x, y) in enumerate(A):
        ax.add_patch(Circle((x, y), 4, fc=PURPLE)); ax.text(x - 12, y, f"A{i+1}", color=PURPLE, fontsize=8, va="center")
        ax.plot([x, T[0]], [y, T[1]], color=PURPLE, lw=1, ls="--")
        ax.text((x + T[0]) / 2, (y + T[1]) / 2 + 3, f"r{i+1}", color=PURPLE, fontsize=8)
    ax.add_patch(Circle(T, 5, fc=ORANGE)); ax.text(T[0] + 8, T[1], "Tag", fontsize=8, va="center")
    ax.annotate("", xy=(150, 85), xytext=(35, 22), arrowprops=dict(arrowstyle="-|>", color=TEAL, lw=1.6))
    ax.text(85, 40, "bearing + distance\n-> goal = 1.2 m behind person", color=TEAL, fontsize=7.5)
    ax.text(-55, -25, "Each anchor measures its distance (two-way ranging, ~10 cm accuracy) to the tag.\nThree distances -> least-squares (x, y) of the person relative to the cart.",
            fontsize=7, color="#333")
    save(fig, "uwb.png")


if __name__ == "__main__":
    system(); layout(); wiring(); software(); uwb()
    print("ok")
