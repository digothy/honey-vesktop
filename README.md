# Honey for Vesktop

A warm, dark theme for [Vesktop](https://github.com/Vencord/Vesktop) and
[Vencord](https://vencord.dev). Discord's grey ramp is re-tinted umber and
ivory, every panel becomes a hairline-framed housing, names are plain text
(no avatars or role colours), the type is monospaced throughout, and amber is
kept for focus. It is set like a TUI dashboard: every author's messages sit
in a square box with their name and the time set into its top border, and the
top bar reads `H O N E Y / <channel>`.

## Install

**Download:** put `dist/honey.theme.css` in Vencord's themes folder
(Vencord Settings → Themes → *Open Themes Folder*), then enable it.

| OS | Vesktop themes folder |
|---|---|
| Linux | `~/.config/vesktop/themes/` |
| Windows | `%APPDATA%\vesktop\themes\` |
| macOS | `~/Library/Application Support/vesktop/themes/` |

**Online theme:** paste this URL into Vencord Settings → Themes → Online Themes:
`https://raw.githubusercontent.com/digothy/honey-vesktop/main/dist/honey.theme.css`.
It follows updates automatically.

**From source:** `python3 build.py --install` builds the theme and copies it
into Vesktop's themes folder. Set `VESKTOP_THEMES=/path` to use another folder.

## Fonts

The theme names PP Neue Montreal Mono (a commercial face by Pangram Pangram)
for reading and Geist Mono for names and headings. Neither ships with the
theme. Without them it falls back to Geist Mono, then JetBrains Mono, then
DejaVu Sans Mono. To choose your own fonts, copy `snippets/fonts.css` into
Quick CSS.

## Snippets

These are optional. Paste one into Vencord's Quick CSS.

- `snippets/fonts.css`: sets your own fonts, and the top bar's label.

## What it changes

- Focus button: in server channels, the member list button also hides the
  server rail, channel list and user panel, leaving only the conversation.
  Press it again to bring everything back.
  It has its own icon, and its tooltip reads "Focus Mode On" while the sidebars are hidden, "Focus Mode Off" otherwise.
- Minimise, maximise and close buttons are hidden.
- Colours: all of Discord's greys, plus blurple and the red count pills.
- Avatars, role colours, avatar decorations and Nitro name effects are hidden.
  Names are plain text.
- Hidden or quieted: Shop, Quests, the server banner, and the gift, GIF,
  sticker and Apps buttons in the composer. GIFs and stickers are still tabs
  in the emoji picker.
- Focus mode: The Show/Hide Member List button now enables/disables focus mode, removing both side elements from the UI.

## When Discord updates

Some rules target Discord's hashed class names (`.page_pog62O` and similar).
Discord renames these on some updates, and when it does, those rules stop
applying. They are collected in the "Hooks" sections of `src/honey.src.css`.
The colours work through Discord's own variables, so they survive renames.
Pull requests that update the hashes are welcome.

## Layout

```
src/honey.src.css      the theme (the neutral ramp is generated into it)
src/variants/terminal.css  the Terminal look, appended to the base
build.py               builds dist/honey.theme.css (the generated ramp, plus the meta header)
dist/                  the built theme: commit it, users download it
snippets/              optional Quick CSS
```
