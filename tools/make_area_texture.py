"""Erzeugt media/area.tga: ein Kreis fuer Questgebiete auf der Karte (128x128, weiss mit Alpha, das Spiel faerbt ihn ein).

Aufruf:  python tools/make_area_texture.py
Innen eine zarte Flaeche (22 %), am Rand ein weicher Ring (etwa 5 % des Radius dick).
"""
import math
import os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "media")
N = 128


def smooth(a, b, v):
    t = max(0.0, min(1.0, (v - a) / (b - a)))
    return t * t * (3 - 2 * t)


data = bytearray()
for y in range(N):
    for x in range(N):
        d = math.hypot(x + 0.5 - N / 2, y + 0.5 - N / 2) / (N / 2)      # 0 Mitte, 1 Rand
        inside = 1.0 - smooth(0.96, 1.0, d)                              # Kante glatt
        ring = smooth(0.88, 0.95, d) * (1.0 - smooth(0.97, 1.0, d))      # Ring kurz vor dem Rand
        a = inside * (0.22 + 0.68 * ring)
        data += bytes((255, 255, 255, int(round(max(0.0, min(1.0, a)) * 255))))
header = bytes([0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, N & 255, N >> 8, N & 255, N >> 8, 32, 0x28])
with open(os.path.join(OUT, "area.tga"), "wb") as f:
    f.write(header + bytes(data))
print("ok")
