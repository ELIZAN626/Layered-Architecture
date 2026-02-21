import pygame
from src.logic.game_engine import GameState

class GameRenderer:
    def __init__(self, surface, asset_manager):
        self.surface = surface
        self.assets = asset_manager
        self.width, self.height = surface.get_size()
        
        # Colors
        self.WHITE = (255, 255, 255)
        self.BLACK = (0, 0, 0)
        self.GREY = (128, 128, 128)
        self.RED = (255, 125, 125)
        self.DARK_ORANGE = (255, 159, 0)
        self.CRIMSON = (220, 20, 60)
        self.KHAKI = (240, 230, 140)
        self.DARK_ORCHID = (104, 34, 139)
        
        # Load fonts if not already loaded (or rely on asset manager)
        # Using system fonts for simplicity as in original, but through asset manager ideally
        # For now, let's just initialize fonts here if asset manager doesn't return them pre-loaded
        pygame.font.init()
        self.font_title = pygame.font.SysFont('stencil', 45)
        self.font_subtitle = pygame.font.SysFont('lucidasans', 38)
        self.font_score = pygame.font.SysFont('georgia', 28)
        self.font_text = pygame.font.SysFont('lucidasans', 28)

    def render(self, game_state_obj):
        if game_state_obj.state == GameState.MENU:
            self.render_menu()
        elif game_state_obj.state == GameState.PLAYING:
            self.render_game(game_state_obj)
        elif game_state_obj.state == GameState.GAME_OVER:
            self.render_game_over(game_state_obj)
            
        pygame.display.update()

    def render_menu(self):
        self.surface.fill(self.CRIMSON)
        
        text1 = self.font_title.render("PIANO TILES", 1, self.DARK_ORANGE)
        rect1 = text1.get_rect(center=(self.width//2, 350))
        self.surface.blit(text1, rect1)
        
        text2 = self.font_subtitle.render("Tap to begin!", 1, self.KHAKI)
        rect2 = text2.get_rect(center=(self.width//2, 500))
        self.surface.blit(text2, rect2)
        
        # Draw decorative images
        piano = self.assets.get_image("piano.png") or self.assets.load_image("piano.png")
        note = self.assets.get_image("notes.png") or self.assets.load_image("notes.png")
        
        if piano: self.surface.blit(piano, (125, 65))
        if note:
             self.surface.blit(note, (10, 10))
             self.surface.blit(note, (340, 568))

    def render_game(self, game):
        self.surface.fill(self.WHITE)
        
        # Draw lines
        pygame.draw.line(self.surface, self.BLACK, (100, 0), (100, self.height), 1)
        pygame.draw.line(self.surface, self.BLACK, (200, 0), (200, self.height), 1)
        pygame.draw.line(self.surface, self.BLACK, (300, 0), (300, self.height), 1)
        
        # Draw tiles
        for tile in game.tiles:
            color = self.GREY if tile.clicked else self.BLACK
            pygame.draw.rect(self.surface, color, (tile.x, tile.y, tile.width, tile.height))

        # Draw Score
        score_text = self.font_score.render(str(game.score), 1, self.RED)
        score_rect = score_text.get_rect(center=(self.width//2, 20))
        self.surface.blit(score_text, score_rect)

    def render_game_over(self, game):
        self.surface.fill(self.DARK_ORCHID)
        
        text_lost = self.font_title.render("YOU LOST.", 1, self.WHITE)
        rect_lost = text_lost.get_rect(center=(self.width//2, 400))
        self.surface.blit(text_lost, rect_lost)
        
        reason_text = "You missed the BLACK TILE!" if game.loss_reason == "MISSED" else "You tapped the WHITE TILE!"
        text_reason = self.font_text.render(reason_text, 1, self.WHITE)
        rect_reason = text_reason.get_rect(center=(self.width//2, 480))
        self.surface.blit(text_reason, rect_reason)
        
        text_score = self.font_text.render(f'Your Score is {game.score}.', 1, self.WHITE)
        rect_score = text_score.get_rect(center=(self.width//2, 540))
        self.surface.blit(text_score, rect_score)

        thumbs = self.assets.get_image("thumbs.png") or self.assets.load_image("thumbs.png")
        if thumbs:
            self.surface.blit(thumbs, (150, 250))
