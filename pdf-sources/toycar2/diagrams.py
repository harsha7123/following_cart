"""Diagrams for the tag-follower toy car (no LiDAR)."""
import os, math
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle, Circle, FancyArrowPatch, Wedge, Polygon

OUT = os.path.join(os.path.dirname(__file__), "img")
os.makedirs(OUT, exist_ok=True)
NAVY, TEAL, ORANGE, RED, GREY, GREEN, PURPLE, BLUE = "#0f3d5e", "#1f8a70", "#e08a1e", "#d64545", "#7a8691", "#2e7d4f", "#7e57c2", "#1e88e5"


def box(ax, x, y, w, h, t, sub="", fc="#eef4f8", ec=NAVY, tc=NAVY, fs=8):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.12", fc=fc, ec=ec, lw=1.3))
    if t:
        ax.text(x + w / 2, y + h / 2 + (0.17 if sub else 0), t, ha="center", va="center", fontsize=fs, fontweight="bold", color=tc)
    if sub:
        ax.text(x + w / 2, y + h / 2 - 0.2, sub, ha="center", va="center", fontsize=6.0, color="#333")


def arrow(ax, a, b, color=GREY, lw=1.4, ls="-"):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle="-|>", mutation_scale=10, color=color, lw=lw, linestyle=ls))


def save(fig, n):
    fig.savefig(os.path.join(OUT, n), bbox_inches="tight", pad_inches=0.08, facecolor="white", dpi=200)
    plt.close(fig)


def car():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(10, 4.4), gridspec_kw={"width_ratios": [1.1, 1]})
    for a in (a1, a2):
        a.set_aspect("equal"); a.axis("off")
    a1.set_xlim(-4, 38); a1.set_ylim(-4, 24)
    a1.set_title("Toy car - side view (approx. cm)", fontsize=10, fontweight="bold", color=NAVY, loc="left")
    for x in (4, 22):
        a1.add_patch(Circle((x, 3.2), 3.2, fc="#333")); a1.add_patch(Circle((x, 3.2), 1.1, fc="#ffb300"))
    a1.add_patch(Rectangle((0, 5), 26, 0.4, fc="#9fd3c7", ec="#333"))
    a1.add_patch(Rectangle((2, 5.4), 7, 1.6, fc="#b5651d", ec="#333")); a1.text(5.5, 6.2, "LiPo", fontsize=5.5, ha="center", color="white")
    a1.add_patch(Rectangle((11, 5.4), 4, 1.0, fc=GREEN, ec="#333")); a1.text(13, 7.2, "TB6612", fontsize=5, ha="center")
    a1.add_patch(Rectangle((16.5, 5.4), 4, 1.0, fc="#455a64", ec="#333")); a1.text(18.5, 7.2, "buck", fontsize=5, ha="center")
    for x in (1, 25):
        a1.add_patch(Rectangle((x, 5.4), 0.4, 4, fc="#bbb"))
    a1.add_patch(Rectangle((0, 9.4), 26, 0.4, fc="#9fd3c7", ec="#333"))
    a1.add_patch(Rectangle((3, 9.8), 6, 0.8, fc=ORANGE, ec="#333")); a1.text(6, 11.0, "ESP32-S3", fontsize=5.5, ha="center")
    a1.add_patch(Rectangle((1, 9.8), 15, 5.5, fc="none", ec=GREEN, lw=1.3, ls="--")); a1.text(8.5, 13.2, "cargo tray", fontsize=6.5, ha="center", color=GREEN)
    a1.add_patch(Rectangle((22, 9.8), 0.5, 7.5, fc="#c9a227"))           # camera post (standoffs)
    a1.add_patch(Rectangle((21, 17.3), 4.0, 3.0, fc="#222", ec="#333")); a1.add_patch(Circle((25.3, 18.8), 0.7, fc="#5ad"))
    a1.text(22.5, 21.6, "MaixCAM on standoffs,\nfacing forward, ~20 cm high", fontsize=6.3, ha="center")
    a1.add_patch(Wedge((25.3, 18.8), 12, -20, 25, fc=ORANGE, alpha=0.18))
    for y in (6.0,):
        a1.add_patch(Rectangle((26, y), 1.4, 1.4, fc=RED))
    a1.text(28, 3.3, "front distance\nsensors (ToF x2\n+ ultrasonic)", fontsize=5.8, color=RED)
    a1.annotate("", xy=(37, 0), xytext=(31, 0), arrowprops=dict(arrowstyle="-|>", color=GREY)); a1.text(34, -2.6, "front", fontsize=6.5, color=GREY)
    # tag badge
    a2.set_xlim(0, 30); a2.set_ylim(0, 22)
    a2.set_title("The 'something' the person carries", fontsize=10, fontweight="bold", color=NAVY, loc="left")
    import random
    random.seed(3)
    for ox, lab in [(2, "FRONT badge (chest)"), (16, "BACK badge (back / bag)")]:
        a2.add_patch(Rectangle((ox, 5), 11, 11, fc="white", ec="#111", lw=1.5))
        a2.add_patch(Rectangle((ox + 1, 6), 9, 9, fc="#111"))
        for i in range(6):
            for j in range(6):
                if random.random() > 0.5:
                    a2.add_patch(Rectangle((ox + 1.75 + i * 1.25, 6.75 + j * 1.25), 1.25, 1.25, fc="white"))
        a2.text(ox + 5.5, 3.6, lab, fontsize=7, ha="center")
    a2.text(15, 19.5, "Same AprilTag ID (e.g. tag36h11 #7), printed ~12-15 cm, laminated", fontsize=7, ha="center", color=PURPLE)
    a2.text(15, 1.0, "Only this ID is followed. Front + back badges keep it visible during U-turns.", fontsize=6.6, ha="center", color="#333")
    save(fig, "car.png")


def uturn():
    fig, ax = plt.subplots(figsize=(10, 3.9))
    ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(-1, 101); ax.set_ylim(-4, 34)
    ax.text(0, 33, "How it handles forward walking and a U-turn (front camera only, no 360 view)", fontsize=11, fontweight="bold", color=NAVY, va="top")

    def carshape(x, y, ang, fov=True):
        c, s_ = math.cos(math.radians(ang)), math.sin(math.radians(ang))
        pts = [(-4, -2.5), (4, -2.5), (4, 2.5), (-4, 2.5)]
        P = [(x + px * c - py * s_, y + px * s_ + py * c) for px, py in pts]
        ax.add_patch(Polygon(P, fc="#e0f2ef", ec="#333"))
        if fov:
            ax.add_patch(Wedge((x + 4 * c, y + 4 * s_), 10, ang - 32, ang + 32, fc=ORANGE, alpha=0.18))

    def person(x, y, facing_car=False):
        ax.add_patch(Circle((x, y), 1.6, fc=PURPLE))
        ax.text(x, y + 2.6, "badge front" if facing_car else "badge back", fontsize=5.5, ha="center", color=PURPLE)

    panels = [("1. Walking away", "tag in view -> drive,\nkeep 1 m, steer to centre"), ("2. Person turns back", "front badge seen, too close\n(< 0.8 m) -> STOP and wait"),
              ("3. Person walks past", "tag leaves view on the LEFT\n-> remember 'left'"), ("4. Car U-turns", "spin toward last side until\nthe tag is seen -> follow")]
    for i, (t, sub) in enumerate(panels):
        ox = i * 25.5
        ax.add_patch(Rectangle((ox, -3), 24, 32, fc="#fafbfc", ec="#d0d7de"))
        ax.text(ox + 12, 26.8, t, fontsize=8, fontweight="bold", ha="center", color=TEAL)
        ax.text(ox + 12, -1.8, sub, fontsize=6.4, ha="center", color="#333")
        if i == 0:
            carshape(ox + 6, 8, 0); person(ox + 19, 8)
            arrow(ax, (ox + 19, 12), (ox + 22, 12), PURPLE); arrow(ax, (ox + 9, 12), (ox + 12, 12), TEAL)
        elif i == 1:
            carshape(ox + 6, 8, 0); person(ox + 14, 8, True)
            arrow(ax, (ox + 15, 14), (ox + 11, 14), PURPLE)
        elif i == 2:
            carshape(ox + 5, 8, 0); person(ox + 6, 19, True)
            ax.add_patch(FancyArrowPatch((ox + 14, 17), (ox + 2, 20), connectionstyle="arc3,rad=0.2", arrowstyle="-|>", mutation_scale=9, color=PURPLE))
            ax.text(ox + 12, 22, "out of view", fontsize=6, color=RED)
        else:
            carshape(ox + 16, 8, 180); person(ox + 3, 8)
            ax.add_patch(FancyArrowPatch((ox + 17, 14), (ox + 7, 14), connectionstyle="arc3,rad=0.6", arrowstyle="-|>", mutation_scale=9, color=TEAL))
            ax.text(ox + 12, 19, "turn in place", fontsize=6.3, color=TEAL, ha="center")
    save(fig, "uturn.png")


def system():
    fig, ax = plt.subplots(figsize=(9, 4.6))
    ax.set_xlim(0, 13); ax.set_ylim(0, 6.8); ax.axis("off")
    ax.text(0.1, 6.7, "System and wiring", fontsize=13, fontweight="bold", color=NAVY, va="top")
    box(ax, 0.2, 4.3, 3.0, 1.3, "MaixCAM (edge AI)", "AprilTag ID + bearing + distance", fc="#fff6e8", ec=ORANGE, tc=ORANGE)
    box(ax, 0.2, 2.4, 3.0, 1.3, "2x VL53L1X ToF", "front-left / front-right (I2C)", fc="#fdecea", ec=RED, tc=RED)
    box(ax, 0.2, 0.7, 3.0, 1.2, "HC-SR04", "front-centre, low objects", fc="#fdecea", ec=RED, tc=RED)
    box(ax, 4.4, 1.4, 3.4, 3.6, "", "", fc="#f2f8f5", ec=TEAL)
    ax.text(6.1, 4.55, "ESP32-S3", fontsize=10, fontweight="bold", color=TEAL, ha="center")
    for i, t in enumerate(["follow logic (state machine)", "obstacle check", "wheel speed PI (encoders)", "safety watchdog"]):
        ax.text(6.1, 3.85 - i * 0.5, t, fontsize=6.6, ha="center", color="#333")
    arrow(ax, (3.2, 4.95), (4.4, 4.4), ORANGE); ax.text(3.35, 5.15, "UART  RX 11 / TX 12", fontsize=6.2, color=ORANGE)
    arrow(ax, (3.2, 3.05), (4.4, 3.05), RED); ax.text(3.3, 3.2, "I2C SDA 8 / SCL 9", fontsize=6.2, color=RED)
    arrow(ax, (3.2, 1.3), (4.4, 1.9), RED); ax.text(3.3, 1.0, "TRIG 13 / ECHO 14", fontsize=6.2, color=RED)
    box(ax, 9.0, 3.9, 2.0, 1.1, "TB6612FNG", "GPIO 4-7, 15-17", fc="white", ec=GREEN, tc=GREEN)
    box(ax, 11.3, 3.9, 1.6, 1.1, "4x TT motors", "+ 2 speed sensors", fc="#eef4f8")
    arrow(ax, (7.8, 4.4), (9.0, 4.4), GREEN); arrow(ax, (11.0, 4.45), (11.3, 4.45), GREEN)
    arrow(ax, (12.1, 3.9), (7.8, 3.3), GREY, ls="--"); ax.text(10.9, 3.35, "speed pulses GPIO 18 / 10", fontsize=6.2, color=GREY, ha="center")
    box(ax, 9.0, 0.6, 1.8, 1.2, "2S LiPo 7.4 V", "2200 mAh", fc="#fdecea", ec=RED, tc=RED)
    box(ax, 11.1, 0.6, 1.8, 1.2, "XL4015 buck", "set to 5.1 V", fc="white", ec=GREY)
    arrow(ax, (10.8, 1.2), (11.1, 1.2), RED)
    arrow(ax, (9.6, 1.8), (9.6, 3.9), RED); ax.text(9.7, 2.65, "7.4 V (VM)", fontsize=6.2, color=RED)
    arrow(ax, (12.0, 1.8), (7.8, 1.9), ORANGE); ax.text(8.1, 2.05, "5 V: ESP32, MaixCAM, sensors", fontsize=6.2, color=ORANGE)
    ax.text(9.9, 0.3, "switch + 5 A fuse", fontsize=6.2, color=RED, ha="center")
    ax.text(0.2, 0.15, "Common GND. HC-SR04 ECHO via 1k/2k divider. VL53L1X: 2 sensors share I2C - give them different addresses using XSHUT pins (GPIO 38, 39).", fontsize=6.2, color="#333")
    save(fig, "system.png")


def logic():
    fig, ax = plt.subplots(figsize=(9, 3.7))
    ax.set_xlim(0, 13); ax.set_ylim(0, 5.3); ax.axis("off")
    ax.text(0.1, 5.2, "Follow logic (runs on the ESP32, 20 times a second)", fontsize=12, fontweight="bold", color=NAVY, va="top")
    st = [("WAIT", "no tag yet /\nbutton pressed", 0.2, TEAL), ("FOLLOW", "tag seen: keep 1 m,\nsteer to centre it", 3.4, TEAL),
          ("HOLD", "tag closer than 0.8 m:\nstop, keep facing it", 6.6, TEAL), ("SEARCH", "tag lost: spin toward\nthe side it left (max 8 s)", 9.8, ORANGE)]
    for t, s_, x, c in st:
        box(ax, x, 2.4, 2.6, 1.4, t, s_, fc="#f2f8f5" if c == TEAL else "#fff6e8", ec=c, fs=9)
    arrow(ax, (2.8, 3.1), (3.4, 3.1), TEAL)
    arrow(ax, (6.0, 3.35), (6.6, 3.35), GREY); arrow(ax, (6.6, 2.85), (6.0, 2.85), GREY)
    ax.add_patch(FancyArrowPatch((6.0, 2.5), (9.8, 2.5), connectionstyle="arc3,rad=0.25", arrowstyle="-|>", mutation_scale=10, color=GREY))
    ax.text(7.9, 1.75, "tag lost", fontsize=6.5, color=GREY, ha="center")
    ax.add_patch(FancyArrowPatch((11.1, 3.8), (4.7, 3.8), connectionstyle="arc3,rad=0.3", arrowstyle="-|>", mutation_scale=10, color=TEAL))
    ax.text(7.9, 4.75, "tag found again", fontsize=6.5, color=TEAL, ha="center")
    box(ax, 0.2, 0.2, 5.2, 0.9, "Obstacle ahead < 35 cm while following", "turn to the freer side (ToF left vs right), then re-centre the tag", fc="#fff6e8", ec=ORANGE, tc=ORANGE, fs=7.5)
    box(ax, 5.8, 0.2, 4.0, 0.9, "Anything < 15 cm -> STOP", "also: SEARCH > 8 s, low battery", fc="#fdecea", ec=RED, tc=RED, fs=7.5)
    save(fig, "logic.png")


if __name__ == "__main__":
    car(); uturn(); system(); logic(); print("ok")
