# SoftICE and live stops

**Unverified.** Live stops in these notes were taken on Windows 98. SoftICE was the debugger inside the guest until the later Bochs sessions, which keep the debugger outside the guest. A selector dies at the next boot. The offset inside the NE segment does not. The breakpoint that survives is an export (`TB80BAS!OBJFILEOPEN`, or `TB80BAS.Ordinal_8`) or a Ghidra offset after `MAP` has given the selector.

**Unverified.** The printable card is [reference/worldview-v1.0.0r5/SoftICE/SoftICE_Notes.pdf](../reference/worldview-v1.0.0r5/SoftICE/SoftICE_Notes.pdf). The procedure notes in the previous statement are [archive/prior/manual/sources/appendix-g-softice.md](../archive/prior/manual/sources/appendix-g-softice.md) and [archive/prior/manual/sources/appendix-l-bochs.md](../archive/prior/manual/sources/appendix-l-bochs.md).

## Window classes

**Unverified.** `TB80RTM` owns `TBKMain`, `TBKClient`, `TBKChildWindow`, `TBKReserved_1`, and `SchedulerWndTB80`. A click is delivered to `TBKClient`. The shell's own names for the same frame are `MAINWNDPROC`, `EGYPTCLIENTWNDPROC`, `EGYPTCHILDWNDPROC`, and `EGYPTNOTIFYPROC`.

**Verified from project notes.** `EGYPTCLIENTWNDPROC` switches on the message. `0x0F` is paint: `FUN_1070_0be0`, or `GETUPDATERECT`, or `FUN_1060_0dca`, from the flags at the window struct `+0x124` and `+0x126`. The paint-path note says `WM_PAINT` calls `CLIENTTOPAGE` and then BAS ordinal 26. The two descriptions are not merged on [Paint](paint.md).

## Polygon, arc, rectangle

**Verified from project notes.** `PaintPolygon` is `FUN_1408_0376` (`1408:0376`), BAS segment `0x82` offset `0x376`. It copies the word at object `+0x30` and the far pointer at `+0x32` and calls `GDI!POLYGON`. Points are 4 bytes each, stored twips. `ScaleTwipsToScreen` is `FUN_1008_01dd` (`1008:01DD`). With `DAT_1630_01a6` and `DAT_1630_01a8` at 96, the scale is the same as dividing by 15. The function itself is `(coord * factor + 0x2D0) / 0x5A0`.

**Verified from project notes.** A breakpoint left on `GDI!POLYGON` or on `1408:0376` freezes SoftICE as soon as a page scrolls. Clear it before the next stop.

**Verified from project notes.** An arc that was traced is type `0x11`. The SoftICE note puts the painter in BAS segment `0x7B` and the object pointer at `[BP+4]`. Bounds are twips at `+0x0F`. Fill is at `+0x18`. The graphics note adds four twip pairs at `+0x25`, `+0x29`, `+0x2D`, and `+0x31`. `PaintArc` / `PaintArcAlt` in the rename list are `FUN_10a0_0558` and `FUN_10a0_0458`, which is a different segment from `0x7B`. Both addresses are in the notes. They have not been shown to be the same routine.

**Verified from project notes.** The rectangle painter in the SoftICE note is segment `0x83`, reading bounds at `+0x0F` and calling `GDI!RECTANGLE`. The rename list has `PaintRectangle` at `FUN_1020_03e4`. Class 8 is registered on segment `0x1410` with `FUN_1410_0066`. Three rectangle sites, not one.

**Verified from project notes.** `GDI!PIE` is not the pie call. Pie wedges go through `GDIELLIPSEPOINTFROMANGLE` (property `0x4123`) and the arc geometry.

## What a dump was

**Unverified.** Early captures that looked like memory were SoftICE console logs. A later session with expert mode produced object and page dumps. A dump is evidence for the instruction it was taken at, after the selector is matched back to an NE offset. The crosswalk of one boot's selectors is [archive/prior/maps/wdw-to-ghidra.md](../archive/prior/maps/wdw-to-ghidra.md).

## File read seen live

**Verified from project notes.** `OBJFILEOPEN` calls `FUN_1160_03de` (`1160:03DE`). On the boot that was written down, the call site was `36E7:201B` and the callee was `36F7:03DE`. `36E7` was NE segment `0x2F` (Ghidra `1170`). `36F7` was NE segment `0x2D` (Ghidra `1160`). The check the notes give is `(NE index − 1) × 8 + 0x1000`. A satisfied buffer skips the raw read at offset `04F3`.

**Verified from project notes.** The lesson-open body read is a different offset in the same segment: `1160:02CC`. See [Book file](tbk.md).
