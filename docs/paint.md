# Paint

**Unverified.** Shape drawing is in `TB80BAS`. `TB80RTM` owns the window. Reader-level results are the live object and the painters. Author-level results are the create path, and they come second.

## Reader level

**Unverified.** From project notes, cross-checked against `archive/prior/record/05-graphics.md` and the SoftICE print. The reader-painter table is the section Reader painters. Author level is only the create path. An earlier draft put the painter table after the author heading and marked these paragraphs "Verify, and it holds" or "From project notes" without the label used on the rest of the page.

**Verified from project notes.** The project note names polygon painting as TB80BAS segment `0x82`, `PaintPolygon` at offset `0x376` (`FUN_1408_0376`). The listing rule is `0x1000 + (NE − 1) × 8`. NE segment `0x82` is 130 decimal, and `(130 − 1) × 8 + 0x1000 = 0x1408`. Segment `0x82` and Ghidra base `1408` are that one segment. `FUN_1408_0376` copies the count at object `+0x30` and the point-array pointer at `+0x32`, then calls `GDI!POLYGON`.

**Verified from project notes.** Screen position is stored twips divided by 15 when the DPI factors are 96. The function is `ScaleTwipsToScreen`, segment 2, offset `0x1DD` (`FUN_1008_01dd`). The same listing rule puts NE segment 2 at Ghidra base `1008`. The body computes `(coord * factor + 0x2D0) / 0x5A0`, with factors `DAT_1630_01a6` and `DAT_1630_01a8`. Division by 15 is the case where both factors are 96.

**Verified from project notes.** An arc is segment `0x7B`, with four twip pairs starting at object `+0x25`. Under the listing rule, NE `0x7B` is Ghidra base `13D0`. The rename list's `PaintArc` is `FUN_10a0_0558`, a different base. **Unverified:** that `10A0:0558` is the segment-`0x7B` painter. Both addresses are in the notes. The fill the graphics note records is at `+0x18`. Bounds stay at `+0x0F`.

### On-disk graphics records

**Verified from project notes.** A polygon record is a `14 00 00` chunk whose kind word is `0400`. The Book Format print puts that kind at `+0x0C`, the point count at `+0x1A`, and the twip pairs at `+0x22`. **Unverified** as a named load: no function is cited for `+0x1A` or `+0x22`. The live painter reads `+0x30` and `+0x32`, which is the object after load, not that on-disk pair. An earlier note that stored an inline point list at live `+0x22` was superseded by the `+0x30` / `+0x32` reading.

**Verified from project notes.** A content rectangle is bounds only: four twip words and a fill. The graphics chapter adds a zero dword, a fill dword, and the marker `01 00 00 04` after those four words. **Unverified** as a named load. The marker is a file observation.

**Unverified.** Those two record shapes are the ones a diagram page uses: repeated polygons, and rectangles that store only a box and a fill. Page names are not part of the layout.

## Author level

**Verified from project notes.** `CDBSENDCREATE` (ordinal 51, `12c8:00BC`) creates or rewrites objects from the author UI. It is not on the runtime book-open path. `FUN_12c8_0ef8` (`12c8:0EF8`) writes the four bounds words at `+0x0F`, `+0x11`, `+0x13`, and `+0x15` on that author path. The disk `14 00 00` record is a different shape from the structure it copies. See [Book file](tbk.md).

## Handoff

**Unverified.** Two notes describe the shell's paint case. This page does not merge them into one call list.

**Verified from project notes.** The paint-path note says `WM_PAINT` calls `CLIENTTOPAGE`, then BAS ordinal 26, `CDBPAINTCLIENT`.

**Verified from project notes.** The export note for `EGYPTCLIENTWNDPROC` says message `0x0F` is paint, and that the case calls `FUN_1070_0be0`, or `GETUPDATERECT`, or `FUN_1060_0dca`, from the flags at the window struct `+0x124` and `+0x126`. Message `0x14` returns 1, so the default background erase does not run. The entry offset of `EGYPTCLIENTWNDPROC` is not copied here.

## Reader painters

| Painter | Where | GDI |
|---|---|---|
| `PaintPolygon` / `FUN_1408_0376` | `1408:0376` | `POLYGON`. Copies object `+0x30` and `+0x32` to `DS:30AC`. |
| `PaintPolyline` | `13e8:00E6` | `POLYLINE` |
| `PaintRectangle` | `1020:03E4`, and `FUN_1410_0066` | `RECTANGLE` |
| `PaintArc` | `10A0:0558`, `10A0:0458` | `ARC` |
| `PaintEllipse` | `1230:2F1C` | ellipse |
| `PaintRoundRect` | `1230:2278` | round rect |

**Verified from project notes.** `SetPointArray` is `FUN_1408_00d8` (`1408:00D8`), property `0x4050`. It stores the count at `+0x30`, allocates `count * 4` with `OBJNEWNEAR` into `+0x32`, and copies the points.

**Verified from project notes.** `FUN_1058_2ae4` (`1058:2AE4`) registers the draw segment for three classes. Bounds for all three are `+0x0F`, `+0x11`, `+0x13`, `+0x15`.

| Class | Draw segment | Record size | Call |
|---|---|---|---|
| 8, rectangle | `0x1410` | `0x28` | `FUN_1410_0066`, `RECTANGLE` |
| `0xC`, ellipse | `0x13d8` | `0x28` | `FUN_13d8_0066`, `ELLIPSE` |
| `0xD`, rounded rectangle | `0x13e0` | `0x2C` | `FUN_13e0_015a`, `ROUNDRECT`. Radii at `+0x28` and `+0x2A`. |

**Verified from project notes.** An arc traced live is type `0x11`, with bounds at `+0x0F`. The graphics note puts its painter in BAS segment `0x7B` and does not name the function inside that segment.

**Verified from project notes.** Twip scaling is `FUN_1008_01dd` (`1008:01DD`). See [Objects](objects.md).

## Pattern, stroke, fill

**Verified from project notes** for the range check. `LOCKPATTERN` (`1098:0876`) takes a pattern index at `[BP+0x0C]`, accepts 1 through `0x80`, and calls `TOOLBOOKFATAL` outside that range. `UNLOCKPATTERN` is `1098:09FC`. The paint note's pattern codes: `0xFD` hollow, `0xFE` solid paper, `0xFF` solid ink, `1` through `0x80` a pattern. When `DAT_1630_0208` is 0, `0xFE` and `0xFF` are the white and black stock brushes.

**Unverified** as separate store instructions. The same note places a draw object's pattern at `+0x25`, its stroke at `+0x17`, and its fill at `+0x1B`. An earlier listing also saw a pattern index at `+0x17` and `+0x5B`. `+0x17` is already one of the four words `FUN_12c8_0ef8` copies. The notes do not dump both on one object.

**Unverified.** Button pictures and the bitmap bytes are in [Objects](objects.md) and [Resources](resources.md).

## Hit-testing

**Unverified.** No note names a hit-test function or a hit-test offset that this page can cite. The Reader and Author comparison is unpublished. See [Open questions](open-questions.md).
