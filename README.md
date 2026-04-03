# mini-bitch 🎀

A tiny pixel art chibi girl that walks across your dock while you vibe code.

She walks around, says **VIBE CODING ✨** when you're in the terminal, and falls asleep with **ZZzzZZ 💤** when you switch to another app.

![Preview](preview.gif)

---

## Requirements

- macOS
- Python 3.9+
- The sprite pack (see below)

---

## Setup

### 1. Clone the repo

```bash
git clone https://github.com/vallma/mini-bitch.git
cd mini-bitch
```

### 2. Install dependencies

```bash
pip3 install PyQt5 Pillow
```

### 3. Download the sprite pack

Get the free **PixelArt Cute Girl** sprite pack from itch.io:
👉 https://metpxl.itch.io/cute-girl-character-idle-walk-animations

Extract it and place the folder inside the project directory so the structure looks like:

```
mini-bitch/
├── pixel_agent.py
├── run.command
├── README.md
└── CuteGirlCharacter_v1.0/
    ├── Idle/
    │   ├── Idle-Front/
    │   ├── Idle-Back/
    │   ├── Idle-Left/
    │   └── Idle-Right/
    └── Walk/
        ├── Walking forward/
        ├── Walking Backward/
        ├── Walking Left/
        └── Walking Right/
```

### 4. Run it

Double-click `run.command` or run from terminal:

```bash
python3 pixel_agent.py
```

---

## Auto-start with Claude Code

To launch mini-bitch automatically every time you open Claude Code, add this hook to `~/.claude/settings.json`:

```json
"hooks": {
  "SessionStart": [
    {
      "matcher": "",
      "hooks": [
        {
          "type": "command",
          "command": "pgrep -f pixel_agent.py > /dev/null || nohup python3 \"/path/to/mini-bitch/pixel_agent.py\" > /dev/null 2>&1 &"
        }
      ]
    }
  ]
}
```

Replace `/path/to/mini-bitch/` with the actual path to the project folder.

---

## Customize

| Setting | File | What it does |
|---|---|---|
| `TARGET_H` | `pixel_agent.py` | Character height in pixels |
| `SPEED` | `pixel_agent.py` | Walking speed |
| `WALK_MIN / WALK_MAX` | `pixel_agent.py` | Zone where she walks (% of screen width) |
| `ZZZ_INTERVAL` | `pixel_agent.py` | How often she snores (ms) |
| `TRIGGER_APPS` | `pixel_agent.py` | Apps that trigger VIBE CODING mode |
| `DOCK_H` | `pixel_agent.py` | Distance from the bottom of the screen |

---

## Credits

Sprite: [PixelArt Cute Girl by Met.Pxl](https://metpxl.itch.io/cute-girl-character-idle-walk-animations)
