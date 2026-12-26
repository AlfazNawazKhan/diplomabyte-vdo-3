"""25-second silent 9:16 promo video for DiplomaByte."""
import math
import subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30                     # vertical 9:16
SCENE_SEC, SCENES = 5, 5                       # 25 seconds in total
OUT = Path(__file__).with_name("diplomabyte_promo.mp4")
USERS = 1000                                   # update when your user count changes
LINK = "sites.google.com/view/diplomabyte"

WHITE, DARK = (245, 248, 255), (11, 16, 34)
YELLOW, CYAN, PINK, GREEN = (255, 196, 61), (56, 214, 235), (255, 107, 139), (94, 224, 148)
BACKGROUNDS = [DARK, (24, 24, 66), (8, 40, 52), (38, 20, 60), DARK]


def font(size, bold=True):
    name = "Poppins-Bold.ttf" if bold else "Poppins-Regular.ttf"
    for path in (f"/usr/share/fonts/truetype/google-fonts/{name}", name,
                 "arialbd.ttf" if bold else "arial.ttf",
                 "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"):
        try:
            return ImageFont.truetype(path, size)
        except OSError:
            pass
    return ImageFont.load_default(size)


def ease(t, start=0.0, dur=0.6):               # smooth 0 -> 1 progress
    p = min(max((t - start) / dur, 0.0), 1.0)
    return 1 - (1 - p) ** 3


def paste(img, sprite, cx, cy, alpha=1.0, scale=1.0):
    if alpha <= 0 or scale <= 0.02:
        return
    if scale != 1.0:
        sprite = sprite.resize((int(sprite.width * scale), int(sprite.height * scale)))
    mask = sprite.getchannel("A").point(lambda a: int(a * min(alpha, 1.0)))
    img.paste(sprite, (int(cx - sprite.width / 2), int(cy - sprite.height / 2)), mask)


def pill(label, w, h, fill, size, color=DARK):  # rounded label / card
    s = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(s)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 45, fill=fill)
    d.text((w / 2, h / 2), label, font=font(size), fill=color, anchor="mm")
    return s


def text(img, msg, cy, size, t, start, color=WHITE, bold=True):
    p = ease(t, start)                          # fade in + slide up
    if p <= 0:
        return
    f = font(size, bold)
    left, top, right, bottom = f.getbbox(msg)
    s = Image.new("RGBA", (right - left + 20, bottom - top + 20), (0, 0, 0, 0))
    ImageDraw.Draw(s).text((10 - left, 10 - top), msg, font=f, fill=color)
    paste(img, s, W / 2, cy + (1 - p) * 50, p)


def scene_hook(img, t):
    for i, label in enumerate(("Too many notes?", "Exam coming?", "Confused?")):
        p = ease(t, 0.1 + i * 0.6)
        tilt = pill(label, 700, 160, (PINK, YELLOW, CYAN)[i], 58).rotate(
            (-5, 4, -3)[i], expand=True, resample=Image.BICUBIC)
        paste(img, tilt, W / 2, 480 + i * 240, p, 0.7 + 0.3 * p)
    text(img, "There's a", 1300, 80, t, 2.3)
    text(img, "SMARTER WAY.", 1430, 100, t, 2.6, YELLOW)


def scene_brand(img, t):
    logo = Image.new("RGBA", (400, 400), (0, 0, 0, 0))
    d = ImageDraw.Draw(logo)
    d.rounded_rectangle((0, 0, 399, 399), 100, fill=CYAN)
    d.text((200, 200), "DB", font=font(180), fill=DARK, anchor="mm")
    paste(img, logo, W / 2, 610, ease(t, 0.1), 0.6 + 0.4 * ease(t, 0.1))
    text(img, "DiplomaByte", 1000, 140, t, 0.5, YELLOW)
    text(img, "AI-powered learning", 1180, 68, t, 1.1)
    text(img, "for Polytechnic CST students", 1280, 54, t, 1.4)
    text(img, "BTEB 2022 curriculum", 1430, 48, t, 2.0, CYAN, False)


def scene_features(img, t):
    text(img, "Study Your Way", 300, 90, t, 0.1)
    items = ["Audio Overviews", "Infographics", "Mind Maps", "AI Quizzes", "Flashcards"]
    colors = [CYAN, YELLOW, PINK, GREEN, WHITE]
    for i, label in enumerate(items):
        p = ease(t, 0.5 + i * 0.4)
        x = W / 2 + (1 - p) * (700 if i % 2 else -700)   # slide in from the sides
        paste(img, pill(label, 820, 170, colors[i], 62), x, 530 + i * 220, p)


def scene_proof(img, t):
    text(img, "Trusted by", 520, 80, t, 0.1)
    count = int(USERS * ease(t, 0.3, 2.2))               # count-up animation
    text(img, f"{count:,}+", 760, 260, t, 0.3, YELLOW)
    text(img, "active users", 990, 80, t, 0.8)
    for i, sem in enumerate(("5th", "6th", "7th")):
        p = ease(t, 2.0 + i * 0.3)
        paste(img, pill(sem, 250, 170, CYAN, 72), 260 + i * 280, 1290, p, 0.6 + 0.4 * p)
    text(img, "Semester CST subjects", 1490, 54, t, 2.9)


def scene_cta(img, t):
    text(img, "Learn Smarter.", 500, 110, t, 0.1)
    text(img, "Score Better.", 650, 110, t, 0.5, YELLOW)
    text(img, "DiplomaByte", 950, 130, t, 1.0, CYAN)
    pulse = 1 + 0.035 * math.sin(t * 5)
    paste(img, pill("START LEARNING TODAY", 850, 170, PINK, 52, WHITE),
          W / 2, 1200, ease(t, 1.5), pulse)
    text(img, LINK, 1420, 42, t, 2.0, WHITE, False)


RENDERERS = [scene_hook, scene_brand, scene_features, scene_proof, scene_cta]


def render(n):
    idx = n // (FPS * SCENE_SEC)
    t = n / FPS - idx * SCENE_SEC
    img = Image.new("RGB", (W, H), BACKGROUNDS[idx])
    d = ImageDraw.Draw(img)
    for i in range(45):                                  # drifting dots
        x, y = (i * 397) % W, (i * 331 - n * (0.8 + i % 3 * 0.5)) % H
        d.ellipse((x, y, x + 4 + i % 6, y + 4 + i % 6), fill=(80, 100, 150))
    RENDERERS[idx](img, t)
    d.rectangle((0, H - 12, W * (n + 1) / (FPS * SCENE_SEC * SCENES), H), fill=YELLOW)
    fade_in = 1.0 if idx == 0 else t / 0.25
    fade_out = 1.0 if idx == SCENES - 1 else (SCENE_SEC - t) / 0.25
    fade = max(0.0, min(1.0, fade_in, fade_out))
    return Image.blend(Image.new("RGB", (W, H), DARK), img, fade)


def main():
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
           "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-an",      # -an = no sound
           "-c:v", "libx264", "-crf", "20", "-pix_fmt", "yuv420p",
           "-movflags", "+faststart", str(OUT)]
    pipe = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for n in range(FPS * SCENE_SEC * SCENES):
        pipe.stdin.write(render(n).tobytes())
    pipe.stdin.close()
    if pipe.wait() != 0:
        raise SystemExit("ffmpeg failed")
    print(f"Saved {OUT}")


if __name__ == "__main__":
    main()
