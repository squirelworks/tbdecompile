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

## On-disk classes, 2026-12-03

Taken from opentoolbook8 `148d710`. `SETTLED.md` is the statement. `FINDINGS.md` is the byte read. Course text and media are not copied here. The older rows above stay.

**Arc, class `0x11`.** **Verified from the on-disk read** in SETTLED "Arc" and `tests/test_arc.py`. The record stores two signed pairs at `+0x25` and `+0x29`, a center pair at `+0x2D`, and the half-width and half-height at `+0x31` and `+0x33`. Those five values are a prototype ellipse. The page endpoints are that prototype mapped onto the rectangle at `+0x0F`: the bounds center is the image of the center pair, and each axis scales by the bounds half-size over the stored radius. One record stores pairs `(1866, 5065)` and `(1815, 4620)`, center `(1815, 4845)`, radii `270` and `225`. The window strokes the open arc of the bounds ellipse from the first mapped endpoint to the second, counter-clockwise, in the color at `+0x17`, at the width the byte at `+0x22` names. It is not filled. The word at `+0x35` is not drawn. `TB80BAS` `FUN_10d8_0d58` reads these offsets for class `0x11` and class `0x12`. `FUN_13d0_0128` message `0x4123` writes the two pairs from angles onto that ellipse through `GDIELLIPSEPOINTFROMANGLE`. `FUN_13d0_0128` sits in Ghidra base `13D0`, which is NE segment `0x7B` under the listing rule. That does not by itself make `FUN_10a0_0558` the same function.

**Pie, class `0x12`.** **Verified from the on-disk read** in SETTLED "Pie geometry slots" and "Pie wedge", fixtures `tests/fixtures/otb-pie.tbk` and `tests/fixtures/otb-pie2.tbk`, tests `tests/test_pie.py`. A pie stores the same five fields as an arc, and the record is 59 bytes to its end word. `FUN_10d8_0d58` and `FUN_12d0_06d8` read those offsets for both classes. The painted pie is the filled wedge of the bounds ellipse, counter-clockwise from the first pair to the second, fill at `+0x1B` and stroke at `+0x17`, line style at `+0x22`. A zero radius on either axis, or empty bounds, is not painted. Both pies of `otb-pie.tbk` are that kind. `otb-pie2.tbk` pie 0 stores bounds `1500,1500,4500,5500`, pairs `3996,2006` and `2004,4994`, center `3000,3500`, radii `1500` and `2000`. The byte at `+0x36` is `0xFE` on the pies that were read, the same solid-fill value an ellipse stores at `+0x25`. **Unverified:** a pie with any other pattern byte. `FUN_13d0_0128` message `0x4122` reads the low bits of byte `+0x35`. Its wedge role is not settled from two values.

**Polyline and angled line, class `0x13`.** **Verified from the on-disk read** in SETTLED "Polyline" and "Angled line", fixture `tests/fixtures/otb-line-rect.tbk`, tests `tests/test_polyline.py` and `tests/test_angled_line.py`. The record is 55 bytes. The count is the word at `+0x2D`. The near pointer at `+0x2F` names the stored points, four bytes each. The four signed words at `+0x25` are the minimum x, minimum y, maximum x, and maximum y of those points. The window paints the points in stored order, stroked in the color at `+0x17`, not filled. The bytes at `+0x1A` and `+0x1E` are 0 on the records that were counted. The line an author drew on `otb-line-rect.tbk` is that book's one class `0x13` record, from `(2040, 2955)` to `(240, 5295)` in color `0, 0, 0`.

**Line style.** **Verified from the on-disk read** in SETTLED "Stroke width", tests `tests/test_stroke_width.py` and `tests/test_dotted_line.py`. The byte at `+0x22` of a class `0x8`, `0xC`, `0xD`, `0xE`, `0x10`, or `0x13` record is the line style, matched to the export `LineStyle`: `4` is width 1, `5` is 2, `6` is 3, `9` is 8, `2` is dotted, `1` is none. Widths 4, 5, 6, and 9 stroke at 1, 2, 3, and 8 pixels times the fit scale, at least 1. Style `1` draws no stroke. Style `2` is 1 pixel, dashed, the window's choice of a dotted pen (3 on, 3 off), not a pattern stored in the book. Any other byte is 1 pixel, solid. The color at `+0x17` stays the stroke color.

**Packed pictures, class `0x15` and class `0x19`.** **Verified from the on-disk read** in SETTLED "Class `0x15` paint object" and "Class `0x19` picture", tests `tests/test_paintobject.py`, `tests/test_packed.py`, and `tests/test_picture.py`. Both records are 89 bytes. Bounds are the four signed words at `+0x0F`. The dword at `+0x29` is the unpacked byte count. The dword at `+0x2D` is the stored byte count when the bytes are packed, and 0 when they are stored as is. The word at `+0x4D` is a 1-based row of the huge table at header `+0x104`. That row's third dword is the file offset of the stored bytes. Class `0x15` is a bitmap. The word at `+0x4F` is the palette color count, and the word at `+0x51` names a 40-byte bitmap info header. Class `0x19` is a picture with bounds, a Windows metafile, not a filled shape. The pack codec is the same for both. Each block is a word that counts its codes, then those codes. A code below `0xF6` repeats the next byte the code plus three times. A code of `0xF6` or more copies the next `code - 0xF5` bytes. A block does not start on the last byte of a 64 KB span of the packed bytes. That byte is skipped. A class `0x15` record whose bytes do not unpack to the pixel count is not painted. The window draws a class `0x15` bitmap at the left and top of the bounds, one bitmap pixel per screen pixel times the fit scale. For class `0x19` the reader plays `SetWindowOrg`, `SetWindowExt`, an optional `IntersectClipRect`, and one or two `StretchDIB` records. One `StretchDIB` with `SRCCOPY` is the picture. Two records are `SRCPAINT` then `SRCAND` over the same rectangle. **Unverified** as a named `TB80BAS` unpacker. No `FUN_` is cited for the codec.

**Hotword, class `0x17`.** **Verified from the on-disk read** in SETTLED "Class `0x17`", "Hotwords on the page walk", and "Hotword click", tests `tests/test_class17.py`, `tests/test_hotword_walk.py`, and `tests/test_hotword_click.py`. The record is 17 bytes. The word at `+0x04` is a near pointer to a class `0xA` field. The page walk returns the hotword as a child of that field, not as an object of the page by itself. A field style run whose word at byte 4 is that hotword's near starts the hotword. The range runs to the next run's offset, or to the end of the text. A click on the characters the window drew for that run is a click on the hotword, before buttons are tested, and it runs the hotword's `buttonClick` on the same path as a button. The window paints the field's text once and does not paint the hotword.

**Layer list, class `0x06`.** **Verified from the on-disk read** in SETTLED "Layer list", test `tests/test_layer_order.py`. A page or a background stores one 15-byte class `0x06` record whose word at `+0x08` is that page's or background's near. The word at `+0x02` is a count. The word at `+0x0C` is a trailer handle. That handle's item holds that many near words, the parent's objects, back to front. The word at `+0x00` is at least the count. The window paints in that list order, and a group's children in its own child list. When the list is missing, or does not name the same objects, the stored order stays.
