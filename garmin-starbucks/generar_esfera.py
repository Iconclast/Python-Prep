"""Esfera estilo buceo "verde y negro" (homenaje tipo Submariner "Starbucks")
para Garmin Forerunner 265 (pantalla AMOLED 416x416).

Genera:
  - fondo_starbucks.png        -> esfera SIN agujas (para usar en Face It)
  - preview_starbucks.png      -> vista previa CON agujas marcando 10:10
"""
import math
from PIL import Image, ImageDraw, ImageFont, ImageFilter

SIZE = 416
SS = 4                      # supersampling para bordes suaves
W = SIZE * SS
C = W / 2

NEGRO = (8, 8, 9)
VERDE = (0, 110, 58)
VERDE_OSC = (0, 62, 32)
ORO = (214, 186, 120)
BLANCO = (238, 238, 230)
LUME = (226, 230, 214)
ACERO = (190, 192, 196)

FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
FONT_SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def polar(r, ang_deg):
    a = math.radians(ang_deg - 90)
    return C + r * math.cos(a), C + r * math.sin(a)


def circle(d, r, fill=None, outline=None, width=1, cx=C, cy=C):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=fill, outline=outline, width=width)


def rotated_text(img, text, font, color, r, ang):
    """Texto centrado en (r, ang) rotado tangente al bisel."""
    tmp = Image.new("RGBA", (W // 4, W // 8), (0, 0, 0, 0))
    td = ImageDraw.Draw(tmp)
    bbox = td.textbbox((0, 0), text, font=font)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    td.text(((tmp.width - tw) / 2 - bbox[0], (tmp.height - th) / 2 - bbox[1]), text, font=font, fill=color)
    rot = tmp.rotate(-ang if 90 < ang % 360 < 270 and False else -ang, resample=Image.BICUBIC, expand=True)
    x, y = polar(r, ang)
    img.alpha_composite(rot, (int(x - rot.width / 2), int(y - rot.height / 2)))


def draw_dial(with_hands=False, with_date=True):
    img = Image.new("RGBA", (W, W), (0, 0, 0, 255))
    d = ImageDraw.Draw(img)

    R = W / 2
    # --- Bisel verde (cerámica) ---
    circle(d, R, fill=VERDE_OSC)
    circle(d, R * 0.985, fill=VERDE)
    # brillo sutil del bisel
    glow = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.pieslice([0, 0, W, W], 200, 340, fill=(255, 255, 255, 22))
    img.alpha_composite(glow)
    d = ImageDraw.Draw(img)

    bezel_in = R * 0.80
    num_font = ImageFont.truetype(FONT_BOLD, int(W * 0.052))
    # marcas de minutos del bisel
    for m in range(60):
        ang = m * 6
        if m == 0:
            continue
        if m % 10 == 0:
            rotated_text(img, str(m), num_font, ORO, R * 0.895, ang)
        elif m % 5 == 0:
            # barra
            p1, p2 = polar(R * 0.86, ang), polar(R * 0.94, ang)
            d.line([p1, p2], fill=ORO, width=int(W * 0.012))
        elif m < 15:
            # escala fina del primer cuarto
            p1, p2 = polar(R * 0.88, ang), polar(R * 0.93, ang)
            d.line([p1, p2], fill=ORO, width=int(W * 0.004))
    d = ImageDraw.Draw(img)
    # triángulo de 12 con perla luminosa
    t = [polar(R * 0.965, -6.2), polar(R * 0.965, 6.2), polar(R * 0.835, 0)]
    d.polygon(t, fill=ORO)
    tc = polar(R * 0.915, 0)
    circle(d, W * 0.016, fill=LUME, outline=ORO, width=SS * 2, cx=tc[0], cy=tc[1])

    # anillo separador bisel / esfera
    circle(d, bezel_in, fill=(30, 30, 32))
    circle(d, bezel_in * 0.985, fill=NEGRO)

    # --- Esfera negra ---
    dial_r = bezel_in * 0.985
    # escala de minutos (pista)
    for m in range(60):
        ang = m * 6
        p1, p2 = polar(dial_r * 0.985, ang), polar(dial_r * 0.94, ang)
        d.line([p1, p2], fill=BLANCO, width=int(W * 0.003) if m % 5 else int(W * 0.005))

    idx_r = dial_r * 0.80
    for h in range(12):
        ang = h * 30
        if h == 0:
            # triángulo invertido a las 12
            pts = [polar(dial_r * 0.92, -7.5), polar(dial_r * 0.92, 7.5), polar(dial_r * 0.69, 0)]
            d.polygon(pts, fill=LUME, outline=ACERO, width=SS * 2)
        elif h in (6, 9) or h == 3:
            if h == 3:
                continue  # ventana de fecha
            # índice rectangular
            w2 = W * 0.022
            a1, a2 = polar(dial_r * 0.92, ang), polar(dial_r * 0.68, ang)
            dx, dy = a2[0] - a1[0], a2[1] - a1[1]
            L = math.hypot(dx, dy)
            nx, ny = -dy / L * w2, dx / L * w2
            pts = [(a1[0] + nx, a1[1] + ny), (a1[0] - nx, a1[1] - ny),
                   (a2[0] - nx, a2[1] - ny), (a2[0] + nx, a2[1] + ny)]
            d.polygon(pts, fill=LUME, outline=ACERO, width=SS * 2)
        else:
            cx, cy = polar(idx_r, ang)
            circle(d, W * 0.033, fill=LUME, outline=ACERO, width=SS * 2, cx=cx, cy=cy)

    # ventana de fecha a las 3 (marco tipo lupa)
    fx, fy = polar(dial_r * 0.76, 90)
    bw, bh = W * 0.10, W * 0.075
    d.rounded_rectangle([fx - bw / 2 - SS * 4, fy - bh / 2 - SS * 4, fx + bw / 2 + SS * 4, fy + bh / 2 + SS * 4],
                        radius=SS * 6, fill=ACERO)
    d.rounded_rectangle([fx - bw / 2, fy - bh / 2, fx + bw / 2, fy + bh / 2], radius=SS * 4, fill=(248, 248, 244))
    date_font = ImageFont.truetype(FONT_BOLD, int(W * 0.055))
    if with_date:
        d.text((fx, fy), "6", font=date_font, fill=(10, 10, 10), anchor="mm")

    # textos de la esfera (genéricos, sin marcas)
    t1 = ImageFont.truetype(FONT_SERIF, int(W * 0.040))
    t2 = ImageFont.truetype(FONT_SANS, int(W * 0.022))
    d.text((C, C - dial_r * 0.40), "FR 265", font=t1, fill=BLANCO, anchor="mm")
    d.text((C, C - dial_r * 0.27), "AUTOMATIC DIVER", font=t2, fill=BLANCO, anchor="mm")
    d.text((C, C + dial_r * 0.30), "300m = 1000ft", font=t2, fill=BLANCO, anchor="mm")
    d.text((C, C + dial_r * 0.40), "GREEN BEZEL", font=t2, fill=(0, 160, 85), anchor="mm")

    if with_hands:
        draw_hands(img, dial_r, 10, 10, 38)

    return img.resize((SIZE, SIZE), Image.LANCZOS)


def draw_hands(img, dial_r, h, m, s):
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    ha = (h % 12) * 30 + m * 0.5
    ma = m * 6
    sa = s * 6

    def bar(ang, length, half_w, color, back=0.0):
        a1 = polar(-back, ang)
        a2 = polar(length, ang)
        dx, dy = a2[0] - a1[0], a2[1] - a1[1]
        L = math.hypot(dx, dy)
        nx, ny = -dy / L * half_w, dx / L * half_w
        d.polygon([(a1[0] + nx, a1[1] + ny), (a1[0] - nx, a1[1] - ny),
                   (a2[0] - nx, a2[1] - ny), (a2[0] + nx, a2[1] + ny)], fill=color)

    # aguja horaria "Mercedes"
    bar(ha, dial_r * 0.38, W * 0.012, ACERO)
    mx, my = polar(dial_r * 0.46, ha)
    circle(d, W * 0.048, fill=ACERO, cx=mx, cy=my)
    circle(d, W * 0.040, fill=LUME, cx=mx, cy=my)
    for k in (0, 120, 240):
        p1 = (mx, my)
        a = math.radians(ha + k - 90)
        p2 = (mx + W * 0.040 * math.cos(a), my + W * 0.040 * math.sin(a))
        d.line([p1, p2], fill=ACERO, width=SS * 3)
    tip = [polar(dial_r * 0.52, ha + 3.5), polar(dial_r * 0.52, ha - 3.5), polar(dial_r * 0.60, ha)]
    d.polygon(tip, fill=ACERO)

    # minutero tipo espada
    bar(ma, dial_r * 0.86, W * 0.013, ACERO)
    bar(ma, dial_r * 0.82, W * 0.008, LUME)

    # segundero con círculo luminoso
    bar(sa, dial_r * 0.92, W * 0.003, ACERO, back=dial_r * 0.18)
    sx, sy = polar(dial_r * 0.66, sa)
    circle(d, W * 0.022, fill=ACERO, cx=sx, cy=sy)
    circle(d, W * 0.017, fill=LUME, cx=sx, cy=sy)
    circle(d, W * 0.016, fill=ACERO)

    shadow = layer.split()[3].filter(ImageFilter.GaussianBlur(SS * 4))
    sh = Image.new("RGBA", img.size, (0, 0, 0, 0))
    sh.putalpha(shadow.point(lambda v: int(v * 0.6)))
    img.alpha_composite(sh, (SS * 4, SS * 5))
    img.alpha_composite(layer)


if __name__ == "__main__":
    import os
    out = os.path.dirname(os.path.abspath(__file__))
    draw_dial(False).convert("RGB").save(os.path.join(out, "fondo_starbucks.png"))
    draw_dial(True).convert("RGB").save(os.path.join(out, "preview_starbucks.png"))
    # Recursos para la esfera Connect IQ (fecha y agujas se dibujan en el reloj)
    res = os.path.join(out, "watchface", "resources", "drawables")
    os.makedirs(res, exist_ok=True)
    draw_dial(False, with_date=False).convert("RGB").save(os.path.join(res, "background.png"))
    icon = draw_dial(True).convert("RGB").resize((70, 70), Image.LANCZOS)
    icon.save(os.path.join(res, "launcher_icon.png"))
    print("listo")
