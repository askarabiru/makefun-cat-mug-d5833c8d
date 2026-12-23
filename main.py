"""Innocent cat beside knocked-over mug PNG, stdlib only.

A black cat sits prim and wide-eyed beside a toppled blue mug, coffee
spilled, tail tip still through the handle. Caption: INNOCENT.
The halo is doing a lot of work.
"""

import os
import struct
import zlib

W = H = 1024
px = bytearray(W * H * 3)


def put(x, y, rgb):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        px[i:i + 3] = bytes(rgb)


def rect(x0, y0, x1, y1, rgb):
    for y in range(max(0, y0), min(H, y1)):
        for x in range(max(0, x0), min(W, x1)):
            put(x, y, rgb)


def ellipse(cx, cy, rx, ry, rgb):
    for y in range(cy - ry, cy + ry + 1):
        for x in range(cx - rx, cx + rx + 1):
            if ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1:
                put(x, y, rgb)


def circle(cx, cy, r, rgb):
    ellipse(cx, cy, r, r, rgb)


def poly(points, rgb):
    ys = [p[1] for p in points]
    for y in range(min(ys), max(ys) + 1):
        nodes = []
        for i in range(len(points)):
            x1, y1 = points[i]
            x2, y2 = points[(i + 1) % len(points)]
            if (y1 <= y < y2) or (y2 <= y < y1):
                nodes.append(x1 + (y - y1) * (x2 - x1) / (y2 - y1))
        nodes.sort()
        for i in range(0, len(nodes) - 1, 2):
            for x in range(int(nodes[i]), int(nodes[i + 1]) + 1):
                put(x, y, rgb)


def thick(x0, y0, x1, y1, width, rgb):
    steps = max(abs(x1 - x0), abs(y1 - y0), 1)
    for s in range(steps + 1):
        circle(x0 + (x1 - x0) * s // steps, y0 + (y1 - y0) * s // steps,
               width // 2, rgb)


def arc(cx, cy, r, width, rgb):
    import math
    for s in range(121):
        a = math.pi + math.pi * s / 120
        circle(int(cx + r * math.cos(a)), int(cy + r * math.sin(a)), width // 2, rgb)


FONT = {
    "I": ["01110", "00100", "00100", "00100", "00100", "00100", "01110"],
    "N": ["10001", "11001", "10101", "10011", "10001", "10001", "10001"],
    "O": ["01110", "10001", "10001", "10001", "10001", "10001", "01110"],
    "C": ["01110", "10001", "10000", "10000", "10000", "10001", "01110"],
    "E": ["11111", "10000", "10000", "11110", "10000", "10000", "11111"],
    "T": ["11111", "00100", "00100", "00100", "00100", "00100", "00100"],
    ".": ["00000", "00000", "00000", "00000", "00000", "01100", "01100"],
}


def text(s, cx, y, scale, rgb):
    x = cx - (len(s) * 6 * scale - scale) // 2
    for ch in s:
        for row in range(7):
            for col in range(5):
                if FONT[ch][row][col] == "1":
                    rect(x + col * scale, y + row * scale,
                         x + (col + 1) * scale, y + (row + 1) * scale, rgb)
        x += 6 * scale


def draw():
    rect(0, 0, W, H, (240, 232, 218))
    rect(0, 770, W, H, (150, 104, 66))
    rect(0, 770, W, 796, (174, 126, 82))
    black = (52, 52, 62)
    grey = (92, 92, 104)
    cream = (248, 240, 226)
    pink = (240, 160, 170)
    # tail curving to mug handle
    pts = [(545, 820), (635, 795), (705, 740), (750, 685), (778, 660)]
    for i in range(len(pts) - 1):
        thick(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], 42, black)
    # body
    ellipse(415, 650, 188, 212, black)
    ellipse(415, 700, 112, 150, cream)
    ellipse(278, 798, 96, 70, black)
    ellipse(552, 798, 96, 70, black)
    rect(354, 668, 400, 848, black)
    rect(434, 668, 480, 848, black)
    ellipse(377, 854, 43, 20, cream)
    ellipse(457, 854, 43, 20, cream)
    # head wide-eyed innocent, looking up-left
    poly([(294, 338), (324, 196), (415, 290)], black)
    poly([(536, 338), (506, 196), (415, 290)], black)
    poly([(316, 312), (332, 232), (388, 284)], pink)
    poly([(514, 312), (498, 232), (442, 284)], pink)
    circle(415, 406, 166, black)
    ellipse(415, 462, 104, 80, cream)
    for cx in (350, 480):
        ellipse(cx, 400, 40, 46, (255, 255, 255))
        circle(cx - 14, 386, 19, (240, 180, 60))
        circle(cx - 14, 386, 9, (16, 16, 18))
        circle(cx - 20, 378, 5, (255, 255, 255))
    thick(308, 336, 390, 322, 10, grey)
    thick(440, 322, 522, 336, 10, grey)
    poly([(400, 454), (430, 454), (415, 472)], pink)
    circle(415, 504, 13, (90, 55, 55))
    for dy in (-16, 0, 16):
        thick(326, 466 + dy, 210, 450 + dy * 2, 5, (250, 250, 250))
        thick(504, 466 + dy, 620, 450 + dy * 2, 5, (250, 250, 250))
    # halo of innocence
    arc(415, 238, 92, 13, (250, 205, 80))
    # coffee spill + toppled blue mug
    coffee = (92, 52, 30)
    ellipse(800, 862, 192, 43, coffee)
    ellipse(688, 888, 90, 26, coffee)
    for cx, cy, r in ((638, 838, 12), (952, 880, 14), (858, 910, 10)):
        circle(cx, cy, r, coffee)
    blue = (52, 110, 200)
    blue_dark = (36, 82, 158)
    poly([(735, 705), (895, 740), (885, 850), (725, 820)], blue)
    ellipse(890, 795, 34, 56, blue_dark)
    ellipse(890, 795, 24, 44, coffee)
    ellipse(730, 762, 26, 58, blue_dark)
    poly([(790, 720), (825, 727), (818, 837), (783, 831)], cream)
    arc(795, 700, 58, 30, blue)
    thick(748, 676, 822, 686, 38, black)
    circle(826, 687, 22, grey)
    # caption
    rect(0, 0, W, 96, (38, 38, 46))
    text("INNOCENT.", W // 2, 22, 8, (255, 244, 214))


def png_bytes():
    raw = b"".join(b"\x00" + bytes(px[y * W * 3:(y + 1) * W * 3]) for y in range(H))

    def chunk(tag, data):
        body = tag + data
        return struct.pack(">I", len(data)) + body + struct.pack(">I", zlib.crc32(body))

    ihdr = struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr)
            + chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b""))


def main():
    draw()
    data = png_bytes()
    for directory in (os.environ.get("MAKEFUN_OUTPUT_DIR"), "/output"):
        if directory and os.path.isdir(directory):
            with open(os.path.join(directory, "entry.png"), "wb") as fh:
                fh.write(data)
    print(f"entry.png {W}x{H} {len(data)} bytes")


if __name__ == "__main__":
    main()
