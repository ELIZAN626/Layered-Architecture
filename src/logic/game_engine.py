import random
from .models import Tile

class GameState:
    MENU = 0
    PLAYING = 1
    GAME_OVER = 2

class GameEngine:
    def __init__(self):
        self.width = 400
        self.height = 648
        self.state = GameState.MENU
        self.score = 0
        self.tiles = []
        self.speed = 4
        
        self.lanes = [0, 1, 2, 3] # x coords: 0, 100, 200, 300
        self.lane_width = 100
        self.tile_height = 162
        
        # Game over reason
        self.loss_reason = None # "MISSED" or "WRONG_TILE"

    def start_game(self):
        self.state = GameState.PLAYING
        self.score = 0
        self.tiles = []
        self.loss_reason = None
        self.speed = 5 # Adjust based on 60 FPS
        
        # Initialize with some tiles
        # Original code had 5 tiles fixed?
        # "tile1x,tile1y=random.randint(0,3)*100,-162"
        # It had 5 separate variables for tiles.
        # I will generate them dynamically.
        for i in range(4):
            self.spawn_tile(y = -162 * (i + 1)) 

    def spawn_tile(self, y=None):
        lane = random.choice(self.lanes)
        if y is None:
             # Spawn above the screen or just above the last tile
             # For simplicity, let's just use the top if we are spawning new ones during play
             last_tile_y = min([t.y for t in self.tiles]) if self.tiles else -162
             y = last_tile_y - 162
        
        tile = Tile(lane, y)
        self.tiles.append(tile)

    def update(self):
        if self.state != GameState.PLAYING:
            return

        # Move tiles
        for tile in self.tiles:
            tile.move(self.speed)

        # Check for tiles interacting with bottom
        # Original logic: if tileY == 648
        for tile in self.tiles:
            if tile.y >= self.height:
                if not tile.clicked:
                    self.game_over("MISSED")
                else:
                    # Tile passed bottom and was clicked, remove it and spawn new
                    self.tiles.remove(tile)
                    self.spawn_tile()
        
        # Ensure we always have enough tiles? 
        # The original code recycled 5 tile variables.
        # My logic removes them when they go off screen.
        while len(self.tiles) < 5:
            self.spawn_tile()

    def handle_input(self, x, y):
        if self.state == GameState.MENU:
            self.start_game()
            return True
        elif self.state == GameState.GAME_OVER:
            self.state = GameState.MENU
            return True
        elif self.state == GameState.PLAYING:
            # Check if clicked a black tile
            clicked_tile = None
            for tile in self.tiles:
                if tile.is_clicked(x, y):
                    clicked_tile = tile
                    break
            
            if clicked_tile:
                if not clicked_tile.clicked:
                    clicked_tile.clicked = True
                    self.score += 1
                    return True # Play sound
            else:
                # if x is in a lane, and we missed the tile -> Game Over (White Tile)
                self.game_over("WRONG_TILE")
                return False
        return False

    def game_over(self, reason):
        self.state = GameState.GAME_OVER
        self.loss_reason = reason
