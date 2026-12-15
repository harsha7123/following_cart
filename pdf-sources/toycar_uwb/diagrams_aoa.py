import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle, Circle, Wedge

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "img")
NAVY, TEAL, PUR, ORG, RED, GRY = "#0f3d5e", "#1f8a70", "#7e57c2", "#e08a1e", "#d84343", "#6b7b8a"


def save(fig, n):
    fig.savefig(os.path.join(OUT, n), dpi=150, bbox_inches="tight"); plt.close(fig)


def box(ax, x, y, w, h, t, sub, ec, fc, ts=12):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.12", ec=ec, fc=fc, lw=2))
    ax.text(x + w / 2, y + h * 0.66, t, ha="center", va="center", fontsize=ts, weight="bold", color=ec)
    ax.text(x + w / 2, y + h * 0.3, sub, ha="center", va="center", fontsize=8.4, color="#333")


def arrow(ax, x1, y1, x2, y2, c, ls="-"):
    ax.annotate("", (x2, y2), (x1, y1), arrowprops=dict(arrowstyle="-|>", color=c, lw=2, ls=ls, mutation_scale=14))


def car():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(13, 4.6), gridspec_kw={"width_ratios": [1, 1.1]})
    for ax in (a1, a2):
        ax.set_aspect("equal"); ax.axis("off")
    a1.set_xlim(-4, 34); a1.set_ylim(-6, 28)
    a1.set_title("Side view (approx. cm)", fontsize=14, weight="bold", color=NAVY, loc="left")
    for x in (4, 22):
        a1.add_patch(Circle((x, 0), 3.2, color="#333")); a1.add_patch(Circle((x, 0), 1.1, color="#f6b500"))
    a1.add_patch(Rectangle((0, 2.6), 26, 0.5, fc="#cfe8e2", ec="#333"))
    a1.add_patch(Rectangle((0, 7.0), 26, 0.5, fc="#cfe8e2", ec="#333"))
    for x in (0.6, 25):
        a1.add_patch(Rectangle((x, 3.1), 0.4, 3.9, color="#bbb"))
    a1.add_patch(Rectangle((2, 3.1), 7, 1.6, fc="#b5651d", ec="#333")); a1.text(5.5, 3.9, "LiPo", ha="center", va="center", fontsize=8, color="w")
    a1.add_patch(Rectangle((11, 3.1), 4, 1.0, fc="#2e7d4f", ec="#333")); a1.text(13, 5.2, "TB6612", ha="center", fontsize=7.5)
    a1.add_patch(Rectangle((16.5, 3.1), 4, 1.0, fc="#4a5a6a", ec="#333")); a1.text(18.5, 5.2, "buck", ha="center", fontsize=7.5)
    a1.add_patch(Rectangle((7, 7.5), 6, 0.9, fc=ORG, ec="#333")); a1.text(10, 9.0, "ESP32-S3", ha="center", fontsize=7.5)
    a1.add_patch(Rectangle((3, 7.5), 13, 6, fill=False, ec=TEAL, lw=1.6, ls="--")); a1.text(9.5, 12.0, "cargo tray", ha="center", fontsize=8, color=TEAL)
    a1.add_patch(Rectangle((22.8, 7.5), 0.6, 11, color="#c9a227"))
    a1.add_patch(Rectangle((20.6, 18.5), 5, 3.2, fc=PUR, ec="#333"))
    a1.text(23.1, 22.8, "AOA anchor", ha="center", fontsize=9, weight="bold", color=PUR)
    a1.text(23.1, 25.3, "antenna side facing forward", ha="center", fontsize=8, color=PUR)
    a1.add_patch(Rectangle((26.2, 3.4), 1.2, 1.4, color=RED)); a1.text(28, 1.0, "front ToF x2\n+ ultrasonic", fontsize=8, color=RED)
    arrow(a1, 28, -4.5, 33, -4.5, GRY); a1.text(30.5, -3.6, "front", fontsize=8.5, color=GRY, ha="center")

    a2.set_xlim(-14, 40); a2.set_ylim(-27, 25)
    a2.set_title("Top view - what the anchor can see", fontsize=14, weight="bold", color=NAVY, loc="left")
    a2.add_patch(Wedge((12, 0), 24, -60, 60, fc="#efe7fb", ec=PUR, lw=1.4))
    a2.add_patch(Rectangle((-10, -8), 22, 16, fc="#e0f2ef", ec="#333", lw=1.5))
    for x, y in ((-8, 8), (4, 8), (-8, -10.5), (4, -10.5)):
        a2.add_patch(Rectangle((x, y), 5, 2.5, color="#333"))
    a2.add_patch(Rectangle((8.5, -2.5), 3, 5, fc=PUR, ec="#333"))
    a2.text(26, 0, "angle + distance\n+-60 deg, ~30 m", ha="center", fontsize=9, color=PUR, weight="bold")
    a2.text(-1, 17, "behind / beside: no reliable angle\n-> car turns toward the side you left", ha="center", fontsize=8.5, color=RED)
    a2.text(13, -25, "One anchor at the front centre, raised ~17 cm, nothing metal in front of it.", ha="center", fontsize=8.5, color="#333")
    save(fig, "car_aoa.png")


def system():
    fig, ax = plt.subplots(figsize=(13, 6.2))
    ax.set_xlim(0, 13); ax.set_ylim(-0.3, 6.2); ax.axis("off")
    ax.text(0.1, 5.9, "System and wiring - AOA kit version", fontsize=17, weight="bold", color=NAVY)
    box(ax, 0.2, 4.0, 2.8, 1.3, "AOA tag (kit)", "carried by you, battery or power bank", ORG, "#fff6e8")
    box(ax, 0.2, 1.8, 2.8, 1.5, "AOA anchor (kit)", "STM32 + DW3000, on the car\noutputs distance + angle", PUR, "#f3effb")
    ax.plot([1.6, 1.6], [4.0, 3.3], ls=":", color=PUR, lw=2.4); ax.text(1.75, 3.55, "UWB radio", color=PUR, fontsize=8.5)
    box(ax, 4.2, 1.0, 3.6, 3.8, "", "", TEAL, "#f1f8f5")
    ax.text(6.0, 4.35, "ESP32-S3 (main)", ha="center", fontsize=13, weight="bold", color=TEAL)
    for i, t in enumerate(["read distance + angle", "filter (median + smoothing)", "follow / search / U-turn logic",
                           "obstacle check", "wheel speed PI", "safety watchdog"]):
        ax.text(6.0, 3.8 - i * 0.45, t, ha="center", fontsize=9, color="#333")
    arrow(ax, 3.0, 2.55, 4.2, 2.55, PUR)
    ax.text(3.6, 2.7, "USB-C (host)\nor UART", ha="center", fontsize=8, color=PUR)
    box(ax, 0.2, 0.0, 2.8, 1.3, "Front sensors", "2x VL53L1X + HC-SR04", RED, "#fdecec", 11)
    arrow(ax, 3.0, 0.65, 4.2, 1.3, RED)
    box(ax, 9.0, 3.7, 1.9, 1.1, "TB6612FNG", "GPIO 4-7, 15-17", "#2e7d4f", "#eef7f1")
    box(ax, 11.2, 3.7, 1.7, 1.1, "4x TT motors", "+ 2 speed sensors", NAVY, "#eef4f8")
    arrow(ax, 7.8, 4.25, 9.0, 4.25, "#2e7d4f"); arrow(ax, 10.9, 4.25, 11.2, 4.25, NAVY)
    arrow(ax, 12.0, 3.7, 7.8, 3.0, GRY, "--"); ax.text(10.2, 3.05, "speed pulses GPIO 18 / 10", fontsize=8, color=GRY)
    box(ax, 9.0, 0.0, 1.9, 1.2, "2S LiPo 7.4 V", "switch + 5 A fuse", RED, "#fdecec", 11)
    box(ax, 11.2, 0.0, 1.7, 1.2, "XL4015 buck", "set to 5.1 V", GRY, "#ffffff", 11)
    arrow(ax, 10.9, 0.6, 11.2, 0.6, RED)
    arrow(ax, 9.95, 1.2, 9.95, 3.7, RED); ax.text(9.85, 2.2, "7.4 V (VM)", fontsize=8.3, color=RED, ha="right")
    arrow(ax, 12.05, 1.2, 7.8, 1.6, ORG); ax.text(8.0, 1.85, "5 V: S3, anchor, sensors", fontsize=8.3, color=ORG)
    ax.text(0.2, -0.35, "Common GND. HC-SR04 ECHO through a 1k/2k divider. The anchor gets 5 V from its USB-C cable or the buck.",
            fontsize=8.5, color="#333")
    save(fig, "system_aoa.png")


def logic():
    fig, ax = plt.subplots(figsize=(13, 5.0))
    ax.set_xlim(0, 13); ax.set_ylim(0, 5); ax.axis("off")
    ax.text(0.1, 4.7, "Follow logic (ESP32-S3, 20 times a second)", fontsize=17, weight="bold", color=NAVY)
    items = [("WAIT", "no tag / paused"), ("FOLLOW", "|angle| < 45 deg:\nkeep 1.0 m, steer to angle"),
             ("HOLD", "closer than 0.8 m:\nstop, keep facing you"), ("SEARCH / U-TURN", "angle at edge or tag lost:\nspin toward last side")]
    for i, (t, sub) in enumerate(items):
        box(ax, 0.2 + i * 3.2, 2.3, 2.9, 1.6, t, sub, TEAL, "#f1f8f5", 12.5)
    for i in range(3):
        arrow(ax, 3.1 + i * 3.2, 3.25, 3.4 + i * 3.2, 3.25, GRY)
        arrow(ax, 3.4 + i * 3.2, 2.85, 3.1 + i * 3.2, 2.85, GRY)
    box(ax, 0.2, 0.2, 4.6, 1.3, "Obstacle < 35 cm while driving", "turn to the freer side, then steer back to the tag", ORG, "#fff6e8", 11)
    box(ax, 5.1, 0.2, 4.0, 1.3, "STOP (any state)", "< 15 cm | no data 0.5 s | button | low battery", RED, "#fdecec", 11)
    box(ax, 9.4, 0.2, 3.4, 1.3, "Behind check", "distance grows while driving to\n'straight ahead' -> you are behind -> turn", PUR, "#f3effb", 10.5)
    save(fig, "logic_aoa.png")


if __name__ == "__main__":
    car(); system(); logic(); print("ok")
