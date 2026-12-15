"""Diagrams for the UWB tag-follower toy car."""
import os, math
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle, Circle, FancyArrowPatch, Polygon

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


def anchor(ax, x, y, lab, r=2.2):
    ax.add_patch(Circle((x, y), r, fc=PURPLE, ec="#333"))
    ax.text(x, y, lab, color="white", fontsize=6.5, ha="center", va="center", fontweight="bold")


def car():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(10, 4.6), gridspec_kw={"width_ratios": [1.05, 1]})
    for a in (a1, a2):
        a.set_aspect("equal"); a.axis("off")
    # side view
    a1.set_xlim(-8, 40); a1.set_ylim(-4, 26)
    a1.set_title("Side view (approx. cm)", fontsize=10, fontweight="bold", color=NAVY, loc="left")
    for x in (4, 22):
        a1.add_patch(Circle((x, 3.2), 3.2, fc="#333")); a1.add_patch(Circle((x, 3.2), 1.1, fc="#ffb300"))
    a1.add_patch(Rectangle((0, 5), 26, 0.4, fc="#9fd3c7", ec="#333"))
    a1.add_patch(Rectangle((2, 5.4), 7, 1.6, fc="#b5651d", ec="#333")); a1.text(5.5, 6.2, "LiPo", fontsize=5.5, ha="center", color="white")
    a1.add_patch(Rectangle((11, 5.4), 4, 1.0, fc=GREEN, ec="#333")); a1.text(13, 7.2, "TB6612", fontsize=5, ha="center")
    a1.add_patch(Rectangle((16.5, 5.4), 4, 1.0, fc="#455a64", ec="#333")); a1.text(18.5, 7.2, "buck", fontsize=5, ha="center")
    for x in (1, 25):
        a1.add_patch(Rectangle((x, 5.4), 0.4, 4, fc="#bbb"))
    a1.add_patch(Rectangle((0, 9.4), 26, 0.4, fc="#9fd3c7", ec="#333"))
    a1.add_patch(Rectangle((8, 9.8), 6, 0.8, fc=ORANGE, ec="#333")); a1.text(11, 11.0, "ESP32-S3", fontsize=5.5, ha="center")
    a1.add_patch(Rectangle((3, 9.8), 13, 4.5, fc="none", ec=GREEN, lw=1.2, ls="--")); a1.text(9.5, 13.0, "cargo tray", fontsize=6.3, ha="center", color=GREEN)
    # anchor posts
    for x, lab in ((1.5, "A3"), (24, "A1/A2")):
        a1.add_patch(Rectangle((x, 9.8), 0.5, 7.5, fc="#c9a227"))
        a1.add_patch(Rectangle((x - 1.8, 17.3), 4.1, 1.6, fc=PURPLE, ec="#333"))
        a1.text(x + 0.2, 20.0, lab, fontsize=6.5, ha="center", color=PURPLE, fontweight="bold")
    a1.text(13, 22.5, "UWB anchor boards on standoffs, all at the same height (~17 cm),\n3+ cm above any metal, antennas pointing up", fontsize=6.2, ha="center", color=PURPLE)
    a1.add_patch(Rectangle((26, 5.6), 1.4, 1.4, fc=RED)); a1.text(28, 2.8, "front ToF x2\n+ ultrasonic", fontsize=5.8, color=RED)
    a1.annotate("", xy=(39, 0), xytext=(33, 0), arrowprops=dict(arrowstyle="-|>", color=GREY)); a1.text(36, -2.8, "front", fontsize=6.5, color=GREY)
    # top view
    a2.set_xlim(-14, 50); a2.set_ylim(-14, 34)
    a2.set_title("Top view - anchor triangle (as wide as possible)", fontsize=10, fontweight="bold", color=NAVY, loc="left")
    a2.add_patch(Rectangle((0, 0), 26, 15, fc="#e0f2ef", ec="#333"))
    for (x, y) in [(3, -2), (19, -2), (3, 15), (19, 15)]:
        a2.add_patch(Rectangle((x, y), 6, 2, fc="#333"))
    a2.add_patch(Rectangle((23, -12.5), 2.5, 40, fc="#bdbdbd", ec="#777"))           # cross bar
    a2.text(27, 25, "40 cm aluminium flat bar\n(or wooden scale) across\nthe front", fontsize=6.0, color="#555")
    anchor(a2, 24.2, -10.5, "A1"); anchor(a2, 24.2, 25.5, "A2"); anchor(a2, 2, 7.5, "A3")
    a2.plot([24.2, 24.2, 2, 24.2], [-10.5, 25.5, 7.5, -10.5], ls=":", color=PURPLE, lw=1)
    a2.annotate("", xy=(46, 7.5), xytext=(34, 7.5), arrowprops=dict(arrowstyle="-|>", color=GREY)); a2.text(40, 9.5, "front", fontsize=6.5, color=GREY, ha="center")
    a2.text(18, -14, "A1-A2 baseline ~36 cm, A3 ~22 cm behind -> knows if you are in front, beside or behind", fontsize=6.0, ha="center", color="#333")
    save(fig, "car.png")


def geometry():
    fig, ax = plt.subplots(figsize=(10, 3.9))
    ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(-1, 101); ax.set_ylim(-5, 36)
    ax.text(0, 35, "How UWB tells the car where you are - including behind it (U-turn)", fontsize=11, fontweight="bold", color=NAVY, va="top")
    # left panel: ranges
    ax.add_patch(Rectangle((0, -4), 48, 36, fc="#fafbfc", ec="#d0d7de"))
    cx, cy = 10, 14
    ax.add_patch(Rectangle((cx - 4, cy - 3), 8, 6, fc="#e0f2ef", ec="#333"))
    A = [(cx + 5, cy - 6), (cx + 5, cy + 6), (cx - 5, cy)]
    for i, (x, y) in enumerate(A):
        anchor(ax, x, y, f"A{i+1}", 1.4)
    T = (40, 24)
    ax.add_patch(Circle(T, 1.8, fc=ORANGE, ec="#333")); ax.text(T[0], T[1] + 3, "your tag", fontsize=6.5, ha="center")
    for i, (x, y) in enumerate(A):
        ax.plot([x, T[0]], [y, T[1]], ls="--", color=PURPLE, lw=.9)
        ax.text((x + T[0]) / 2, (y + T[1]) / 2 + (1.2 if i != 0 else -2.2), f"r{i+1}", fontsize=7, color=PURPLE)
    ax.text(24, -2.8, "Each anchor measures its distance r to the tag (~10 cm accuracy).\n3 distances -> your (x, y) -> bearing + distance.", fontsize=6.5, ha="center", color="#333")
    # right panel: U-turn
    ox = 52
    ax.add_patch(Rectangle((ox, -4), 48, 36, fc="#fafbfc", ec="#d0d7de"))
    ax.text(ox + 24, 30, "U-turn: you walk back past the car", fontsize=8, fontweight="bold", ha="center", color=TEAL)
    ax.add_patch(Rectangle((ox + 22, 11), 8, 6, fc="#e0f2ef", ec="#333"))
    ax.annotate("", xy=(ox + 34, 14), xytext=(ox + 30, 14), arrowprops=dict(arrowstyle="-|>", color=GREY))
    pts = [(ox + 40, 14), (ox + 38, 22), (ox + 26, 25), (ox + 12, 20), (ox + 6, 14)]
    for i in range(len(pts) - 1):
        ax.add_patch(FancyArrowPatch(pts[i], pts[i + 1], arrowstyle="-|>", mutation_scale=8, color=PURPLE, lw=1.2))
    for p in (pts[0], pts[2], pts[4]):
        ax.add_patch(Circle(p, 1.3, fc=ORANGE, ec="#333"))
    ax.text(ox + 41, 9, "bearing 0 deg\n-> drive", fontsize=6, ha="center")
    ax.text(ox + 26, 27.3, "bearing +90 deg -> turn left", fontsize=6, ha="center")
    ax.text(ox + 7, 8.5, "bearing 180 deg\n-> keep turning,\nthen drive", fontsize=6, ha="center")
    ax.add_patch(FancyArrowPatch((ox + 26, 19), (ox + 21, 14), connectionstyle="arc3,rad=0.6", arrowstyle="-|>", mutation_scale=9, color=TEAL))
    ax.text(ox + 24, -2.8, "The car always knows which side you are on, so it turns the short way\nand never has to 'search'.", fontsize=6.5, ha="center", color="#333")
    save(fig, "geometry.png")


def system():
    fig, ax = plt.subplots(figsize=(9, 4.9))
    ax.set_xlim(0, 13); ax.set_ylim(0, 7.2); ax.axis("off")
    ax.text(0.1, 7.1, "System and wiring", fontsize=13, fontweight="bold", color=NAVY, va="top")
    box(ax, 0.2, 5.3, 3.0, 1.1, "Person's UWB tag", "ESP32 UWB board + power bank", fc="#fff6e8", ec=ORANGE, tc=ORANGE)
    for i in range(3):
        box(ax, 0.2 + i * 1.05, 3.5, 0.95, 1.0, f"A{i+1}", "anchor", fc="#f3eefc", ec=PURPLE, tc=PURPLE, fs=8)
    ax.text(1.7, 3.2, "3x ESP32 UWB anchor boards on the car", fontsize=6.2, ha="center", color=PURPLE)
    for i in range(3):
        ax.plot([1.7, 0.67 + i * 1.05], [5.3, 4.5], ls=":", color=PURPLE)
    ax.text(3.3, 4.95, "UWB radio ranging", fontsize=6.2, color=PURPLE)
    box(ax, 0.2, 0.8, 3.0, 1.6, "Front sensors", "2x VL53L1X (I2C) + HC-SR04", fc="#fdecea", ec=RED, tc=RED)
    box(ax, 4.4, 1.0, 3.4, 4.4, "", "", fc="#f2f8f5", ec=TEAL)
    ax.text(6.1, 5.0, "ESP32-S3 (main)", fontsize=10, fontweight="bold", color=TEAL, ha="center")
    for i, t in enumerate(["3 ranges -> (x, y) of tag", "filter (median + smoothing)", "follow + U-turn logic", "obstacle check", "wheel speed PI", "safety watchdog"]):
        ax.text(6.1, 4.4 - i * 0.5, t, fontsize=6.6, ha="center", color="#333")
    arrow(ax, (3.4, 4.0), (4.4, 4.0), PURPLE); ax.text(3.45, 4.15, "ESP-NOW\n(or UART)", fontsize=6.0, color=PURPLE)
    arrow(ax, (3.2, 1.6), (4.4, 1.8), RED); ax.text(3.25, 1.15, "I2C 8/9, 13/14", fontsize=6.0, color=RED)
    box(ax, 9.0, 4.2, 2.0, 1.1, "TB6612FNG", "GPIO 4-7, 15-17", fc="white", ec=GREEN, tc=GREEN)
    box(ax, 11.3, 4.2, 1.6, 1.1, "4x TT motors", "+ 2 speed sensors", fc="#eef4f8")
    arrow(ax, (7.8, 4.7), (9.0, 4.7), GREEN); arrow(ax, (11.0, 4.75), (11.3, 4.75), GREEN)
    arrow(ax, (12.1, 4.2), (7.8, 3.6), GREY, ls="--"); ax.text(10.9, 3.65, "speed pulses GPIO 18 / 10", fontsize=6.2, color=GREY, ha="center")
    box(ax, 9.0, 0.7, 1.8, 1.2, "2S LiPo 7.4 V", "2200 mAh", fc="#fdecea", ec=RED, tc=RED)
    box(ax, 11.1, 0.7, 1.8, 1.2, "XL4015 buck", "set to 5.1 V", fc="white", ec=GREY)
    arrow(ax, (10.8, 1.3), (11.1, 1.3), RED)
    arrow(ax, (9.6, 1.9), (9.6, 4.2), RED); ax.text(9.7, 2.9, "7.4 V (VM)", fontsize=6.2, color=RED)
    arrow(ax, (12.0, 1.9), (7.8, 2.0), ORANGE); ax.text(8.1, 2.15, "5 V: ESP32-S3, 3 anchors, sensors", fontsize=6.0, color=ORANGE)
    ax.text(9.9, 0.4, "switch + 5 A fuse", fontsize=6.2, color=RED, ha="center")
    ax.text(0.2, 0.2, "Common GND. Anchor boards are powered by 5 V on their 5V/VIN pin from the buck. HC-SR04 ECHO through a 1k/2k divider.", fontsize=6.2, color="#333")
    save(fig, "system.png")


def logic():
    fig, ax = plt.subplots(figsize=(9, 3.4))
    ax.set_xlim(0, 13); ax.set_ylim(0, 4.9); ax.axis("off")
    ax.text(0.1, 4.8, "Follow logic (ESP32-S3, 20 times a second)", fontsize=12, fontweight="bold", color=NAVY, va="top")
    st = [("WAIT", "no tag / paused", 0.2), ("TURN", "|bearing| > 35 deg:\nturn in place toward tag", 3.4), ("FOLLOW", "drive, keep 1.0 m,\nsteer to bearing", 6.6), ("HOLD", "closer than 0.8 m:\nstop", 9.8)]
    for t, s_, x in st:
        box(ax, x, 2.2, 2.6, 1.4, t, s_, fc="#f2f8f5", ec=TEAL, fs=9)
    arrow(ax, (2.8, 2.9), (3.4, 2.9), TEAL)
    arrow(ax, (6.0, 3.15), (6.6, 3.15), GREY); arrow(ax, (6.6, 2.65), (6.0, 2.65), GREY)
    arrow(ax, (9.2, 3.15), (9.8, 3.15), GREY); arrow(ax, (9.8, 2.65), (9.2, 2.65), GREY)
    box(ax, 0.2, 0.2, 4.6, 1.0, "Obstacle < 35 cm while driving", "turn to the freer side, then steer back to the tag", fc="#fff6e8", ec=ORANGE, tc=ORANGE, fs=7.5)
    box(ax, 5.1, 0.2, 4.1, 1.0, "STOP (any state)", "< 15 cm | no ranges 0.5 s | button | low battery", fc="#fdecea", ec=RED, tc=RED, fs=7.5)
    save(fig, "logic.png")


if __name__ == "__main__":
    car(); geometry(); system(); logic(); print("ok")
