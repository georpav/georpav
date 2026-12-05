# madeprecise — brand

**Final logo: R2 “Sketch grid”** (chosen 2026-12-05).

The mark is built on a 5 × 5 grid: two nested corners, two sketch points, and dashed
construction lines in the gaps. The wordmark is lowercase `madeprecise` in Archivo Bold;
the dot of the **i** is the same sketch point as in the mark, and the text sits on a dashed baseline.

All SVGs are **outlined** (text converted to paths), so they look identical everywhere,
with no font installed.

## Files

| Path | Use |
|---|---|
| `logo/madeprecise-lockup-{light,dark}.svg` | Main logo: mark + wordmark |
| `logo/madeprecise-wordmark-{light,dark}.svg` | Wordmark only |
| `logo/madeprecise-mark-{light,dark}.svg` | Mark with construction lines |
| `logo/madeprecise-mark-solid-{light,dark}.svg` | Mark without construction lines (small sizes) |
| `icon/madeprecise-icon-{light,dark}.svg` | App / avatar tile |
| `icon/favicon.svg` | Website favicon (dark tile, solid mark) |
| `png/` | PNG exports (lockups @3x, mark 1024, icons 512, avatar 1080, favicons 16–512) |

`light` = for light backgrounds, `dark` = for dark backgrounds. SVGs have transparent
backgrounds, except the icon tiles.

## Colours

| Role | On light | On dark |
|---|---|---|
| Accent (mark, i-dot) | `#F28A12` | `#FF9F2E` |
| Ink (wordmark) | `#1E2227` | `#F4F5F7` |
| Construction lines | `#B9C0CA` | `#3E4652` |
| Background | `#FFFFFF` | `#111418` |

## Type

- **Archivo** 600/700: logo and headings
- **Inter** 400–600: body text
- **IBM Plex Mono** 500: labels, dimensions, code

All are free on Google Fonts (SIL OFL).

## Rules

- Below about 48 px use the **solid** mark (`mark-solid`, `favicon`): the dashed lines turn to noise.
- Clear space around the lockup: at least the width of one grid cell (1/5 of the mark).
- Don't recolour the mark outside the palette above, and don't stretch it.

## Regenerating

```bash
pip install fonttools
curl -sL -o /tmp/archivo700.ttf "$(curl -s 'https://fonts.googleapis.com/css2?family=Archivo:wght@700' | grep -o 'https://[^)]*\.ttf' | head -1)"
python3 brand/tools/build.py /tmp/archivo700.ttf brand
node brand/tools/render.js   # needs Playwright; rewrites brand/png/
```
