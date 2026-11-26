"""Launch the menu independently: python src/menu.py"""
import arcade
from menu_ui import settings as s
from menu_ui.view import MenuView


def run_menu():
    style = (arcade.Window.WINDOW_STYLE_BORDERLESS if s.BORDERLESS
             else arcade.Window.WINDOW_STYLE_DEFAULT)
    window = arcade.Window(
        s.WINDOW_WIDTH, s.WINDOW_HEIGHT, s.TITLE,
        resizable=s.RESIZABLE, fullscreen=s.FULLSCREEN, style=style,
    )
    view = MenuView()
    window.show_view(view)
    arcade.run()
    return view.result


if __name__ == "__main__":
    if run_menu() == "start":
        print("Start shift selected. Gameplay integration is not connected yet.")
