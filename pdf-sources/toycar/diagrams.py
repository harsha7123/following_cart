"""Diagrams for the toy-car follower (India budget build)."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle, Circle, FancyArrowPatch, Wedge

OUT = os.path.join(os.path.dirname(__file__), "img")
os.makedirs(OUT, exist_ok=True)
NAVY, TEAL, ORANGE, RED, GREY, GREEN, PURPLE, BLUE = "#0f3d5e", "#1f8a70", "#e08a1e", "#d64545", "#7a8691", "#2e7d4f", "#7e57c2", "#1e88e5"


def box(ax, x, y, w, h, t, sub="", fc="#eef4f8", ec=NAVY, tc=NAVY, fs=8):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.12", fc=fc, ec=ec, lw=1.3))
    ax.text(x + w / 2, y + h / 2 + (0.17 if sub else 0), t, ha="center", va="center", fontsize=fs, fontweight="bold", color=tc)
    if sub:
        ax.text(x + w / 2, y + h / 2 - 0.2, sub, ha="center", va="center", fontsize=6.0, color="#333")


def arrow(ax, a, b, label="", color=GREY, lw=1.4, ls="-", off=(0, 0.1), fs=6.5):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle="-|>", mutation_scale=10, color=color, lw=lw, linestyle=ls))
    if label:
        ax.text((a[0] + b[0]) / 2 + off[0], (a[1] + b[1]) / 2 + off[1], label, fontsize=fs, color=color, ha="center")


def save(fig, n):
    fig.savefig(os.path.join(OUT, n), bbox_inches="tight", pad_inches=0.08, facecolor="white", dpi=200)
    plt.close(fig)


def car():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(10, 4.6), gridspec_kw={"width_ratios": [1.05, 1]})
    for a in (a1, a2):
        a.set_aspect("equal"); a.axis("off")
    # side view (cm)
    a1.set_xlim(-6, 36); a1.set_ylim(-3, 26)
    a1.set_title("Side view (approx. cm)", fontsize=10, fontweight="bold", color=NAVY, loc="left")
    for x in (4, 22):
        a1.add_patch(Circle((x, 3.2), 3.2, fc="#333")); a1.add_patch(Circle((x, 3.2), 1.1, fc="#ffb300"))
    a1.add_patch(Rectangle((0, 5), 26, 0.4, fc="#9fd3c7", ec="#333"))          # lower plate
    a1.add_patch(Rectangle((2, 5.4), 7, 1.6, fc="#b5651d", ec="#333")); a1.text(5.5, 6.2, "LiPo", fontsize=5.5, ha="center", color="white")
    a1.add_patch(Rectangle((11, 5.4), 4, 1.0, fc=GREEN, ec="#333")); a1.text(13, 7.2, "TB6612", fontsize=5, ha="center")
    a1.add_patch(Rectangle((16.5, 5.4), 4, 1.0, fc="#455a64", ec="#333")); a1.text(18.5, 7.2, "buck", fontsize=5, ha="center")
    for x in (1, 25):
        a1.add_patch(Rectangle((x, 5.4), 0.4, 4, fc="#bbb"))
    a1.add_patch(Rectangle((0, 9.4), 26, 0.4, fc="#9fd3c7", ec="#333"))        # upper plate
    a1.add_patch(Rectangle((2, 9.8), 6, 0.8, fc=ORANGE, ec="#333")); a1.text(5, 11.0, "ESP32-S3", fontsize=5.5, ha="center")
    a1.add_patch(Rectangle((1, 9.8), 11, 4.5, fc="none", ec=GREEN, lw=1.2, ls="--")); a1.text(6.5, 14.8, "cargo tray", fontsize=6, ha="center", color=GREEN)
    for x in (14.5, 19.5):
        a1.add_patch(Rectangle((x, 9.8), 0.4, 6.0, fc="#c9a227"))
    a1.add_patch(Rectangle((13.5, 15.8), 7.5, 1.0, fc="#555", ec="#333")); a1.add_patch(Rectangle((14.8, 16.8), 5, 2.2, fc=BLUE, ec="#333"))
    a1.text(17.3, 20.0, "RPLIDAR C1 (top, sees 360 deg)", fontsize=6.3, ha="center", color=BLUE)
    a1.add_patch(Rectangle((24.5, 9.8), 1.3, 3.8, fc="#888")); a1.add_patch(Rectangle((25.5, 11.5), 2.8, 2.6, fc="#222", ec="#333"))
    a1.add_patch(Circle((28.3, 12.8), 0.6, fc="#5ad"))
    a1.text(29.5, 15.2, "MaixCAM\n(AI camera,\nfacing forward)", fontsize=6.0, color="#222")
    a1.add_patch(Rectangle((26, 5.6), 1.5, 1.4, fc=RED)); a1.text(28, 3.7, "2x ultrasonic\n(low obstacles)", fontsize=5.8, color=RED)
    a1.annotate("", xy=(35, 1), xytext=(28, 1), arrowprops=dict(arrowstyle="-|>", color=GREY)); a1.text(31, -1.8, "front", fontsize=6.5, color=GREY)
    a1.text(0, -2.5, "~26 x 15 cm 4WD chassis, ~20 cm tall, ~1 kg", fontsize=6.5, color="#333")
    # top view
    a2.set_xlim(-30, 60); a2.set_ylim(-25, 45)
    a2.set_title("Top view - how it finds you in any direction", fontsize=10, fontweight="bold", color=NAVY, loc="left")
    a2.add_patch(Wedge((13, 7.5), 30, -360, 0, fc=BLUE, alpha=0.07))
    a2.add_patch(Wedge((26, 7.5), 34, -32, 32, fc=ORANGE, alpha=0.18))
    a2.add_patch(Rectangle((0, 0), 26, 15, fc="#e0f2ef", ec="#333"))
    for (x, y) in [(3, -2), (19, -2), (3, 15), (19, 15)]:
        a2.add_patch(Rectangle((x, y), 6, 2, fc="#333"))
    a2.add_patch(Circle((13, 7.5), 2.6, fc=BLUE)); a2.add_patch(Rectangle((25, 6), 2, 3, fc="#222"))
    a2.text(48, 6, "camera view\n(~65 deg):\nWHO you are", fontsize=6.3, color="#a65c00", ha="center")
    a2.text(-12, 30, "LiDAR 360 deg:\nWHERE you are\n(even beside/behind)", fontsize=6.3, color=BLUE, ha="center")
    a2.add_patch(Circle((-16, 8), 2.2, fc=PURPLE)); a2.add_patch(Circle((-12.5, 8), 2.2, fc=PURPLE))
    a2.text(-14, 2, "your legs\n(LiDAR cluster)", fontsize=6, ha="center", color=PURPLE, va="top")
    a2.annotate("", xy=(-9, 8), xytext=(10, 7.5), arrowprops=dict(arrowstyle="-|>", color=TEAL, lw=1.4))
    a2.text(-2, -12, "Camera locks onto you once; LiDAR keeps\ntracking your legs all around the car; the car\nturns toward you and the camera re-confirms.", fontsize=6.3, ha="center", color="#333", va="top")
    save(fig, "car.png")


def system():
    fig, ax = plt.subplots(figsize=(9, 4.8))
    ax.set_xlim(0, 13); ax.set_ylim(0, 7); ax.axis("off")
    ax.text(0.1, 6.85, "System and wiring", fontsize=13, fontweight="bold", color=NAVY, va="top")
    box(ax, 0.2, 4.4, 2.9, 1.2, "MaixCAM (edge AI)", "YOLO11 person + ByteTrack", fc="#fff6e8", ec=ORANGE, tc=ORANGE)
    box(ax, 0.2, 2.6, 2.9, 1.2, "RPLIDAR C1", "360 deg scan, 12 m, 10 Hz", fc="#e8f1fd", ec=BLUE, tc=BLUE)
    box(ax, 0.2, 0.8, 2.9, 1.2, "2x HC-SR04", "front, low obstacles", fc="#fdecea", ec=RED, tc=RED)
    box(ax, 4.4, 1.6, 3.4, 3.4, "", "", fc="#f2f8f5", ec=TEAL, tc=TEAL, fs=10)
    ax.text(6.1, 4.55, "ESP32-S3", fontsize=10, fontweight="bold", color=TEAL, ha="center")
    for i, t in enumerate(["fusion: camera + LiDAR", "follow + avoid logic", "motor PID (encoders)", "safety watchdog"]):
        ax.text(6.1, 3.85 - i * 0.48, t, fontsize=6.6, ha="center", color="#333")
    arrow(ax, (3.1, 5.0), (4.4, 4.5), "UART2  GPIO11/12", ORANGE, off=(0.0, 0.2))
    arrow(ax, (3.1, 3.2), (4.4, 3.2), "UART1  GPIO9/10", BLUE, off=(0, 0.12))
    arrow(ax, (3.1, 1.4), (4.4, 2.0), "GPIO13/14, 21/47", RED, off=(0, -0.3))
    box(ax, 9.0, 3.9, 2.0, 1.1, "TB6612FNG", "GPIO4-7, 15-17", fc="white", ec=GREEN, tc=GREEN)
    box(ax, 11.3, 3.9, 1.6, 1.1, "4x TT motors", "+ 2 encoders", fc="#eef4f8")
    arrow(ax, (7.8, 4.4), (9.0, 4.4), "PWM/DIR", GREEN, off=(0, 0.12))
    arrow(ax, (11.0, 4.45), (11.3, 4.45), "", GREEN)
    arrow(ax, (12.1, 3.9), (7.8, 3.3), "", GREY, ls="--")
    ax.text(10.9, 3.35, "encoder pulses GPIO18/8", fontsize=6.3, color=GREY, ha="center")
    box(ax, 9.0, 0.6, 1.8, 1.2, "2S LiPo 7.4 V", "2200 mAh", fc="#fdecea", ec=RED, tc=RED)
    box(ax, 11.1, 0.6, 1.8, 1.2, "XL4015 buck", "set to 5.1 V", fc="white", ec=GREY)
    ax.text(9.9, 0.35, "switch + 5 A fuse", fontsize=6.3, color=RED, ha="center")
    arrow(ax, (10.8, 1.2), (11.1, 1.2), "", RED)
    arrow(ax, (9.6, 1.8), (9.6, 3.9), "", RED)
    ax.text(9.7, 2.65, "7.4 V (VM)", fontsize=6.3, color=RED)
    arrow(ax, (12.0, 1.8), (7.8, 1.9), "", ORANGE)
    ax.text(8.2, 2.05, "5 V: ESP32, MaixCAM, LiDAR, sonars", fontsize=6.3, color=ORANGE)
    ax.text(0.2, 0.15, "Common GND for everything. HC-SR04 ECHO is 5 V: use a 1k/2k resistor divider to the ESP32 pin. TB6612 VCC = 3.3 V from ESP32.",
            fontsize=6.4, color="#333")
    save(fig, "system.png")


def logic():
    fig, ax = plt.subplots(figsize=(9, 3.6))
    ax.set_xlim(0, 13); ax.set_ylim(0, 5.2); ax.axis("off")
    ax.text(0.1, 5.1, "Follow logic (state machine on the ESP32)", fontsize=13, fontweight="bold", color=NAVY, va="top")
    st = [("PAIR", "stand 1 m in front\nfor 2 s -> lock ID", 0.2), ("FOLLOW", "keep 0.8 m,\nturn toward you", 3.4),
          ("AVOID", "steer to nearest\nfree gap toward you", 6.6), ("SEARCH", "lost > 0.5 s: stop,\nturn toward last side", 9.8)]
    for t, s, x in st:
        box(ax, x, 2.2, 2.6, 1.5, t, s, fc="#f2f8f5" if t != "SEARCH" else "#fff6e8", ec=TEAL if t != "SEARCH" else ORANGE, fs=9)
    arrow(ax, (2.8, 2.95), (3.4, 2.95), "", TEAL)
    arrow(ax, (6.0, 3.2), (6.6, 3.2), "obstacle", GREY, off=(0, 0.12))
    arrow(ax, (6.6, 2.7), (6.0, 2.7), "clear", GREY, off=(0, -0.28))
    arrow(ax, (9.2, 2.95), (9.8, 2.95), "lost", GREY, off=(0, 0.12))
    ax.add_patch(FancyArrowPatch((11.1, 2.2), (4.7, 2.2), connectionstyle="arc3,rad=-0.35", arrowstyle="-|>", mutation_scale=10, color=TEAL))
    ax.text(7.9, 0.5, "found again (camera ID or LiDAR track)", fontsize=6.5, color=TEAL, ha="center")
    box(ax, 0.2, 0.15, 3.6, 0.75, "Any state -> STOP", "obstacle < 15 cm | button | > 3 s lost", fc="#fdecea", ec=RED, tc=RED, fs=7.5)
    save(fig, "logic.png")


if __name__ == "__main__":
    car(); system(); logic(); print("ok")
