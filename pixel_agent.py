import sys
import os
import random

from PyQt5.QtWidgets import QApplication, QLabel, QWidget
from PyQt5.QtCore import Qt, QTimer, QProcess
from PyQt5.QtGui import QPixmap, QImage, QFont

BASE     = os.path.join(os.path.dirname(os.path.abspath(__file__)), "CuteGirlCharacter_v1.0")
TARGET_H = 80
FPS      = 80
SPEED    = 3
WALK_T   = 200
IDLE_T   = 60
DOCK_H   = 78
ZZZ_INTERVAL = 5000   # ms entre cada ZZzzZZ

TRIGGER_APPS = {"Claude", "Terminal", "iTerm2", "iTerm", "Cursor", "Code", "Python", "python3"}

# Zona donde puede caminar (% del ancho de pantalla)
WALK_MIN = 0.2
WALK_MAX = 0.8


def load_frames(folder, prefix, count, target_h):
    frames = []
    for i in range(1, count + 1):
        path = os.path.join(BASE, folder, f"{prefix}{i}.png")
        img  = QImage(path)
        w    = int(img.width() * target_h / img.height())
        img  = img.scaled(w, target_h, Qt.KeepAspectRatio, Qt.SmoothTransformation)
        frames.append(QPixmap.fromImage(img))
    return frames


class Bubble(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowFlags(
            Qt.FramelessWindowHint |
            Qt.WindowStaysOnTopHint |
            Qt.WindowDoesNotAcceptFocus |
            Qt.NoDropShadowWindowHint
        )
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.setAttribute(Qt.WA_ShowWithoutActivating)

        self.label = QLabel(self)
        self.label.setAlignment(Qt.AlignCenter)
        font = QFont("Arial", 10, QFont.Bold)
        self.label.setFont(font)
        self._apply_style("#333")
        self.hide()

    def _apply_style(self, color):
        self.label.setStyleSheet(f"""
            QLabel {{
                background-color: white;
                color: {color};
                border: 2px solid {color};
                border-radius: 10px;
                padding: 4px 10px;
            }}
        """)

    def show_text(self, text, x, y, char_w, color="#333"):
        self.label.setText(text)
        self._apply_style(color)
        self.label.adjustSize()
        self.resize(self.label.width() + 4, self.label.height() + 4)
        self.label.move(2, 2)
        bx = int(x + char_w / 2 - self.width() / 2)
        by = int(y - self.height() - 6)
        self.move(bx, by)
        self.show()

    def move_to(self, x, y, char_w):
        bx = int(x + char_w / 2 - self.width() / 2)
        by = int(y - self.height() - 6)
        self.move(bx, by)


class PixelAgent(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowFlags(
            Qt.FramelessWindowHint |
            Qt.WindowStaysOnTopHint |
            Qt.WindowDoesNotAcceptFocus |
            Qt.NoDropShadowWindowHint
        )
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.setAttribute(Qt.WA_ShowWithoutActivating)

        self.label = QLabel(self)

        self.animations = {
            "idle_front":  load_frames("Idle/Idle-Front",   "Idle Front",    10, TARGET_H),
            "idle_left":   load_frames("Idle/Idle-Left",    "Idle Left",     10, TARGET_H),
            "idle_right":  load_frames("Idle/Idle-Right",   "Idle Right",    10, TARGET_H),
            "walk_left":   load_frames("Walk/Walking Left", "Walking Left",  10, TARGET_H),
            "walk_right":  load_frames("Walk/Walking Right","Walking Right", 10, TARGET_H),
        }

        first   = self.animations["idle_front"][0]
        self.fw = first.width()
        self.fh = first.height()
        self.resize(self.fw, self.fh)
        self.label.resize(self.fw, self.fh)

        screen    = QApplication.primaryScreen().geometry()
        self.sw   = screen.width()
        self.sh   = screen.height()
        self.xmin = int(self.sw * WALK_MIN)
        self.xmax = int(self.sw * WALK_MAX) - self.fw

        self.y = float(self.sh - self.fh - DOCK_H)
        self.x = float(random.randint(self.xmin, self.xmax))

        self.state       = "walk"
        self.direction   = random.choice(["left", "right"])
        self.dx          = SPEED if self.direction == "right" else -SPEED
        self.frame_idx   = 0
        self.tick        = 0
        self.max_ticks   = WALK_T
        self.is_active   = True   # Terminal en foco
        self.bubble      = Bubble()

        self.move(int(self.x), int(self.y))
        self.setWindowOpacity(1.0)
        self.show()

        # Animación
        self.anim_timer = QTimer()
        self.anim_timer.timeout.connect(self._tick)
        self.anim_timer.start(FPS)

        # App watcher
        self._process = QProcess(self)
        self._process.finished.connect(self._on_app_checked)
        self.app_timer = QTimer()
        self.app_timer.timeout.connect(self._start_app_check)
        self.app_timer.start(1500)

        # ZZzzZZ cuando duerme
        self.zzz_timer = QTimer()
        self.zzz_timer.timeout.connect(self._show_zzz)
        self.zzz_hide_timer = QTimer()
        self.zzz_hide_timer.setSingleShot(True)
        self.zzz_hide_timer.timeout.connect(self.bubble.hide)

    def _start_app_check(self):
        if self._process.state() == QProcess.NotRunning:
            self._process.start("osascript", [
                "-e",
                "tell application \"System Events\" to get name of first application process whose frontmost is true"
            ])

    def _on_app_checked(self):
        app       = bytes(self._process.readAllStandardOutput()).decode().strip()
        is_active = any(t.lower() in app.lower() for t in TRIGGER_APPS)

        if is_active == self.is_active:
            return

        self.is_active = is_active

        if is_active:
            # Activo: camina y muestra VIBE CODING
            self.zzz_timer.stop()
            self.state     = "walk"
            self.direction = random.choice(["left", "right"])
            self.dx        = SPEED if self.direction == "right" else -SPEED
            self.max_ticks = WALK_T
            self.frame_idx = 0
            self.bubble.show_text("VIBE CODING ✨", self.x, self.y, self.fw)
        else:
            # Inactivo: se queda quieta y empieza a dormitar
            self.state     = "idle"
            self.direction = "front"
            self.dx        = 0.0
            self.frame_idx = 0
            self.bubble.hide()
            self.zzz_timer.start(ZZZ_INTERVAL)

    def _show_zzz(self):
        self.bubble.show_text("ZZzzZZ 💤", self.x, self.y, self.fw, color="#888")
        self.zzz_hide_timer.start(2000)  # se esconde a los 2s

    def _pick_new_walk_state(self):
        self.frame_idx = 0
        self.tick      = 0
        if self.state == "idle":
            self.state     = "walk"
            self.max_ticks = WALK_T
            self.direction = random.choice(["left", "right"])
            self.dx        = SPEED if self.direction == "right" else -SPEED
        else:
            self.state     = "idle"
            self.max_ticks = IDLE_T
            self.direction = "front"
            self.dx        = 0.0

    def _tick(self):
        if self.state == "walk" and self.is_active:
            self.x += self.dx
            if self.x <= self.xmin:
                self.x     = self.xmin
                self.dx    = SPEED
                self.direction = "right"
            elif self.x >= self.xmax:
                self.x     = self.xmax
                self.dx    = -SPEED
                self.direction = "left"
            self.move(int(self.x), int(self.y))
            if self.bubble.isVisible():
                self.bubble.move_to(self.x, self.y, self.fw)

            self.frame_idx += 1
            self.tick      += 1
            if self.tick >= self.max_ticks:
                self._pick_new_walk_state()

        elif self.state == "idle":
            # animación idle siempre corre
            self.frame_idx += 1

        key    = f"{self.state}_{self.direction}"
        frames = self.animations.get(key, self.animations["idle_front"])
        self.label.setPixmap(frames[self.frame_idx % len(frames)])


def main():
    app   = QApplication(sys.argv)
    agent = PixelAgent()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
