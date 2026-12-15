import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "toycar_uwb"))
from make_pdf import *  # styles + helpers

OUT = os.path.join(HERE, "..", "Follow_Cart_50kg_Parts_Review_and_Alternatives.pdf")
FOC = "https://github.com/EFeru/hoverboard-firmware-hack-FOC"


def az(q, text="Search on Amazon"):
    return a("https://www.amazon.com/s?k=" + q.replace(" ", "+"), text)


def foot(c, d):
    c.saveState(); c.setFont("Helvetica", 8); c.setFillColor(GREY)
    c.drawString(18 * mm, 10 * mm, "UWB follow cart (50 kg) - parts review and alternatives (Dec 2026)")
    c.drawRightString(A4[0] - 18 * mm, 10 * mm, f"Page {d.page}"); c.restoreState()


def alt(s, n, title, have, alt_txt, rows, link, why, extra=None):
    s.append(Paragraph(f"{n}. {title}", H2))
    s.append(table([["You bought", "Use instead", "Approx.", "Link"], [have, alt_txt, rows, link]],
                   [44 * mm, 72 * mm, 20 * mm, 38 * mm]))
    s.append(Spacer(1, 1.5 * mm))
    s += bl(why)
    if extra is not None:
        s.append(extra)


def build():
    doc = SimpleDocTemplate(OUT, pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm, topMargin=14 * mm, bottomMargin=17 * mm,
                            title="UWB follow cart 50 kg - parts review and alternatives")
    W = A4[0] - 36 * mm
    s = [Paragraph("UWB Follow Cart (50 kg payload)<br/>Parts Review and Alternatives", H1), Spacer(1, 2 * mm),
         Paragraph("Review of your bought / planned parts for a person-following cart carrying <b>50 kg</b>, using hoverboard motors, an ESP32-S3, "
                   "a MaUWB AOA anchor + tag and a 360 deg lidar. For each problem part: what to use instead and <b>why</b>. "
                   "Prices are rough US estimates (Dec 2026) - check before buying. Amazon links open a search.", TAG)]
    s.append(Paragraph("Verdict", H2))
    s.append(Paragraph("The core parts (hoverboard motors + battery, ESP32-S3, UWB AOA anchor + tag, lidar, buck, 12 AWG wire) can carry 50 kg on "
                       "flat floors. To be <b>safe and working</b> you must change the motor control, casters, connector and tag power, add a "
                       "metal frame and close-range sensors, and add the safety parts in section 9.", B))
    s.append(Paragraph("Check of every item on your list", H2))
    s.append(table([["Item", "Status", "Reason"],
                    ["Hoverboard (2 hub motors + 36 V battery)", "OK", "Enough torque for 50 kg + cart at walking speed. Test battery (~42 V full) and all hall wires. Need its charger."],
                    ["2x 6-60 V 400 W BLDC controllers", "<b>Change</b>", "Jerky at low speed, no hold on slopes, must stop to reverse (section 1)."],
                    ["ESP32-S3", "OK", "Main controller."],
                    ["60 V -> 5 V / 3.3 V 3 A buck", "OK", "Enough for ESP32 + lidar + anchor (~1 A). Add a 2 A fuse before it."],
                    ["XT60 connectors", "<b>Change</b>", "Spark at 36 - 42 V on every plug-in (section 2)."],
                    ["I2C logic level shifter", "Maybe not needed", "FOC serial and lidar are 3.3 V (section 7)."],
                    ["2x 2 in cast-iron swivel casters", "<b>Change</b>", "Too small - stuck on sills and cracks (section 3)."],
                    ["MaUWB_AOA Gen2 tag + anchor", "OK", "Distance + angle - right sensor for following. Angle view likely ~+-60 deg (Gen2 spec not published)."],
                    ["3.7 V 750 mAh LiPo", "<b>Check / change</b>", "Connector and polarity must match the tag (section 6)."],
                    ["12 AWG 2-conductor wire", "OK", "Correct for battery -> fuse -> controllers. Thin signal wire also needed."],
                    ["360 deg 2D lidar", "OK + add", "Misses glass and low objects (section 5)."],
                    ["3D-printed structural parts", "<b>Change</b>", "Plastic cannot carry 50 kg safely (section 4)."]],
                   [50 * mm, 26 * mm, 98 * mm]))
    s.append(PageBreak())

    s.append(Paragraph("Alternatives and why", PT))
    alt(s, 1, "Motor control", "2x 6-60 V 400 W BLDC controllers (Amazon)",
        "<b>Hoverboard's own mainboard + free FOC firmware</b>, flashed with an ST-Link V2 (~$10). Backup if your board is not supported: "
        "ODESC 4.2 dual / ODrive S1.", "$10<br/>(backup $60 - 150)",
        a(FOC, "EFeru FOC firmware") + "<br/>" + az("ST-Link V2 programmer", "ST-Link V2"),
        ["<b>Smooth start with 50 kg</b> - field-oriented control gives full torque from standstill; the cheap controllers jerk and can stall.",
         "<b>Holds and brakes on slopes</b> - a loaded cart must never roll away.",
         "<b>Reverses instantly</b> - needed for following and U-turns; the cheap controllers must stop first.",
         "<b>Exact wheel speed back to the ESP32 over 2 serial wires (3.3 V)</b> - no level shifter, no extra encoders.",
         "Built-in current limit and over-temperature protection; it was made for exactly these motors."])
    s.append(table([["", "400 W controllers", "Hoverboard board + FOC"],
                    ["Start with 50 kg", "Jerky, can stall", "Smooth"], ["Hold on slope", "Rolls", "Holds / brakes"],
                    ["Change direction", "Stop first", "Immediate"], ["Speed feedback", "Rough pulses", "Exact, over serial"],
                    ["Wires to ESP32", "3 - 4 per motor + shifter", "2 (TX/RX)"]],
                   [44 * mm, 60 * mm, 70 * mm]))
    alt(s, 2, "Battery connector", "XT60 female/male",
        "<b>XT90-S anti-spark connector pair</b> on the main battery lead (keep XT60s for small leads).", "$8 - 12",
        az("XT90-S anti spark connector", "XT90-S"),
        ["The controller capacitors cause a spark on every plug-in at 36 - 42 V; this pits and can weld XT60 contacts.",
         "XT90-S has a built-in resistor that pre-charges the capacitors - no spark.",
         "90 A rating vs 60 A gives margin for heavy starts."])
    alt(s, 3, "Casters", "2x 2 in cast-iron swivel casters (Home Depot)",
        "<b>2x 4 in polyurethane swivel casters, 200+ lb each, ball-bearing swivel</b> (with brake optional).", "$20 - 30",
        az("4 inch polyurethane swivel caster ball bearing", "4 in PU casters"),
        ["2 in wheels get stuck on door sills, cables, tiles and cracks; 4 in roll over gaps about twice as high.",
         "Polyurethane is quieter, grips better and does not scratch floors (cast iron does).",
         "Ball-bearing swivel turns freely when the cart spins in place for a U-turn - stiff swivels drag it sideways.",
         "Use spacers so the deck is level with the ~6.5 in hoverboard wheels."])
    s.append(PageBreak())
    alt(s, 4, "Frame", "3D-printed parts for the structure",
        "<b>2040 aluminium extrusion</b> (4x 600 mm + 2x 400 mm) + corner brackets + T-nuts. Cheaper prototype: <b>18 mm plywood</b> + steel angle brackets. "
        "Motors held by the <b>hoverboard's original metal axle clamps</b> or steel shaft clamps.", "$50 - 80<br/>(plywood ~$25)",
        az("2040 aluminum extrusion kit", "2040 extrusion") + "<br/>" + az("2040 corner bracket t nut kit", "brackets"),
        ["Printed PLA/PETG creeps under constant load and cracks from vibration - unsafe under 50 kg plus bumps.",
         "Extrusion is strong, light, bolts together without welding and is easy to change later.",
         "The motor axles carry the whole weight - only metal clamps there.",
         "Keep the 3D printer for sensor mounts, the electronics box, the UWB anchor mast holder and covers."])
    alt(s, 5, "Close-range obstacle sensing (add to the lidar)", "360 deg 2D lidar only",
        "<b>Keep the lidar</b> and add <b>2x VL53L1X</b> laser sensors (or 2x HC-SR04 ultrasonic) at the front, ~10 cm above the ground.", "$5 - 20",
        az("VL53L1X sensor module", "VL53L1X") + "<br/>" + az("HC-SR04 ultrasonic sensor", "HC-SR04"),
        ["The lidar scans one flat level - it misses feet, steps, low boxes and anything above or below that height.",
         "Lidar light passes through glass doors; ultrasonic sensors see glass.",
         "Together the cart stops for everything in its path."])
    alt(s, 6, "Tag power", "3.7 V 750 mAh LiPo",
        "<b>Small 5,000 mAh USB power bank</b> powering the tag through its USB port. Keep the LiPo only if its connector and polarity exactly match the tag.", "$12 - 15",
        az("small 5000mAh power bank", "power bank"),
        ["A loose LiPo with the wrong connector or reversed polarity can destroy the tag or catch fire.",
         "A power bank is protected, charges from any phone charger and lasts a full day; clips to a belt or pocket."])
    alt(s, 7, "Logic level shifter", "4-channel I2C level shifter",
        "<b>Probably not needed.</b> Use it only for 5 V signal parts; for an HC-SR04 echo pin a 1k / 2k resistor divider is enough.", "$0",
        "-",
        ["FOC firmware serial and most lidars use 3.3 V signals - same as the ESP32.",
         "Fewer parts means fewer loose wires and faults."])
    s.append(PageBreak())

    s.append(Paragraph("8. Other additions for a working cart", PT))
    s.append(table([["Add", "Approx.", "Link", "Why"],
                    ["42 V hoverboard charger (if missing)", "$15", az("42V 2A hoverboard charger", "charger"), "Safe charging of the 36 V pack"],
                    ["22 - 24 AWG signal wire, Dupont/JST kit, ferrules, heat-shrink, terminal block / bus bar, zip ties", "$30 - 40", az("22 awg silicone wire kit", "wire kit"), "Clean, reliable signal and power distribution"],
                    ["Battery-voltage divider (100k / 10k) to ESP32", "$1", "-", "Stop and beep below ~33 V"],
                    ["BNO085 IMU (optional)", "$20 - 25", az("BNO085 IMU", "BNO085"), "Accurate turns, drives straight"],
                    ["Buzzer + status LED, electronics box (can be printed)", "$5", "-", "Shows state; keeps dirt off boards"]],
                   [62 * mm, 18 * mm, 24 * mm, 70 * mm]))
    s.append(Paragraph("9. Safety parts - must add (no alternative)", H2))
    s.append(table([["Add", "Approx.", "Link", "Why"],
                    ["Emergency-stop mushroom button, latching, DC rated", "$10 - 15", az("emergency stop button latching 22mm", "E-stop"), "Anyone can stop a 50 kg cart instantly - cuts motor power"],
                    ["30 A DC circuit breaker (48 V DC rated) or MIDI/ANL fuse at the battery", "$10 - 15", az("30A DC circuit breaker 48V", "breaker"), "A short on a 36 V pack with 12 AWG wire can start a fire"],
                    ["DC key switch / battery disconnect", "$10", az("battery disconnect switch DC", "switch"), "All power off for transport and charging"],
                    ["Front bumper with 2 limit switches", "$10", az("limit switch roller lever", "limit switch"), "Last defence if every sensor misses"],
                    ["Wireless kill relay (433 MHz, optional)", "$10 - 15", az("433MHz wireless relay remote 12V", "remote relay"), "Stop it from a distance"]],
                   [62 * mm, 18 * mm, 24 * mm, 70 * mm]))
    s.append(Paragraph("Power path", H2))
    s.append(Preformatted("36 V battery -> 30 A breaker -> key switch -> E-stop -> XT90-S -> mainboard (FOC)\n"
                          "                  after key switch -> 2 A fuse -> buck 5 V -> ESP32-S3, lidar, anchor, sensors\n"
                          "ESP32-S3  <-> mainboard (serial)      <- lidar (serial)      <- UWB anchor (USB/serial)\n"
                          "          <- VL53L1X (I2C)            <- bumper + E-stop sense (GPIO)",
                          CODE))
    s.append(Paragraph("10. Cost of the changes", H2))
    s.append(table([["Change", "Approx. US$"],
                    ["ST-Link V2 for FOC firmware", "10"], ["XT90-S pair", "10"], ["4 in PU casters x2", "25"],
                    ["2040 extrusion frame + brackets (plywood: ~25)", "65"], ["2x VL53L1X / HC-SR04", "15"], ["Power bank for tag", "13"],
                    ["Charger, wiring kit, divider, buzzer", "55"], ["Safety: E-stop, breaker, key switch, bumper", "45"],
                    ["IMU + wireless kill (optional)", "35"], ["<b>Total extra (required)</b>", "<b>~$240</b> (plywood frame: ~$200)"], ["<b>With optional items</b>", "<b>~$275</b>"]],
                   [120 * mm, 54 * mm]))
    s.append(Paragraph("11. Rules for a safe working cart", H2))
    s += bl(["<b>Speed limit ~1.2 m/s</b> (walking) in code - a hoverboard can do 15+ km/h.",
             "<b>Follow at 1.2 - 1.5 m, full stop under 0.8 m</b> - a heavy cart needs room to stop.",
             "<b>Gentle slopes only</b>, and only with the FOC firmware (it brakes).",
             "<b>Test empty, then 10, 25, 50 kg</b>, in a long open area, with a hand on the E-stop.",
             "Stop if: E-stop, bumper, tag lost 0.5 s, obstacle &lt; 30 cm, battery &lt; 33 V."])
    s.append(Spacer(1, 2 * mm))
    s.append(Paragraph("Sources: EFeru hoverboard-firmware-hack-FOC (GitHub); Makerfabs MaUWB documentation; general part datasheets. "
                       "Prices are estimates, not quotes.", SM))
    doc.build(s, onFirstPage=foot, onLaterPages=foot)
    print("wrote", os.path.abspath(OUT))


if __name__ == "__main__":
    build()
