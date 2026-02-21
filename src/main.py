import pygame
import os
import sys
import random

# Add the src directory to the python path to allow imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.data.asset_manager import AssetManager
from src.logic.game_engine import GameEngine, GameState
from src.ui.renderer import GameRenderer

def main():
    pygame.init()
    pygame.font.init()
    
    # Setup window
    width, height = 400, 648
    screen = pygame.display.set_mode((width, height))
    pygame.display.set_caption("Piano Tiles Refactored")
    clock = pygame.time.Clock()
    
    # Setup paths
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    asset_dir = os.path.join(base_dir, "assets")
    
    # Initialize layers
    assets = AssetManager(asset_dir)
    
    # Preload assets
    assets.load_image("notes.png")
    assets.load_image("piano.png")
    assets.load_image("thumbs.png")
    # Load sounds
    for i in range(1, 13):
        assets.load_sound(f"{i}.wav")

    game_engine = GameEngine()
    renderer = GameRenderer(screen, assets)
    
    running = True
    while running:
        # Event handling
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
            elif event.type == pygame.MOUSEBUTTONDOWN:
                x, y = event.pos
                if game_engine.handle_input(x, y):
                    # Play random sound
                    sound_keys = [f"{i}.wav" for i in range(1, 13)]
                    sound_key = random.choice(sound_keys)
                    sound = assets.get_sound(sound_key)
                    if sound:
                        sound.play()

        # Update
        game_engine.update()

        # Render
        renderer.render(game_engine)# Pass the engine instance which contains state
        
        pygame.display.update()
        clock.tick(60)

    pygame.quit()
    sys.path.pop()

if __name__ == "__main__":
    main()
