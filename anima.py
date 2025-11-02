import pgzrun
from pygame import Rect
import random
import math

# ========== GLOBAL ========== #

active_animations = []

# ========== INIT ==========

def init():
    print("anima.py initialized!")

# ========== UPDATE ==========

def update(dt=1/60):
    for anim in active_animations[:]:
        anim.update(dt)
        if not anim.active:
            active_animations.remove(anim)

def add_animation(animated_sprite):
    active_animations.append(animated_sprite)

# ========== SPRITE ========== #

class AnimatedSprite:
    def __init__(
        self, 
        base_folder, 
        anim_folder=None, 
        prefix=None, 
        num_frames=1, 
        x=0, 
        y=0, 
        frame_rate=12, 
        loop=True
    ):
        self.frames = self._load_frames(base_folder, anim_folder, prefix, num_frames)
        self.x = x
        self.y = y
        self.frame_rate = frame_rate
        self.current_frame = 0
        self.time = 0.0
        self.loop = loop
        self.active = True

    def _load_frames(self, base_folder, anim_folder, prefix, num_frames):
        frames = []

        if base_folder.startswith("default_") or base_folder.startswith("default_ia"):
            nome = base_folder
            for i in range(num_frames):
                frame_name = f"{nome}/{nome}{str(i).zfill(4)}.png"
                frames.append(frame_name)
        else:
            folder = base_folder
            name = prefix if prefix else base_folder.split('/')[-1]
            for i in range(num_frames):
                frame_name = f"{folder}/{name}{str(i).zfill(4)}.png"
                frames.append(frame_name)
        print(f"Tentando carregar{frames}")
        return frames


    def update(self, dt):
        if not self.active or not self.frames:
            return
        self.time += dt
        if self.time > 1.0 / self.frame_rate:
            self.time = 0
            if self.current_frame + 1 < len(self.frames):
                self.current_frame += 1
            elif self.loop:
                self.current_frame = 0
            else:
                self.active = False

    def reset(self):
        self.current_frame = 0
        self.time = 0.0
        self.active = True

    def draw(self, screen):
        if self.frames:
            index = min(self.current_frame, len(self.frames)-1)
            screen.blit(self.frames[index], (self.x, self.y))
