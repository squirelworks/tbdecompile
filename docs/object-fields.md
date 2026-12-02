# Object fields

**Verified from project notes.** A live object is `0x76` bytes. `FUN_1278_3be6` (`1278:3BE6`) allocates `count * 0x76`. Fields already in [Records](records.md) are not repeated here. Evidence for the rows below is `archive/prior/record/04-objects.md` unless a row names another file.

| Offset | What the notes say | Status |
|---|---|---|
| `+0x0F`, `+0x11`, `+0x13`, `+0x15` | Bounds, twips. `FUN_12c8_0ef8` (`12c8:0EF8`) writes them on the author path. | **Verified from project notes** as that write. The runtime load is **Unverified**. |
| `+0x17`, `+0x19`, `+0x1B`, `+0x1D` | Four words the same function copies from a source structure at `+0x3E`, `+0x40`, `+0x42`, `+0x44`. | **Verified from project notes** as the copy. The disk `14 00 00` record is not that source. |
| `+0x1F` | BitBlt raster-op flag. | **Verified from project notes** as the flag the BitBlt trace named. An earlier note that the bits are copied from a source at `+0x0A`, `+0x0C`, and `+0x0E` was not re-checked. **Unverified.** |
| `+0x30` | Point count, word. `FUN_1408_0376` copies it. | **Verified from project notes.** |
| `+0x32` | Point-array far pointer, 4 bytes a point, stored twips. | **Verified from project notes.** |
| `+0x3B` | A GDI handle. | **Verified from project notes** as the trace's name for the field. Which create pairs with it is **Unverified**. |
| `+0x47` / `+0x49` | Far reference from a class 5 page to its class 4 background. Property `0x4016` asks that object for its size. Property `0x429d` is forwarded when the reference is nonzero. | **Unverified** as a named load. Evidence: `archive/prior/research/paint-20261021.md`. |
| `+0x52` | A per-pin index. Pins that share point bytes draw on top of each other when the index is not applied. | **Verified from project notes** that the field is named. How paint uses it is **Unverified**. |

**Verified from project notes.** `FUN_12c8_0ef8` is downstream of `CDBSENDCREATE` (ordinal 51, `12c8:00BC`). That export is the author create path. It is not the book-open reader. One thunk from `FUN_13d0_0822` reaches ordinal 51 and tests author-UI bytes. It is not the open loop.

**Unverified.** The ordered page list hangs off book `+0x10`. Each row is 13 bytes: background id, page id, page reference, and a zero. No load instruction is named. Evidence: `archive/prior/research/store-20261022.md`.

**Unverified.** A group's count is `+0x24`. Entries at `+0x2E` are 10 bytes: the child, then left, top, right, and bottom. No separate stream-in was found.

**Unverified** as a general format. One store note describes a handle-table entry of `0x18` bytes whose in-memory status byte differed from the file. The file offsets of that one book are not repeated here.
