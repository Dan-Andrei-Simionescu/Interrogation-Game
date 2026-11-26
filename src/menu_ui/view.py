import arcade
from .renderer import Renderer
from .screens import SCREENS


class MenuView(arcade.View):
    def __init__(self, on_start=None, on_exit=None):
        super().__init__()
        self.renderer = Renderer(self.window.width, self.window.height)
        self.screens = SCREENS
        self.page = "menu"
        self.selected = 0
        self.elapsed = 0.0
        self.result = None
        self.actions = {
            "start": on_start or self.window.close,
            "exit": on_exit or self.window.close,
        }

    @property
    def screen(self):
        return self.screens[self.page]

    def on_show_view(self):
        self.window.default_camera.use()
        self.renderer.resize(self.window.width, self.window.height)

    def on_resize(self, width, height):
        self.renderer.resize(width, height)

    def on_draw(self):
        self.clear(color=(0, 0, 0))
        self.screen.draw(self.renderer, self.selected, self.elapsed)

    def on_update(self, delta_time):
        self.elapsed = (self.elapsed + delta_time) % 1.0

    def choose(self, action):
        if action in self.screens:
            self.page = action
            self.selected = 0
        elif action in self.actions:
            self.result = action
            self.actions[action]()
        else:
            raise ValueError(f"Unknown menu action: {action}")

    def on_key_press(self, key, modifiers):
        count = len(self.screen.buttons)
        if key == arcade.key.ESCAPE:
            self.choose(self.screen.escape_action)
        elif key in (arcade.key.ENTER, arcade.key.SPACE) and count:
            self.choose(self.screen.buttons[self.selected].action)
        elif key == arcade.key.UP and count:
            self.selected = (self.selected - 1) % count
        elif key == arcade.key.DOWN and count:
            self.selected = (self.selected + 1) % count

    def button_at(self, x, y):
        x, y = self.renderer.to_local(x, y)
        for index, button in enumerate(self.screen.buttons):
            if button.contains(x, y):
                return index
        return None

    def on_mouse_motion(self, x, y, dx, dy):
        index = self.button_at(x, y)
        if index is not None:
            self.selected = index

    def on_mouse_press(self, x, y, button, modifiers):
        if button == arcade.MOUSE_BUTTON_LEFT:
            index = self.button_at(x, y)
            if index is not None:
                self.selected = index
                self.choose(self.screen.buttons[index].action)
