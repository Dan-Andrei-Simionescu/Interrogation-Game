# Proposed project structure

```text
Interrogation-Game/
├── requirements.md
├── roadmap_level.md
├── src/
│   ├── main.py
│   ├── config.py
│   ├── assets/
│   ├── menu_ui/
│   │   ├── settings.py
│   │   ├── screens.py
│   │   └── view.py
│   ├── gameplay/
│   │   ├── view.py
│   │   └── session.py
│   ├── firewall/
│   │   ├── packet.py
│   │   └── rules.py
│   ├── text_level/
│   └── ui/
│       ├── button.py
│       ├── renderer.py
│       ├── background_manager.py
│       └── OpenGL_features.py
└── tests/
```

## What goes where

- `main.py` - starts the game and switches between screens.
- `config.py` - shared settings like window size and asset paths.
- `assets/` - images, fonts, etc.
- `menu_ui/` - main menu and other menu screens.
- `gameplay/` - actual gameplay, progress and score.
- `firewall/` - packets, rules and checking the player's decisions.
- `text_level/` - dialogue, news and story.
- `ui/` - reusable buttons, rendering and CRT effects.
- `tests/` - tests for the game logic.

## For now

- Keep the menu separate from the existing game until both are ready.
- Eventually use one Arcade window and different views for the menu and gameplay.
- Keep packet logic separate from drawing and input.
- Move shared code into `ui/` once both parts need it.
- Only add files when we actually need them.

This is just a proposed structure, no need to move everything right now. We can change it as the game develops.
