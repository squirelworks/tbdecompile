# Objects

**Verified from project notes.** A live object is `0x76` bytes. **Verified from project notes:** `FUN_1278_3be6` (`1278:3BE6`) allocates or reallocates `count * 0x76`. `CDBNEWOBJECT` indexes with `param_6 * 0x76`; the object chapter states that index and does not give the export's offset here. `CDBGETVALUEEX` uses the same stride. See [Overview](overview.md).

Bounds on the live object are four words, left, top, right, bottom, in twips, at `+0x0F`, `+0x11`, `+0x13`, and `+0x15`. **Verified from project notes** as a write on the author path: `FUN_12c8_0ef8` (`12c8:0EF8`), downstream of `CDBSENDCREATE` (`12c8:00BC`, ordinal 51), writes those four words. If its source pointer is null it copies globals `DAT_1630_01FE` through `DAT_1630_0204`. Otherwise the default arm copies four words from that pointer. The disk `14 00 00` record is a different shape from that source. The draw-class registration uses the same four slots for the classes in [Paint](paint.md).

**Verified from project notes.** `FUN_1008_01dd` (`1008:01DD`), `ScaleTwipsToScreen`, converts in place. For each coordinate it computes `(coord * factor + 0x2D0) / 0x5A0`. `0x5A0` is 1440. `0x2D0` is 720. The x factor is `DAT_1630_01a6` and the y factor is `DAT_1630_01a8`. When both factors are 96, that is the same as dividing by 15. The division by 15 is that case.

## Pages and backgrounds

**Verified from project notes** as the script selector's class test. `FUN_10d0_12e0` (`10d0:12E0`) picks a script by the class word at record `−2`. Class 1 is the book. Page and background share one script-mode pair (below). The 21 October paint note states that a class 5 page holds its background as a far reference at `+0x47` / `+0x49`, to a class 4 record. Property `0x4016` asks that object for its size. Property `0x429d` is forwarded when the reference is nonzero.

**Unverified:** the instruction that loads `+0x47`. The paint note states the field. It does not quote the load. The on-disk bytes of that pointer have not been matched to a page record.

**Unverified** as a code site. The store note says the ordered page list hangs off book `+0x10`, and that each row is 13 bytes: background id, page id, page reference, and a zero. It does not name the function that reads `+0x10`.

**Verified from project notes.** Background paint fields, from the same paint note, function not named for the stores: pattern `+0x4B`, second colour `+0x57`, fill `+0x5B`, width `+0x5F`, height `+0x61`.

## Fields

**Verified from project notes.** `FUN_1440_0160` (`1440:0160`) reads the near pointer at object `+0x24`. When byte `+0x33` bit 4 is set and `DAT_1630_148E` is nonzero, it reads `+0x44` instead. `FUN_1170_4098` (`1170:4098`) resolves word 0 of the block into `DAT_1630_2D30` and word 1 into `DAT_1630_2D34` / `DAT_1630_2D36`. `FUN_1440_0160` does not read object `+0x42`.

**Verified from project notes.** The store note identifies word 1 as the text handle and word 0 as the style-run handle. The run block's count is at `+2` and the runs start at `+4`, `0x0B` bytes each. Field paint is a different path: `DRAWTEXT` from a paint context at `param_5+0x4A`, `+0x4C`, and `+0x50`.

**Unverified** as a code site: the store note calls a field class `0xA`. It does not name the instruction that reads that class byte.

### Font table

**Unverified.** Two notes, not shown to be the same table.

**Unverified** as a code site. The paint note says the book's font table is the pointer at book `+0x28`. A style run's word at `+2` is an entry pointer. The value 1 means the field's font at `+0x22`. It does not name the function that reads `+0x28`.

**Verified from project notes** for the lock. `CDBLOCKFONT` (`12b8:0000`) calls `FUN_1030_02fc` and returns 0 on failure. `UNLOCKFONT` is `12b8:146A`. The minor note says the font-table base is `DAT_1630_0136` and the entry size is `0x45` bytes. The reference count it decrements is at `ES:[BX + SI - 0x1C]` with `SI = index * 0x45`.

## Buttons

**Verified from project notes** as the 21 October layout of the block, and as the try order. Object `+0x28` is a near pointer to a graphics block. Block `+0` is a version word (`0x201` or `0x202`). Bit 0 of block `+2` is `stretchGraphic` (`0x409A`). `FUN_1230_18d2` (`1230:18D2`) tries disabled, then invert, then checked, then normal.

**Verified from project notes.** Four slots, `0x12` bytes each. The resource id the note records:

| Picture | Property | Id in the block |
|---|---|---|
| Normal | `0x4097` | `+0x15` |
| Invert | `0x4098` | `+0x27` |
| Disabled | `0x4099` | `+0x39` |
| Checked | `0x409B` | `+0x4B` |

**Verified from project notes.** The same note measures `+6` (resource type), `+8` (width), `+0xA` (height), and `+0x10` (id) from the start of a slot. The normal slot is at block `+0x05`, so the id at slot `+0x10` is block `+0x15`. The same `+0x10` lands on `+0x27`, `+0x39`, and `+0x4B` for the other three slots. `FUN_1128_1e44` (`1128:1E44`) is the function cited for the normal id: the button stores the directory id plus one. Which directory word that id matches is the disagreement in [Resources](resources.md).

**Unverified.** The bytes behind a bitmap id are in [Resources](resources.md).

## Groups

**Unverified** as a code site. The paint note says a group's count is `+0x24`, and that entries at `+0x2E` are 10 bytes: the child, then its left, top, right, and bottom. It names no function for that read, and it says no separate stream-in was found.

## Script mode on the object

**Verified from project notes.** The mode and the resource word depend on the class. The table is in [OpenScript](openscript.md). For an ordinary object the mode is at `+0x0A` and the word is at `+0x0B`.

## Added from the on-disk read, 2026-12-03

opentoolbook8 `148d710`. The class layouts (arc, pie, polyline, line style, packed pictures, hotword, layer list) are in [Graphics records](graphics-records.md). A hotword is a child of its field, not a page object by itself. A layer list is the back-to-front order of one page or background.

## Caption, font, and the background pointer, 2026-12-03

opentoolbook8 `148d710`. The picture slots above are unchanged.

**Button caption.** **Verified from the on-disk read** in SETTLED "Button caption", test `tests/test_button_caption.py`. A class `0x09` button's word at `+0x22` is a near pointer in the button's segment, or 0. When it is not 0, the bytes there are a C string, the caption. The block is an end word, class 0, the characters, and a 0 byte. The window draws that string centered in the bounds, in the stroke color at `+0x17`, after the picture and the frame. A zero word is no caption.

**Button font.** **Verified from the on-disk read** in the same entry. The word at `+0x24` names the font the way a field's `+0x22` does. The entry is in the list at the book record's `+0x28`. The face name starts the entry. The signed word at entry `+0x20` is minus the character height in page units. In the export that height is the point size in 96-dpi pixels times 15, so 10 points is 195 and 12 points is 240.

**Page to background.** **Verified from the on-disk read** in SETTLED "Background" and "Page records", tests `tests/test_background.py` and `tests/test_page.py`. The far reference at page `+0x47` names the background. The class word immediately before that record is 4. The pattern is at `+0x4B`. Fill red, green, and blue are at `+0x5B`, `+0x5C`, and `+0x5D`. A second color is at `+0x57`, `+0x58`, and `+0x59`, and `+0x5A` is 0. This is the field the paint note already states. The instruction that writes `+0x47` is still not named, so GAP-R1 stays partial.
