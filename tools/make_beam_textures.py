"""Erzeugt die Texturen des Wegpunkt-Strahls in media/ (beam.tga, glow.tga, ring.tga).

Aufruf:  python tools/make_beam_textures.py
Alle Texturen sind weiß mit Alpha und werden im Spiel per Vertex-Farbe eingefärbt (Blendmodus ADD).
beam.tga  32x256: senkrechter Lichtstrahl, unten hell, nach oben auslaufend, zur Seite weich
glow.tga  64x64: runder Schein (Boden, Funken)
ring.tga  128x64: flacher Ring, wie ein Kreis auf dem Boden von schräg oben gesehen
"""
import math
import os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "media")


def clamp(v):
    return max(0.0, min(1.0, v))


def smooth(a, b, v):
    t = clamp((v - a) / (b - a))
    return t * t * (3 - 2 * t)


def write_tga(name, w, h, alpha_fn):
    data = bytearray()
    for y in range(h):          # Zeile 0 = oben (Header-Bit 0x20)
        for x in range(w):
            a = int(round(clamp(alpha_fn((x + 0.5) / w, (y + 0.5) / h)) * 255))
            data += bytes((255, 255, 255, a))   # BGRA, weiß
    header = bytes([0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, w & 255, w >> 8, h & 255, h >> 8, 32, 0x28])
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, name), "wb") as f:
        f.write(header + bytes(data))


def beam(u, v):
    """u: 0..1 von links, v: 0..1 von oben."""
    height = 1 - v                                  # 0 unten, 1 oben
    dx = abs(u - 0.5) * 2                           # 0 Mitte, 1 Rand
    core = math.exp(-(dx / 0.16) ** 2)              # heller, schmaler Kern
    halo = math.exp(-(dx / 0.55) ** 2) * 0.55       # weicher Hof
    side = clamp(core + halo)
    fade = (1 - height) ** 1.25                     # nach oben auslaufend
    foot = smooth(0.0, 0.05, height)                # unten nicht abgeschnitten, sondern weich eingeblendet
    top = smooth(1.0, 0.9, height)                  # ganz oben ausblenden
    return side * fade * foot * top


def glow(u, v):
    r = math.hypot(u - 0.5, v - 0.5) * 2
    return clamp(1 - r) ** 2.2


def ring(u, v):
    ex, ey = (u - 0.5) * 2, (v - 0.5) * 2           # Ellipse füllt die Fläche
    r = math.hypot(ex, ey)
    band = math.exp(-((r - 0.82) / 0.07) ** 2)      # der Ring
    inner = 0.16 * clamp(1 - r / 0.82) ** 1.5       # leichter Schein innen
    return clamp(band + inner) * smooth(1.0, 0.92, r)


if __name__ == "__main__":
    write_tga("beam.tga", 32, 256, beam)
    write_tga("glow.tga", 64, 64, glow)
    write_tga("ring.tga", 128, 64, ring)
    print("ok")
