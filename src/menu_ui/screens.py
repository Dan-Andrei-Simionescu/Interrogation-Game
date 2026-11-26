from dataclasses import dataclass
from typing import Callable
from .button import Button
from . import settings as s


@dataclass(frozen=True)
class Screen:
    buttons: tuple[Button, ...]
    draw_content: Callable
    footer: str
    escape_action: str

    def draw(self, renderer, selected, elapsed):
        renderer.draw_background()
        renderer.text("THE BRAIN // NETWORK SECURITY", 150, 865, 24,
                      s.MUTED_GREEN, "left")
        renderer.text("TERMINAL 01", 1250, 865, 24, s.MUTED_GREEN, "right")
        renderer.line(150, 830, 1250, 830)
        renderer.line(150, 164, 1250, 164)
        renderer.text(self.footer, 700, 124, 19, s.MUTED_GREEN)
        self.draw_content(renderer, elapsed)
        for index, button in enumerate(self.buttons):
            button.draw(renderer, index == selected)


def draw_main(renderer, elapsed):
    renderer.text(s.TITLE, 700, 713, 89, s.BRIGHT_GREEN)
    renderer.text("PACKET INSPECTION TERMINAL", 700, 622, 32)
    renderer.text("Protect The Brain. Serve The Cause.", 700, 570, 23,
                  s.MUTED_GREEN)
    cursor = "_" if elapsed < 0.5 else " "
    renderer.text("SYSTEM ONLINE // AWAITING OPERATOR " + cursor,
                  700, 204, 22, s.MUTED_GREEN)


def draw_help(renderer, elapsed):
    renderer.text("OPERATOR BRIEFING", 700, 728, 52, s.BRIGHT_GREEN)
    instructions = (
        "01. Read the current network security rules.",
        "02. Inspect each incoming packet's details.",
        "03. Ask about its activity if needed.",
        "04. Permit or deny entry based on the rules.",
    )
    for index, text in enumerate(instructions):
        renderer.text(text, 215, 610 - index * 65, 28, s.GREEN, "left")
    renderer.text("Protect The Brain from malicious packets.",
                  700, 374, 25, s.MUTED_GREEN)


def make_button(label, action, row):
    return Button(label, action, s.BUTTON_X,
                  s.BUTTON_TOP - row * s.BUTTON_SPACING)


SCREENS = {
    "menu": Screen(
        buttons=(
            make_button("START SHIFT", "start", 0),
            make_button("HOW TO PLAY", "help", 1),
            make_button("EXIT", "exit", 2),
        ),
        draw_content=draw_main,
        footer="UP/DOWN: SELECT   ENTER: CONFIRM   ESC: EXIT",
        escape_action="exit",
    ),
    "help": Screen(
        buttons=(make_button("BACK TO MENU", "menu", 2),),
        draw_content=draw_help,
        footer="ENTER / ESC: RETURN TO MENU",
        escape_action="menu",
    ),
}
