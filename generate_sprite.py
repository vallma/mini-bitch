"""
Genera sprites de chibi pixel art originales para mini-bitch.
Crea las carpetas y PNGs necesarios para pixel_agent.py.
"""
from PIL import Image, ImageDraw
import os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ChiSprite")

# Paleta
TRANSPARENT = (0, 0, 0, 0)
SKIN        = (255, 213, 180, 255)
SKIN_S      = (230, 180, 140, 255)
HAIR        = (80,  40,  90,  255)
HAIR_S      = (50,  20,  60,  255)
DRESS       = (220,  80, 150, 255)
DRESS_S     = (180,  50, 110, 255)
EYE         = (60,   30,  80,  255)
BLUSH       = (255, 160, 160, 180)
WHITE       = (255, 255, 255, 255)
SHOE        = (80,   50,  90,  255)
SOCK        = (240, 200, 220, 255)

SIZE = 32


def new_frame():
    return Image.new("RGBA", (SIZE, SIZE), TRANSPARENT)


def draw_chibi(draw, leg_phase=0, arm_phase=0, direction="front", blink=False):
    """
    Dibuja una chibi en el frame.
    leg_phase: 0=neutral, 1=right forward, -1=left forward
    arm_phase: oscila con leg_phase opuesto
    direction: front | left | right
    """
    # --- Cabeza ---
    # cabeza grande: 14x12 centrada en x=9..22, y=2..13
    hx, hy = 9, 2
    hw, hh = 14, 12
    draw.rectangle([hx, hy, hx+hw-1, hy+hh-1], fill=SKIN)

    # pelo — capa superior
    draw.rectangle([hx, hy, hx+hw-1, hy+3], fill=HAIR)
    draw.rectangle([hx, hy+3, hx+1, hy+hh-1], fill=HAIR)       # izq
    draw.rectangle([hx+hw-2, hy+3, hx+hw-1, hy+hh-1], fill=HAIR)  # der
    # flequillo
    draw.rectangle([hx+2, hy+3, hx+5, hy+5], fill=HAIR)
    draw.rectangle([hx+9, hy+3, hx+12, hy+5], fill=HAIR)

    # --- Coleta ---
    # La coleta siempre va al lado CONTRARIO a la dirección de movimiento (queda detrás)
    BOW = (255, 120, 180, 255)
    if direction in ("front", "left"):
        # coleta a la derecha
        draw.rectangle([hx+hw-1, hy+2, hx+hw+1, hy+4], fill=BOW)
        draw.rectangle([hx+hw,   hy+4, hx+hw+1, hy+9],  fill=HAIR)
        draw.rectangle([hx+hw+1, hy+6, hx+hw+2, hy+11], fill=HAIR)
        draw.point(    (hx+hw+1, hy+11),                 fill=HAIR_S)
    else:  # right — coleta a la izquierda (queda detrás)
        draw.rectangle([hx,   hy+2, hx+1, hy+4], fill=BOW)
        draw.rectangle([hx-1, hy+4, hx,   hy+9], fill=HAIR)
        draw.rectangle([hx-2, hy+6, hx-1, hy+11],fill=HAIR)
        draw.point(    (hx-2, hy+11),             fill=HAIR_S)

    # ojos
    if direction == "front":
        if blink:
            draw.line([(hx+3, hy+6), (hx+5, hy+6)], fill=EYE)
            draw.line([(hx+9, hy+6), (hx+11, hy+6)], fill=EYE)
        else:
            draw.rectangle([hx+3, hy+5, hx+5, hy+7], fill=EYE)
            draw.point((hx+4, hy+5), fill=WHITE)
            draw.rectangle([hx+9, hy+5, hx+11, hy+7], fill=EYE)
            draw.point((hx+10, hy+5), fill=WHITE)
        draw.point((hx+4, hy+8), fill=BLUSH)
        draw.point((hx+5, hy+8), fill=BLUSH)
        draw.point((hx+9, hy+8), fill=BLUSH)
        draw.point((hx+10, hy+8), fill=BLUSH)
    elif direction == "right":
        # ojo izq (más chico, vista 3/4)
        draw.rectangle([hx+6, hy+5, hx+7, hy+7], fill=EYE)
        draw.point((hx+6, hy+5), fill=WHITE)
        # ojo der
        draw.rectangle([hx+9, hy+5, hx+11, hy+7], fill=EYE)
        draw.point((hx+10, hy+5), fill=WHITE)
        draw.point((hx+9,  hy+8), fill=BLUSH)
        draw.point((hx+11, hy+8), fill=BLUSH)
    else:  # left
        # ojo izq
        draw.rectangle([hx+3, hy+5, hx+5, hy+7], fill=EYE)
        draw.point((hx+4, hy+5), fill=WHITE)
        # ojo der (más chico, vista 3/4)
        draw.rectangle([hx+7, hy+5, hx+8, hy+7], fill=EYE)
        draw.point((hx+7, hy+5), fill=WHITE)
        draw.point((hx+3, hy+8), fill=BLUSH)
        draw.point((hx+5, hy+8), fill=BLUSH)

    # --- Cuerpo ---
    bx, by = 12, 14
    draw.rectangle([bx, by, bx+7, by+7], fill=DRESS)
    draw.rectangle([bx, by+7, bx+7, by+9], fill=DRESS_S)

    # --- Mini pulpito negro a la altura del corazón (pecho izq) ---
    OCT  = (15, 10, 25, 255)    # negro
    OCTW = (255, 255, 255, 200) # ojos blancos
    ox, oy = bx+1, by+2
    # cabeza redondeada: 3 ancho, 2 alto, esquinas recortadas
    draw.point((ox+1, oy),   fill=OCT)   # top center
    draw.rectangle([ox, oy+1, ox+2, oy+2], fill=OCT)  # cuerpo
    # ojitos
    draw.point((ox,   oy+1), fill=OCTW)
    draw.point((ox+2, oy+1), fill=OCTW)
    # tentáculos: alternados para dar forma de olas
    draw.point((ox,   oy+3), fill=OCT)
    draw.point((ox+1, oy+4), fill=OCT)
    draw.point((ox+2, oy+3), fill=OCT)

    # --- Brazos ---
    if direction == "front":
        # brazo izq
        ay_left  = by + 1 + arm_phase
        draw.rectangle([bx-2, ay_left, bx-1, ay_left+5], fill=DRESS)
        draw.rectangle([bx-2, ay_left+5, bx-1, ay_left+6], fill=SKIN)
        # brazo der
        ay_right = by + 1 - arm_phase
        draw.rectangle([bx+8, ay_right, bx+9, ay_right+5], fill=DRESS)
        draw.rectangle([bx+8, ay_right+5, bx+9, ay_right+6], fill=SKIN)
    elif direction == "right":
        ay = by + 1 + arm_phase
        draw.rectangle([bx+8, ay, bx+9, ay+5], fill=DRESS)
        draw.rectangle([bx+8, ay+5, bx+9, ay+6], fill=SKIN)
    else:
        ay = by + 1 + arm_phase
        draw.rectangle([bx-2, ay, bx-1, ay+5], fill=DRESS)
        draw.rectangle([bx-2, ay+5, bx-1, ay+6], fill=SKIN)

    # --- Piernas ---
    lx = bx + 1
    ly = by + 10
    # pierna izq
    ly_left  = ly + max(0,  leg_phase)
    draw.rectangle([lx, ly_left, lx+2, ly_left+4], fill=SOCK)
    draw.rectangle([lx, ly_left+4, lx+2, ly_left+6], fill=SHOE)
    # pierna der
    ly_right = ly + max(0, -leg_phase)
    draw.rectangle([lx+4, ly_right, lx+6, ly_right+4], fill=SOCK)
    draw.rectangle([lx+4, ly_right+4, lx+6, ly_right+6], fill=SHOE)


def make_frames(direction, n_frames, walk=True):
    frames = []
    for i in range(n_frames):
        img  = new_frame()
        draw = ImageDraw.Draw(img)
        if walk:
            phase = [0, 1, 0, -1][i % 4]
            blink = False
        else:
            phase = 0
            blink = (i == n_frames - 1)
        draw_chibi(draw, leg_phase=phase, arm_phase=-phase, direction=direction, blink=blink)
        frames.append(img)
    return frames


def save_frames(frames, folder, prefix):
    os.makedirs(folder, exist_ok=True)
    for i, frame in enumerate(frames, 1):
        path = os.path.join(folder, f"{prefix}{i}.png")
        frame.save(path)
    print(f"  Saved {len(frames)} frames → {folder}")


def main():
    print("Generating ChiSprite...")

    sets = [
        # (subfolder, prefix, direction, n_frames, walk)
        ("Idle/Idle-Front",       "Idle Front",       "front", 10, False),
        ("Idle/Idle-Back",        "Idle Back",        "front", 10, False),
        ("Idle/Idle-Left",        "Idle Left",        "left",  10, False),
        ("Idle/Idle-Right",       "Idle Right",       "right", 10, False),
        ("Walk/Walking forward",  "Walking forward",  "front", 10, True),
        ("Walk/Walking Backward", "Walking Backward", "front", 10, True),
        ("Walk/Walking Left",     "Walking Left",     "left",  10, True),
        ("Walk/Walking Right",    "Walking Right",    "right", 10, True),
    ]

    for subfolder, prefix, direction, n, walk in sets:
        frames = make_frames(direction, n, walk)
        save_frames(frames, os.path.join(OUT, subfolder), prefix)

    print("Done! Sprites in:", OUT)


if __name__ == "__main__":
    main()
