# Segment map

**Verified from project notes.** A listing address in these notes is not a live selector. The Ghidra base used for this load is `0x1000 + (NE segment − 1) × 8`. The block is named `CodeN` or `DataN`. Evidence: `archive/prior/maps/bas-ne-to-ghidra.md`.

A listing address `Code35:1110:04e8` is NE segment 35, offset `0x04E8`. The same file is the full table: one row per segment, with file offset, length, and flags. This page does not copy that table. The segment count for each module is the index row in that file.

**Verified from project notes.** NE segment `0x82` is Ghidra base `1408`, because `(0x82 − 1) × 8 + 0x1000 = 0x1408`. `PaintPolygon` is `FUN_1408_0376`, offset `0x376` in that segment. Evidence: the formula above, and `archive/prior/record/05-graphics.md`.

**Verified from project notes.** NE segment 2 is Ghidra base `1008`. `ScaleTwipsToScreen` is `FUN_1008_01dd`, offset `0x1DD`.

**Unverified** as one function. NE segment `0x7B` is Ghidra base `13D0` by the same formula. The rename list's `PaintArc` is `FUN_10a0_0558`. Those are different bases.

**Verified from project notes.** The RTM crosswalk is `archive/prior/maps/rtm-ne-to-ghidra.md`. An earlier sheet, `archive/trail/tbwp0023/`, drifts by 8 bytes at NE `0x2D`. The later file has `Code45:1160`.

**Verified from project notes.** One boot's live selectors are `archive/prior/maps/wdw-to-ghidra.md`. Selectors change at the next boot. The offset inside the segment does not.

**Unverified.** `TB80OLE` is in the segment table from the unpacked binary. Its HTML export is one raw block and has no segment table. The Ghidra names follow the formula and have not been seen in a listing.

PE files with no NE table, named in that same map file: `TB80ACX`, `TB80ENU2`, `TB80F32L`, `TB80MAIN`, `TB80RMT`, `TB80RUN`, `TB80W32`, `tbload`, `zlib1`.
