# Record and object layouts

Tables. The evidence path is the repo location. A row is **Verified from project notes** only when that file names the function and the offset. Otherwise the row says **Unverified**.

## Book container

| Field | Value | Status | Evidence |
|---|---|---|---|
| Stub | `0xC00` PE stub | **Unverified** as a BAS compare | `archive/prior/record/02-formats.md` |
| Marker | `ZZZTBKBOOKLOC`, magic `0x22222222` | **Unverified** as a BAS compare | same file. Handoff in `tbload` is `FUN_00406a70` at `00406aa1` |
| Signature | `03 4A 42 4F` then version `01 00 00 08` | **Unverified** as a BAS compare | same file |
| Page marker | `80 65 00 05 00 02 02` | **Unverified** as a runtime compare | same file |
| Widget chunk | `14 00 00` | **Unverified** as a runtime compare | `archive/trail/tbwp0026/trace-review.md` found no such compare |
| Page name | offset `0x0B` | **Unverified** as a named load | `archive/prior/record/02-formats.md` |

`.tbk` and `.sbk` are the same container. **Unverified** as a named compare. Evidence: the same format chapter.

## Open path that was stepped

| Step | Address | Status | Evidence |
|---|---|---|---|
| Open | `1048:2174` | **Verified from project notes** | `archive/prior/record/04-objects.md` |
| Per object | `1178:08B2` | **Verified from project notes** | same |
| Allocate | `1188:04DA` | **Verified from project notes** | same |
| Read body | `1188:08D6` calls `1160:02CC` | **Verified from project notes** | same. Length comes from the handle-table entry |
| Buffered read | `FUN_1160_03de` (`1160:03DE`) | **Verified from project notes** | skips raw DOS read at `04F3` when the buffer is satisfied |

`HUGEGETDATA` was not on that path. **Verified from project notes** as the trace note in that chapter.

## Live object

| Field | Offset | Status | Evidence |
|---|---|---|---|
| Size | `0x76` bytes | **Verified from project notes** | `FUN_1278_3be6` (`1278:3BE6`) allocates `count * 0x76`. `archive/prior/record/04-objects.md` |
| Bounds | `+0x0F`, `+0x11`, `+0x13`, `+0x15` | **Verified from project notes** as an author-path write | `FUN_12c8_0ef8` (`12c8:0EF8`), downstream of `CDBSENDCREATE` (`12c8:00BC`, ordinal 51) |
| Background | page `+0x47` / `+0x49`, class 5 to class 4 | **Unverified** as a named load | `archive/prior/research/paint-20261021.md` |
| Page list | book `+0x10`, 13-byte rows | **Unverified** as a named load | `archive/prior/research/store-20261022.md` |
| Field text | word 1 of the block at `+0x24` | **Verified from project notes** | `FUN_1440_0160` (`1440:0160`), `FUN_1170_4098` (`1170:4098`) |
| Style runs | word 0 of that block | **Verified from project notes** | same functions |
| Button pictures | pointer at `+0x28`, normal id at block `+0x15` | **Verified from project notes** | `archive/prior/research/paint-20261021.md`, `FUN_1230_18d2`, `FUN_1128_1e44` |
| Script, ordinary object | mode `+0x0A`, word `+0x0B` | **Verified from project notes** | `FUN_10d0_12e0` (`10d0:12E0`) |
| Script, book | low two bits of `+0x22`, word `+0x24` | **Verified from project notes** | same function |
| Script, page and background | mode `+0x30`, word `+0x2A` | **Verified from project notes** | same function |
| Group | count `+0x24`, 10-byte entries at `+0x2E` | **Unverified** as a named load | paint note above |

## Resources

| Field | Value | Status | Evidence |
|---|---|---|---|
| Directory | `OBJGETHDRLONG((type + 5) * 4)` | **Verified from project notes** | `FUN_1028_218a` (`1028:218A`) |
| Count | directory `+0x02` | **Unverified** as a separate load instruction | `archive/prior/research/paint-20261021.md` |
| Id table | near pointer `+0x0E`, 8-byte entries | **Unverified** as a separate load | same note. Word 0 versus the fourth word is unresolved. `FUN_1128_1e44` (`1128:1E44`) matches the fourth word |
| Names | near pointer `+0x10` | **Unverified** stride | same note |
| Bitmap bytes | 8-byte prefix, then a BMP | **Verified from project notes** copy | `FUN_1118_0820` (`1118:0820`). Length from `bfSize` is **Unverified** as a named instruction |
| Type 1 | bitmap | **Verified from project notes** | same paint note |
| Type 9 | script when mode is 2 | **Verified from project notes** | `FUN_10d0_12e0` |
| Type `0x13` | shared script | **Verified from project notes** as a separate request | same function |

Property ids the registrar writes are in `docs/tbk.md`. **Verified from project notes:** `FUN_1058_0a98` (`1058:0A98`).
