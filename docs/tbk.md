# Book file

**Unverified.** A `.tbk` is the book container. A `.sbk` uses the same container. Offsets below are file or record offsets from the format notes and from the open path that was stepped. Where the notes do not name the instruction, the line is unverified.

## Container

**Unverified** as a BAS compare. The format notes record this layout, and they cite a virtual call in `tbload` (`FUN_00406a70`, call at `00406aa1`, vtable+4) as the handoff after the marker search. They do not quote a BAS instruction that compares the bytes.

| Item | Bytes or offset | What the format notes say |
|---|---|---|
| Stub | `0xC00` | A PE stub with no useful code. One later open of the same file landed at `0x9EC`. The notes treat `0xC00` as the stub length and `0x9EC` as where that open landed. |
| Marker | `ZZZTBKBOOKLOC` | What `tbload`, through `MINSTB32`, searches for. |
| Magic | `0x22222222` | Follows the marker. |
| Signature | `03 4A 42 4F` | Follows the magic. The store note says the file image it reads starts at these bytes. |
| Version | `01 00 00 08` | The version field in that header. |

Page records in the files the format notes examined begin `80 65 00 05 00 02 02`. Widgets nested in a page begin `14 00 00`. The page name sits at offset `0x0B` of the page record. **Unverified** as a runtime compare: a static search of the disassembled image did not find `14 00 00` used as a compare against a far pointer that then builds an object. The stepped read below uses the length stored in a handle-table entry.

**Verified from project notes.** Property ids recovered from BAS resource type `0x2D1`, id `0x2D0`, are `0x4000` plus a slot. The registrar `FUN_1058_0a98` (`1058:0A98`) writes ids, including `0x4004` (bounds), `0x4023` (script), `0x402E` (text), and `0x4034` (vertices). Names are attached where that resource, or an export the notes compared, attached one. Graphic names from the same resource: `0x4097` normalGraphic, `0x4098` invertGraphic, `0x4099` disabledGraphic, `0x409A` stretchGraphic, `0x409B` checkedGraphic.

## Open path that was stepped

**Verified from project notes** as listing addresses from the 20 October read. Selectors from any one boot are not these bases.

**Verified from project notes.** `1048:2174` opens the book. Each object then hits `1178:08B2`. That calls `1188:04DA` (allocate header and body) and `1188:08D6`. `08D6` calls `1160:02CC`, which reads the body using the length in the handle-table entry. `HUGEGETDATA` was not on that path.

**Verified from project notes.** After the read, `1178:08B2` sends message `0xE` through `1180:02CE` and `1180:03C8`. On the object whose handler was identified, `0xE` calls `FUN_10b0_54e0`, which calls `FUN_10c8_018e` when the error byte is still 0. That is a near-handle fixup.

**Unverified:** the function that walks the nested widgets of a page and classifies each one. The chain above reads an object body. It was not shown to parse a `14 00 00` chunk.

**Verified from project notes.** `CDBFILEOPEN` (ordinal 8) is the export on the open path. The object chapter records that it reaches `OBJFILEOPEN` through the helpers in [Overview](overview.md). `FUN_1160_03de` (`1160:03DE`) is the buffered read wrapper seen on 16 October: it calls `FUN_1258_00a8`, and a satisfied buffer skips the raw read at offset `04F3`. The lesson-open body read is `1160:02CC`, above.

**Unverified.** `CDBCHUNKFIND`, `CDBCHUNKLAST`, `CDBCHUNKEND`, and `CDBSKIPSEP` walk text separators (comma, CR, LF, tab, space).
