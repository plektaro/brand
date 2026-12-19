# plektaro – brand kit

Every falkOSS project has its own name, logo, colours and look; falkOSS appears only as publisher.

## The design

- **Mark – a fibre bundle.** Fourteen fibres, straight lines only, run from left to right, cross in a narrow waist and
  branch twice towards both edges: the possibilities of a work – branches, versions, proposals. An ice-white clamp
  holds the waist: the state that counts, merged and signed off. The image comes from topology (a fibre bundle and its
  section) and reads as well as frost on glass or a lightning strike.
- **Small mark (16–48 px):** four heavier fibres that fork once and a heavier clamp – also the favicon.
- **Colours:** near-black `#0D1117`; fibres in three blues `#2B63C6`, `#4C9BFF` (the accent), `#A6D4FF`; the clamp
  ice-white `#E8F4FF`, text `#E6EDF3`. On light grounds the fibres are `#1E3F7A`, `#2B63C6`, `#6FA8E6`, clamp and text
  ink `#14202B`; the accent there is `#2B63C6`.
- **Wordmark:** Oxanium Light (weight 300 of the variable font in `fonts/`, SIL OFL 1.1) as outlines, always
  lowercase.

Everything here is generated: edit `palette.toml` (the colours – the one source; plektaro's design tokens in
plektaro/plektaro carry a copy) and `generate.py` (the drawing) – `brandkit.py` (the export) stays as it is – then run
`python3 generate.py` (needs `rsvg-convert` from Homebrew `librsvg` and `fontTools`: `pip install fonttools`). It writes `svg/`, `png/` and `web/`.

| Use | File |
|---|---|
| GitHub organisation avatar | `png/social/github-avatar-500.png` |
| GitHub social preview, link previews | `png/social/plektaro-social-1280x640.png` |
| Website head (copy to the website) | `web/` – favicon.svg (follows light/dark), favicon.ico, apple-touch-icon.png, icon-192/512.png, social.png, site.webmanifest |
| Headers, documents, profile | `svg/plektaro-lockup-on-dark.svg`, `-on-light.svg` (PNG: `png/lockup/`) |
| Wordmark alone | `svg/plektaro-wordmark-on-dark.svg`, `-on-light.svg` |
| Mark alone (transparent) | `svg/plektaro-mark-on-dark.svg`, `-on-light.svg`; one colour: `-black.svg`, `-white.svg` |
| App-like icon | `png/icon/` (rounded), `png/icon-square/` (edge to edge), `png/icon-small/` (16–48 px) |

## Where it is used

This repository is the brand's one source; the others carry copies of what they show and are updated by copying,
never edited there:

| Repository | Copies |
|---|---|
| `plektaro/website` | `web/`, the lockup and mark on dark (`assets/`) |
| `plektaro/.github` | the lockups in the organisation profile |
| `plektaro/plektaro` | `web/favicon.*` and the lockup on dark in `docs/assets/`; `web/favicon.svg` in the web app's `web/public/` |

## Rules (as for all falkOSS projects)

- One accent colour, near-black or a clear light ground; straight edges where it fits; no glow, neon or gradients
  unless the project's idea needs them.
- A small variant for 16–48 px that still reads.
- A wordmark as outlines (no font needed where it is shown); fonts only under a free licence (e.g. SIL OFL), never
  loaded from a font service – fonts go to `fonts/` with their licence, and into `REUSE.toml`.
- The name is always lowercase.

## Licences and rights

| Files | Licence |
|---|---|
| `palette.toml`, `generate.py`, `brandkit.py`, this README | [MIT](LICENSES/MIT.txt) |
| the artwork: `svg/`, `png/`, `web/` | [CC BY-ND 4.0](LICENSES/CC-BY-ND-4.0.txt) |
| `fonts/Oxanium[wght].ttf` (unchanged, © 2019 The Oxanium Project Authors) | [SIL OFL 1.1](fonts/OFL.txt) |

The artwork may be copied and passed on – also in apps distributed through app stores and in other software – as it
is and naming falkOSS; changed versions may not be passed on. The licence covers the artwork's copyright, not the
name: plektaro's name and brand belong to falkOSS – Falcon Lake Open Source Software gUG (haftungsbeschränkt) i. G., the publisher of plektaro. They may be used to refer to plektaro,
not for other products or in a way that suggests endorsement. **OPEN**: trademark search and registration, and a
review of these terms by someone who knows the law.
