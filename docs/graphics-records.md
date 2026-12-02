# Graphics records

Reader-level results are the live object and the painters. Author-level results follow, and are marked.

## Reader level

| What | Where | Status | Evidence |
|---|---|---|---|
| Polygon painter | `FUN_1408_0376` (`1408:0376`), NE segment `0x82` | **Verified from project notes** | `archive/prior/record/05-graphics.md`. The segment number and the Ghidra base are the same segment. See `docs/segments.md` |
| Point count | object `+0x30` | **Verified from project notes** | that function copies it |
| Point array | object `+0x32`, 4 bytes a point, stored twips | **Verified from project notes** | same |
| Screen scale | `FUN_1008_01dd` (`1008:01DD`) | **Verified from project notes** | `(coord * factor + 0x2D0) / 0x5A0`. Factors `DAT_1630_01a6`, `DAT_1630_01a8`. Division by 15 is the case where both factors are 96 |
| Arc type | `0x11` | **Verified from project notes** as seen live | `archive/sheets/tbwp0033/` |
| Arc pairs | four twip pairs from `+0x25` | **Verified from project notes** as that sheet's live object | same. Painter segment `0x7B` is **Unverified** as the same function as `FUN_10a0_0558` |
| Arc fill | `+0x18` | **Verified from project notes** as that sheet | same |
| Shell handoff | `WM_PAINT` to `CLIENTTOPAGE`, then BAS ordinal 26 | **Verified from project notes** | `archive/prior/research/rtm-paint-path.md` |
| On-disk polygon | kind `0400` at `+0x0C`, count `+0x1A`, pairs `+0x22` | **Unverified** as a named load | `archive/sheets/tbwp0033/`. The live painter reads `+0x30` and `+0x32`, not this pair |
| Bounds-only rectangle | four twip words and a fill, tail marker `01 00 00 04` | **Unverified** as a named load | same sheet, and `archive/prior/record/05-graphics.md` |
| Raster op | object `+0x1F` | **Verified from project notes** as the BitBlt trace's flag | `archive/prior/record/04-objects.md`. The copy from a source structure is **Unverified** |
| GDI handle | object `+0x3B` | **Verified from project notes** as the field the trace named | same chapter. Which create pairs with it is **Unverified** |
| Stroke words | `+0x17`, `+0x19`, `+0x1B`, `+0x1D` | **Verified from project notes** as a copy by `FUN_12c8_0ef8` | same chapter. [Paint](paint.md) also has a pattern index at `+0x17`. The two notes disagree |

Page names are not part of these layouts.

`SetPointArray` is `FUN_1408_00d8` (`1408:00D8`), property `0x4050`. **Verified from project notes.** It stores the count at `+0x30` and allocates `count * 4` with `OBJNEWNEAR` into `+0x32`. Evidence: `archive/prior/record/05-graphics.md`.

Class registration for rectangle, ellipse, and rounded rectangle is `FUN_1058_2ae4` (`1058:2AE4`). **Verified from project notes.** The table is in `docs/paint.md`.

## Author level

**Verified from project notes.** `CDBSENDCREATE` (ordinal 51, `12c8:00BC`) creates or rewrites objects from the author UI. It is not on the runtime book-open path. Evidence: `archive/trail/tbwp0025/cdbsendcreate-is-author.md`.

**Verified from project notes.** `FUN_12c8_0ef8` (`12c8:0EF8`) writes bounds at `+0x0F`, `+0x11`, `+0x13`, and `+0x15` on that path. The disk `14 00 00` record is a different shape from the structure it copies. Evidence: `archive/prior/record/04-objects.md`.

Reader-versus-Author paint and hit-testing offsets are unpublished. `docs/open-questions.md` records the gap and no offsets.
