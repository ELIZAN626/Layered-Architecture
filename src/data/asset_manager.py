import pygame
import os

class AssetManager:
    def __init__(self, asset_dir="assets"):
        self.asset_dir = asset_dir
        self.images = {}
        self.sounds = {}
        self.fonts = {}
        
    def load_image(self, name, key=None):
        path = os.path.join(self.asset_dir, "images", name)
        try:
            image = pygame.image.load(path)
            self.images[key or name] = image
            return image
        except pygame.error as e:
            print(f"Unable to load image: {path}")
            raise SystemExit(e)

    def load_sound(self, name, key=None):
        path = os.path.join(self.asset_dir, "sounds", name)
        try:
            sound = pygame.mixer.Sound(path)
            self.sounds[key or name] = sound
            return sound
        except pygame.error as e:
            print(f"Unable to load sound: {path}")
            return None

    def get_image(self, key):
        return self.images.get(key)
    
    def get_sound(self, key):
        return self.sounds.get(key)

    def load_font(self, font_name, size, key=None):
        try:
            font = pygame.font.SysFont(font_name, size)
            self.fonts[key or f"{font_name}_{size}"] = font
            return font
        except pygame.error as e:
            print(f"Unable to load font: {font_name}")
            return None

    def get_font(self, key):
        return self.fonts.get(key)
