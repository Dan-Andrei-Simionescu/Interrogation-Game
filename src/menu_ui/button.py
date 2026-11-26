from dataclasses import dataclass
from . import settings as s


@dataclass(frozen=True)
class Button:
    label: str
    action: str
    x: float
    y: float
    width: float = s.BUTTON_WIDTH
    height: float = s.BUTTON_HEIGHT

    def contains(self, x, y):
        return (self.x <= x <= self.x + self.width
                and self.y <= y <= self.y + self.height)

    def draw(self, renderer, selected=False):
        x, y = self.x, self.y
        w, h = self.width, self.height
        color = s.ORANGE if selected else s.GREEN
        border = s.ORANGE if selected else s.DIM_GREEN
        renderer.line(x, y, x + w, y, border)
        renderer.line(x, y + h, x + w, y + h, border)
        renderer.line(x, y, x, y + h, border)
        renderer.line(x + w, y, x + w, y + h, border)
        renderer.text(self.label, x + w / 2, y + h / 2,
                      s.BUTTON_FONT_SIZE, color)
        if selected:
            renderer.text(">", x + 34, y + h / 2, 30, s.ORANGE)
