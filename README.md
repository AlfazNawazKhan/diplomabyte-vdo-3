# DiplomaByte: 25-Second Vertical Promo

Silent 2D video, 9:16 (1080x1920), 30 FPS, MP4.

## Storyboard
| Time | Scene |
|---|---|
| 0–5 s | Student problems: notes, exams, confusion |
| 5–10 s | Meet DiplomaByte |
| 10–15 s | Audio overviews, infographics, mind maps, AI quizzes, flashcards |
| 15–20 s | 1,000+ active users, 5th–7th semester |
| 20–25 s | Call to action and website link |

## Run
Needs Python 3.9+, Pillow 10.1+ and FFmpeg on your PATH.
```bash
pip install --upgrade pillow
python diplomabyte_video.py
```

## Customize
- `USERS` and `LINK` at the top of the script.
- Text in the `scene_...` functions.
- Poppins is used if installed, otherwise Arial or DejaVu Sans.

## Video 2: Coming Soon
`python diplomabyte_next.py` writes `diplomabyte_coming_soon.mp4` (25 s, 9:16).
Keep `diplomabyte_video.py` in the same folder, because video 2 reuses its helpers.

| Time | Scene |
|---|---|
| 0–5 s | DiplomaByte is getting bigger |
| 5–10 s | Interactive course library |
| 10–15 s | Gamification |
| 15–20 s | Community hub, career tools, creator network |
| 20–25 s | Follow for updates |
