"""Draw the CRT background, labels and lines in reference coordinates."""
import arcade
from . import settings as s


class Renderer:
    def __init__(self, width, height):
        arcade.load_font(str(s.FONT_PATH))
        self.background = arcade.Sprite(str(s.BACKGROUND_PATH))
        self.background.color = s.BACKGROUND_TINT
        self.sprites = arcade.SpriteList()
        self.sprites.append(self.background)
        self.labels = {}
        self.resize(width, height)

    def resize(self, width, height):
        if width <= 0 or height <= 0:
            return
        self.scale = min(width / s.BASE_WIDTH, height / s.BASE_HEIGHT)
        self.left = (width - s.BASE_WIDTH * self.scale) / 2
        self.bottom = (height - s.BASE_HEIGHT * self.scale) / 2
        self.background.width = s.BASE_WIDTH * self.scale
        self.background.height = s.BASE_HEIGHT * self.scale
        self.background.position = (width / 2, height / 2)
        self.labels.clear()

    def to_window(self, x, y):
        return self.left + x * self.scale, self.bottom + y * self.scale

    def to_local(self, x, y):
        return (x - self.left) / self.scale, (y - self.bottom) / self.scale

    def draw_background(self):
        self.sprites.draw()

    def text(self, text, x, y, size=25, color=s.GREEN, anchor="center"):
        key = (text, x, y, size, color, anchor)
        if key not in self.labels:
            px, py = self.to_window(x, y)
            self.labels[key] = arcade.Text(
                text, px, py, color=color, font_size=size * self.scale,
                font_name=s.FONT_NAME, anchor_x=anchor, anchor_y="center",
            )
        self.labels[key].draw()

    def line(self, x1, y1, x2, y2, color=s.DIM_GREEN):
        start = self.to_window(x1, y1)
        end = self.to_window(x2, y2)
        arcade.draw_line(*start, *end, color, max(1, 2 * self.scale))
