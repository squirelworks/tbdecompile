# Paint

Shape drawing is in `TB80BAS`. `TB80RTM` owns the window.

## Handoff

Two notes describe the shell's paint case. This page does not merge them into one call list.

The paint-path note says `WM_PAINT` calls `CLIENTTOPAGE`, then BAS ordinal 26, `CDBPAINTCLIENT`.

The export note for `EGYPTCLIENTWNDPROC` says message `0x0F` is paint, and that the case calls `FUN_1070_0be0`, or `GETUPDATERECT`, or `FUN_1060_0dca`, from the flags at the window struct `+0x124` and `+0x126`. Message `0x14` returns 1, so the default background erase does not run. The entry offset of `EGYPTCLIENTWNDPROC` is not copied here.

## Painters

| Painter | Where | GDI |
|---|---|---|
| `PaintPolygon` / `FUN_1408_0376` | `1408:0376` | `POLYGON`. Copies object `+0x30` and `+0x32` to `DS:30AC`. |
| `PaintPolyline` | `13e8:00E6` | `POLYLINE` |
| `PaintRectangle` | `1020:03E4`, and `FUN_1410_0066` | `RECTANGLE` |
| `PaintArc` | `10A0:0558`, `10A0:0458` | `ARC` |
| `PaintEllipse` | `1230:2F1C` | ellipse |
| `PaintRoundRect` | `1230:2278` | round rect |

`SetPointArray` is `FUN_1408_00d8` (`1408:00D8`), property `0x4050`. It stores the count at `+0x30`, allocates `count * 4` with `OBJNEWNEAR` into `+0x32`, and copies the points.

**Verified.** `FUN_1058_2ae4` (`1058:2AE4`) registers the draw segment for three classes. Bounds for all three are `+0x0F`, `+0x11`, `+0x13`, `+0x15`.

| Class | Draw segment | Record size | Call |
|---|---|---|---|
| 8, rectangle | `0x1410` | `0x28` | `FUN_1410_0066`, `RECTANGLE` |
| `0xC`, ellipse | `0x13d8` | `0x28` | `FUN_13d8_0066`, `ELLIPSE` |
| `0xD`, rounded rectangle | `0x13e0` | `0x2C` | `FUN_13e0_015a`, `ROUNDRECT`. Radii at `+0x28` and `+0x2A`. |

An arc traced live is type `0x11`, with bounds at `+0x0F`. The graphics note puts its painter in BAS segment `0x7B` and does not name the function inside that segment.

Twip scaling is `FUN_1008_01dd` (`1008:01DD`). See [Objects](objects.md).

## Pattern, stroke, fill

**Verified** for the range check. `LOCKPATTERN` (`1098:0876`) takes a pattern index at `[BP+0x0C]`, accepts 1 through `0x80`, and calls `TOOLBOOKFATAL` outside that range. `UNLOCKPATTERN` is `1098:09FC`. The paint note's pattern codes: `0xFD` hollow, `0xFE` solid paper, `0xFF` solid ink, `1` through `0x80` a pattern. When `DAT_1630_0208` is 0, `0xFE` and `0xFF` are the white and black stock brushes.

**Unverified** as separate store instructions. The same note places a draw object's pattern at `+0x25`, its stroke at `+0x17`, and its fill at `+0x1B`. An earlier listing also saw a pattern index at `+0x17` and `+0x5B`. `+0x17` is already one of the four words `FUN_12c8_0ef8` copies. The notes do not dump both on one object.

Button pictures and the bitmap bytes are in [Objects](objects.md) and [Resources](resources.md).

## Hit-testing

No note names a hit-test function or a hit-test offset that this page can cite. The Reader and Author comparison is unpublished. See [Open questions](open-questions.md).
