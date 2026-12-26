"""Video 2: upcoming DiplomaByte features. Keep diplomabyte_video.py in the same folder."""
import math
import subprocess
from pathlib import Path
from PIL import Image, ImageDraw
from diplomabyte_video import (W, H, FPS, SCENE_SEC, SCENES, LINK, WHITE, DARK, YELLOW,
                               CYAN, PINK, GREEN, font, ease, paste, pill, text)

OUT = Path(__file__).with_name("diplomabyte_coming_soon.mp4")
BACKGROUNDS = [DARK, (9, 44, 48), (44, 22, 56), (20, 30, 70), DARK]


def heading(img, t, first, second, color):
    text(img, first, 430, 90, t, 0.1)
    text(img, second, 560, 100, t, 0.35, color)


def rows(img, t, labels, color, top=880, start=1.0):
    for i, label in enumerate(labels):              # cards pop in one by one
        p = ease(t, start + i * 0.5)
        paste(img, pill(label, 800, 170, color, 54), W / 2, top + i * 230, p, 0.7 + 0.3 * p)


def scene_intro(img, t):
    text(img, "DiplomaByte", 650, 130, t, 0.1, CYAN)
    text(img, "is getting", 880, 90, t, 0.8)
    text(img, "BIGGER.", 1060, 190, t, 1.4, YELLOW)
    text(img, "Here's what's next", 1360, 56, t, 2.4)


def scene_courses(img, t):
    heading(img, t, "Interactive", "Course Library", CYAN)
    rows(img, t, ("Browse by subject", "Learn by doing", "Go at your pace"), CYAN)


def scene_game(img, t):
    heading(img, t, "Study Like", "A Game", YELLOW)
    rows(img, t, ("Earn points", "Unlock badges", "Keep your streak"), YELLOW)


def scene_community(img, t):
    heading(img, t, "Grow", "Together", GREEN)
    rows(img, t, ("Community hub", "Career tools", "Creator network"), GREEN)


def scene_cta(img, t):
    text(img, "The future of", 620, 88, t, 0.1)
    text(img, "diploma learning", 750, 88, t, 0.4, YELLOW)
    text(img, "DiplomaByte", 1000, 130, t, 0.9, CYAN)
    paste(img, pill("FOLLOW FOR UPDATES", 850, 170, PINK, 52, WHITE),
          W / 2, 1240, ease(t, 1.5), 1 + 0.035 * math.sin(t * 5))
    text(img, LINK, 1450, 42, t, 2.0, WHITE, False)


RENDERERS = [scene_intro, scene_courses, scene_game, scene_community, scene_cta]


def render(n):
    idx = n // (FPS * SCENE_SEC)
    t = n / FPS - idx * SCENE_SEC
    img = Image.new("RGB", (W, H), BACKGROUNDS[idx])
    d = ImageDraw.Draw(img)
    for i in range(14):                             # expanding/drifting rings
        x, y = (i * 383) % W, (i * 277 - n * (1 + i % 3)) % H
        r = 20 + i % 5 * 12
        d.ellipse((x - r, y - r, x + r, y + r), outline=(60, 80, 125), width=4)
    RENDERERS[idx](img, t)
    paste(img, pill("COMING SOON", 480, 100, PINK, 44, WHITE), W / 2, 210)  # always visible
    d.rectangle((0, H - 12, W * (n + 1) / (FPS * SCENE_SEC * SCENES), H), fill=YELLOW)
    fade_in = 1.0 if idx == 0 else t / 0.25
    fade_out = 1.0 if idx == SCENES - 1 else (SCENE_SEC - t) / 0.25
    return Image.blend(Image.new("RGB", (W, H), DARK), img, max(0.0, min(1.0, fade_in, fade_out)))


def main():
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
           "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-an",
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
