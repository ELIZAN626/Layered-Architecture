class Tile:
    def __init__(self, lane, y):
        self.lane = lane # 0 to 3
        self.x = lane * 100
        self.y = y
        self.width = 100
        self.height = 162
        self.clicked = False
        self.visible = True
    
    def move(self, speed):
        self.y += speed

    def is_clicked(self, x, y):
        return (self.x <= x <= self.x + self.width) and \
               (self.y <= y <= self.y + self.height)
