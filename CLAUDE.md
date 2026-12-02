# honey-vesktop

The public release of HONEY's Vesktop theme. **Copied** from
`~/Projects/HONEY/vesktop/` on 2026-12-02. HONEY keeps its own copy, which
drives the live desktop: changes here don't flow to HONEY, and changes there
don't flow here. Port them by hand.

## Rules
- **For general release.** Nothing personal or HONEY-specific: no `~/Projects` paths, and no
  mentions of Umbriel, Zen, Lacquer, QML or `honey-*` scripts, and nothing from
  `~/.config/honey/`. Before every push, run this grep (it should print nothing):
  `grep -rniE 'umbriel|zen\b|qml|projects/|\.config/honey|'"$USER" --exclude-dir=.git --exclude=CLAUDE.md --exclude-dir=handoff .`
- **Never commit font files.** The PP fonts are commercial. The theme only names them, with free fallbacks.
- `dist/` is committed: it's what users download and what Online Themes URLs point at.
  Rebuild with `python3 build.py` after any change in `src/` and commit both.
- Bump `VERSION` in `build.py` for any release that users should notice.
- **One look only: Terminal.** The user chose this on 2026-12-02. HONEY's Solid and Veil looks, and its
  look switcher (`honey-vesktop-theme`), are deliberately left out. Don't add them back unless asked.
- Defaults must suit a stock setup. Anything for an unusual setup goes in `snippets/`. Exception, by the user's choice: the focus button and hidden window buttons are part of the theme.

## Test
**Don't run `build.py --install` on this machine.** It writes `~/.config/vesktop/themes/honey.theme.css`,
which is HONEY's live theme file (`honey-vesktop-compose` rewrites it), so the two would overwrite each other. To test, copy
`dist/honey.theme.css` to `~/.config/vesktop/themes/honey-release.theme.css`, enable it, and turn HONEY's off.
