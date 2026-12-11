# -*- coding: utf-8 -*-
"""生成图标：紫外光紫底 + 倒挂成型平台 + 逐层固化的琥珀色零件 + 一滴树脂。

输出 assets/icon.png（512）和 assets/icon.ico（16–256，BMP 格式；PNG 压缩的 ico 嵌进 exe 后资源管理器可能不显示）。
"""
import os
import struct

from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "assets")
SS = 4  # 超采样
N = 512 * SS


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(len(a)))


def draw_icon():
    s = SS
    img = Image.new("RGBA", (N, N), (0, 0, 0, 0))

    # 背景：对角渐变（紫外紫 → 靛蓝）
    grad = Image.new("RGBA", (N, N))
    top, bot = (139, 92, 246, 255), (49, 46, 129, 255)
    gd = ImageDraw.Draw(grad)
    for y in range(0, N, s):
        t = y / N
        gd.rectangle([0, y, N, y + s], fill=lerp(top, bot, t))
    mask = Image.new("L", (N, N), 0)
    ImageDraw.Draw(mask).rounded_rectangle([16 * s, 16 * s, 496 * s, 496 * s], radius=112 * s, fill=255)
    img.paste(grad, (0, 0), mask)

    # 顶部 UV 光晕
    glow = Image.new("RGBA", (N, N), (0, 0, 0, 0))
    ImageDraw.Draw(glow).ellipse([96 * s, -120 * s, 416 * s, 200 * s], fill=(216, 180, 254, 90))
    glow = glow.filter(ImageFilter.GaussianBlur(40 * s))
    img = Image.alpha_composite(img, Image.composite(glow, Image.new("RGBA", (N, N)), mask))

    d = ImageDraw.Draw(img)
    white = (248, 250, 252, 255)
    # 成型平台（倒挂）：吊杆 + 平台
    d.rounded_rectangle([238 * s, 64 * s, 274 * s, 118 * s], radius=8 * s, fill=(226, 232, 240, 255))
    d.rounded_rectangle([108 * s, 108 * s, 404 * s, 146 * s], radius=14 * s, fill=white)

    # 逐层固化的零件：越往下越窄，颜色由深琥珀到浅
    layers = 6
    y = 160
    for i in range(layers):
        w = 236 - i * 30
        h = 26
        c = lerp((245, 158, 11, 255), (253, 230, 138, 255), i / (layers - 1))
        x0 = 256 - w / 2
        d.rounded_rectangle([x0 * s, y * s, (x0 + w) * s, (y + h) * s], radius=8 * s, fill=c)
        y += h + 8

    # 树脂滴
    cx, top_y, r = 256, 382, 30
    tip = [(cx * s, top_y * s), ((cx - r * 0.92) * s, (top_y + 56) * s), ((cx + r * 0.92) * s, (top_y + 56) * s)]
    d.polygon(tip, fill=(251, 191, 36, 255))
    d.ellipse([(cx - r) * s, (top_y + 36) * s, (cx + r) * s, (top_y + 96) * s], fill=(251, 191, 36, 255))
    d.ellipse([(cx - 14) * s, (top_y + 52) * s, (cx - 2) * s, (top_y + 70) * s], fill=(255, 251, 235, 220))

    return img.resize((512, 512), Image.LANCZOS)


def write_bmp_ico(img, path, sizes=(256, 64, 48, 32, 24, 16)):
    entries, blobs = [], []
    for sz in sizes:
        im = img.resize((sz, sz), Image.LANCZOS).convert("RGBA")
        px = im.tobytes("raw", "BGRA")
        rows = [px[y * sz * 4:(y + 1) * sz * 4] for y in range(sz)][::-1]  # 自下而上
        xor = b"".join(rows)
        and_row = ((sz + 31) // 32) * 4
        andmask = b"\x00" * (and_row * sz)
        hdr = struct.pack("<IiiHHIIiiII", 40, sz, sz * 2, 1, 32, 0, len(xor) + len(andmask), 0, 0, 0, 0)
        blobs.append(hdr + xor + andmask)
        entries.append(sz)
    off = 6 + 16 * len(entries)
    out = struct.pack("<HHH", 0, 1, len(entries))
    for sz, b in zip(entries, blobs):
        out += struct.pack("<BBBBHHII", sz % 256, sz % 256, 0, 0, 1, 32, len(b), off)
        off += len(b)
    with open(path, "wb") as f:
        f.write(out + b"".join(blobs))


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    im = draw_icon()
    im.save(os.path.join(OUT, "icon.png"))
    write_bmp_ico(im, os.path.join(OUT, "icon.ico"))
    im.resize((64, 64), Image.LANCZOS).save(os.path.join(OUT, "icon_64.png"))
    print("ok")
