Read handoff/SESSION-HANDOFF-2026-12-02.md and continue. This is the first handoff.

## What changed
- New project: a public-release copy of HONEY's Vesktop theme (`~/Projects/HONEY/vesktop/`, left untouched).
- **Terminal look only** (the user's call): the release ships one file, `dist/honey.theme.css` (`@name Honey`). HONEY's Solid and Veil looks, and its look switcher, are left out.
- `src/honey.src.css`, `src/variants/terminal.css`: copied, then scrubbed.
  - The HONEY header was replaced by a generic one. `build.py` writes a Vencord meta block (`@name`, `@author digothy`, `@version`, `@source`).
  - Removed mentions of Zen, Umbriel, Panel.qml, the control center, honey-instrument, HONEY-DESIGN-DIRECTION.md, reviews/, `~/Projects` paths and dated section notes.
  - **Behaviour change:** window buttons are no longer hidden. That rule moved to `snippets/hide-window-buttons.css`.
  - Font stacks now fall back to free faces (Geist Mono, JetBrains Mono, DejaVu Sans Mono) and can be overridden with `--honey-font-read`, `--honey-font-display` and `--honey-font-code`. The Terminal label can be changed with `--honey-label`.
- `build.py`: standalone. Builds `dist/honey.theme.css`. `--install` copies it to the OS's Vesktop themes folder. On this machine that path collides with HONEY's live file, so don't run it here (see CLAUDE.md).
- `snippets/`: focus-mode (was HONEY's `layout-collapsed.css`), hide-window-buttons, fonts.
- The other variants (veil, ember, jewel, ivory, instrument) were left out.
- README, LICENSE (MIT), CLAUDE.md, .gitignore.

## Open items
1. The repo was created **private**. To release it: `gh repo edit digothy/honey-vesktop --visibility public --accept-visibility-change-consequences`. The Online Themes URL in the README only works once it's public.
2. No screenshots yet. Take some on a throwaway server or account (no real conversations), put them in `screenshots/`, and link them from the README.
3. Not yet tested on a stock setup (no PP fonts, a floating WM). Test on another machine, or copy the file in as `honey-release.theme.css` (see CLAUDE.md).
4. Optional: tag `v1.0.0` and make a GitHub release with `dist/honey.theme.css` attached.

## Rollback
| Undo | How |
|---|---|
| The whole project | `rm -rf ~/Projects/honey-vesktop`; `gh repo delete digothy/honey-vesktop` |
| HONEY | Nothing to undo: HONEY wasn't changed |
