# Book-open call chain

**Verified from project notes.** This is the read that was stepped. Addresses are Ghidra bases, `0x1000 + (NE segment − 1) × 8`, not the selectors of one boot. Evidence: `archive/prior/record/04-objects.md` and [Book file](tbk.md).

`CDBSENDCREATE` is not on this chain. It is ordinal 51 at `12c8:00BC`, the author create path. Older sheets that call it the record reader are superseded. See [16 October note](consolidated-20261016.md).

| Step | Address | What the trace says |
|---|---|---|
| 1 | `CDBFILEOPEN`, ordinal 8 | The export on the open path. It reaches `OBJFILEOPEN` through `FUN_1048_1cc4`, `FUN_1030_02fc`, `FUN_1048_1766`, and `FUN_1048_2174`. |
| 2 | `1048:2174` | Opens the book. |
| 3 | `1178:08B2` | One call per object. |
| 4 | `1188:04DA` | Allocates the header and the body. |
| 5 | `1188:08D6` | Calls `1160:02CC`. |
| 6 | `1160:02CC` | Reads the body. The length is the handle-table entry's length. `HUGEGETDATA` was not on this path. |
| 7 | `1180:02CE` then `1180:03C8` | After the read, `1178:08B2` sends message `0xE`. |

**Verified from project notes.** On the object whose handler was identified, message `0xE` calls `FUN_10b0_54e0`, which calls `FUN_10c8_018e` when the error byte is still 0. That is a near-handle fixup, not the file read.

**Verified from project notes.** A different stop, 16 October, saw the buffered wrapper `FUN_1160_03de` (`1160:03DE`). A satisfied buffer skips the raw read at offset `04F3`. The lesson-open body read in the table above is `1160:02CC`, the same segment, a different offset.

**Unverified.** The function that walks nested `14 00 00` widgets and builds each object. The chain reads an object body by the handle-table length. It was not shown to compare those three bytes.

**Unverified.** Which handler `1180:03C8` returns for the page-sized record. The return that was captured was a different handle. The next stop the notes name is the instruction after that call.

**2026-12-03.** The script messages after the file is open, `enterSystem` through `firstIdle`, and `forward`, are in [System books](system-books.md). They are not steps of this call chain. No address in the table above is claimed as the sender.
