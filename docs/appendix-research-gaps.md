# Research gaps

**Verified from project notes** as a list of what the files in this repository do not yet settle. A row is not a finding. Status is Untouched, Partial, or Retired. Conflict means two notes disagree. Counts that the notes print in more than one way are not restated here as a new total. The files are the evidence.

Suggested order of work, from the notes' own next steps: the runtime record reader, the page and background link, curves and arcs, the OpenScript token map, then Reader versus Author paint and hit-testing. Reader versus Author stays open on purpose. [Open questions](open-questions.md) records no offsets for it.

## Book file

| Id | Question | Status | Evidence | Next step |
|---|---|---|---|---|
| GAP-B1 | Which instruction walks a `14 00 00` record into a live object? | Partial, Conflict | The stepped open is `1048:2174` then `1178:08B2` through `1160:02CC` (`docs/tbk.md`). Several sheets under `archive/trail/` still call `CDBSENDCREATE` that reader. The ledger and `docs/consolidated-20261016.md` mark that export author-only. | One stop at the return of `1180:03C8`, for the handle whose body is the page record. `archive/prior/record/10-open.md`. Do not break ordinal 51. |
| GAP-B2 | Where does the runtime dispatcher go when `1180:03C8` returns? | Partial | `docs/tbk.md`. Handle notes in `archive/prior/record/04-objects.md`. One return was captured. The handler for the page-sized record was not. | The same stop as GAP-B1. |
| GAP-B3 | What does `toolbook.lst` load, and in what order, when a lesson runs? | Untouched | Named as a load list in `archive/prior/record/15-system-books.md`. Not watched. | A module list from one open, compared with the file. |
| GAP-B4 | Which author binaries are absent from this repository? | Untouched | The image set the password notes used does not include the program that compares the typed password (`docs/password.md`). | Record the file names that were not in the set. Do not add the binaries here. |

## Records and objects

| Id | Question | Status | Evidence | Next step |
|---|---|---|---|---|
| GAP-R1 | How does a page name its background, on disk and at `+0x47`? | Partial | `docs/objects.md`, `docs/open-questions.md`. The paint note states a far reference at `+0x47` / `+0x49`. No load instruction is named. 2026-12-03: the on-disk far pointer at `+0x47` names a class 4 record (SETTLED "Page records", `tests/test_page.py`). The load instruction is still unnamed. | The instruction that fills `+0x47`, and the on-disk bytes it reads. The on-disk `+0x47` read is done: it names a class 4 record. |
| GAP-R2 | How does a property block expand into live bounds at `+0x0F`? | Partial | `FUN_12c8_0ef8` writes those words on the author path (`docs/paint.md`). The disk record is a different shape. `docs/property-ids.md` separates id `0x4004` from the four words. | The runtime write, which is not ordinal 51. |
| GAP-R3 | Which word of a directory entry is the id, and what is the name-table stride? | Partial, Conflict | Word 0 in the 21 October note. The fourth word in the note on `FUN_1128_1e44`. Name entries: a pointer at `+0x10` and no stride (`docs/open-questions.md`). | One directory entry dumped with the id the button stores. |
| GAP-R4 | What is the type table past `0x11`, including classes `0x14` and `0x19`? | Partial | `docs/paint.md` names `0x11` as an arc seen live. Classes 8, `0xC`, and `0xD` have draw segments. `0x14` and `0x19` are not in that table. 2026-12-03: on-disk classes `0x06`, `0x12`, `0x13`, `0x15`, `0x17`, and `0x19` are in [Graphics records](graphics-records.md). `0x14` is still unnamed. | The class word at record `−2` for one object of each. |

## Paint and graphics

| Id | Question | Status | Evidence | Next step |
|---|---|---|---|---|
| GAP-G1 | Where is the bounds extractor, record to object `+0x0F`? | Partial | Same split as GAP-R2. Author path is named. Runtime path is not. | GAP-R2. |
| GAP-G2 | How does a content rectangle expand at paint time? | Partial, Conflict | `docs/paint.md` marks the on-disk tail Unverified as a named load. Older notes call the shape solved. Both can describe the file bytes. Neither names the painter's load. | The function that reads the four twip words. |
| GAP-G3 | What is the curve and arc control structure, including the point run on a flame-style page? | Partial | `archive/prior/record/05-graphics.md` puts a point run in the page and says a naive walk draws a tangle. No length prefix is proven. 2026-12-03: the on-disk arc is a prototype ellipse (two pairs, a center, radii at `+0x31`/`+0x33`), not four twip pairs. The flame-style curve still has no length prefix. | One record's length prefix or terminator, then the painter. |
| GAP-G4 | Which function paints a curve? | Untouched | No curve painter is named in `docs/paint.md`. | The GDI call that is not `POLYGON` or `ARC`. |
| GAP-G5 | Where do pen and stroke live, given the `+0x17` conflict? | Partial, Conflict | `docs/paint.md`: stroke at `+0x17` in one note, pattern index at `+0x17` in another, and `+0x17` is also a word `FUN_12c8_0ef8` copies. 2026-12-03: the on-disk read puts stroke RGB at `+0x17` and the line style in a separate byte at `+0x22` (SETTLED "Stroke width"). The pattern-index note is still in `docs/paint.md`. | One object where those notes name different fields. |
| GAP-G6 | Are arc angles on disk the same painter as `PaintArc` at `10A0:0558`? | Partial, Conflict | Live arc type `0x11`, painter segment `0x7B` (Ghidra `13D0`). The rename list's `PaintArc` is `FUN_10a0_0558`. `docs/paint.md` leaves them as two addresses. 2026-12-03: `FUN_13d0_0128` is in base `13D0` and writes arc endpoints. It is not shown to be `FUN_10a0_0558`. | The bytes at `13D0` and at `10A0:0558`. |
| GAP-G7 | What is the page-change erase rule, and how long does a GDI object live? | Untouched | `docs/paint.md` says message `0x14` returns 1, so the default erase does not run. No page-change rule is named. | The handler for the page change, and one `DELETEOBJECT` paired with a create. |
| GAP-G8 | How does a diagram's repeated shapes expand at paint time? | Partial, Conflict | Polygon kind `0400` is painted from `+0x30` / `+0x32` (`FUN_1408_0376`). The on-disk count at `+0x1A` has no named load. Older notes call the polygon solved. 2026-12-03: the on-disk class `0x10` walk also reads the count at `+0x30` and the points at `+0x32` (SETTLED "Polygon"). The `+0x1A` load is still unnamed. | The load from `+0x1A` to `+0x30`. |
| GAP-G9 | Reader versus Author paint and hit-testing. | Untouched | Left open on purpose. `docs/open-questions.md` records no offsets. `docs/paint.md` names no hit-test function. | A separate note, when both levels are ready to publish. |

## Resources

| Id | Question | Status | Evidence | Next step |
|---|---|---|---|---|
| GAP-S1 | Which function reads bitmap bytes, and where is the palette bound? | Partial, Conflict | `FUN_1118_0820` copies an 8-byte prefix and then a BMP (`docs/resources.md`). `FUN_1008_0438` was an earlier candidate and was not read. No palette instruction is named. | The call after the copy that selects a palette. |
| GAP-S2 | Directory id word and name-table stride. | Partial, Conflict | GAP-R3. | GAP-R3. |

## OpenScript

| Id | Question | Status | Evidence | Next step |
|---|---|---|---|---|
| GAP-O1 | What is the keyword map, including the count's stride? | Partial | `FUN_1040_0970` classifies bytes. The pool is resource `0x77`. The stride "count times 4" is stated and not tied to an instruction (`docs/openscript-reference.md`). | The instruction that reads the count, then one compile-and-expand round trip. |
| GAP-O2 | Do compile and expand round-trip in Instructor 8? | Untouched | The test is written in `archive/prior/record/06-openscript.md` and not run. | That run, on a short handler, not on a course book. |
| GAP-O3 | Which expression edge cases does `FUN_1008_2d31` not cover? | Partial | The switch at `1008:2DC7` lists arithmetic and the named math functions (`docs/openscript.md`). Integer versus real, and an empty stack, are not in the note. | Those two inputs, at `1008:2DC7`. |
| GAP-O4 | Is a mode-2 script a type 9 resource or a type 10 resource, and is the book mode at `+0x22` or `+0x26`? | Partial, Conflict | `FUN_10d0_12e0` says type 9 and book `+0x22` (`docs/openscript.md`). 2026-12-03: the handler bytes are the type 10 record's count at `+9` (`tests/test_resource_script.py`). The type 9 record with the same id does not hold them. The on-disk book mode in that read is the byte at `+0x26`. The two offsets are not shown to be one field. | One stop in `FUN_10d0_12e0` on a book whose type 10 id is known, naming the offset it tests. |

## Runtime and open path

| Id | Question | Status | Evidence | Next step |
|---|---|---|---|---|
| GAP-U1 | The record reader after the WDW traces. | Partial | WDW reached `OBJFILEOPEN` and `FUN_1160_03de` (`docs/consolidated-20261016.md`). The reader that recognises `14 00 00` is still unnamed. | GAP-B1. |
| GAP-U2 | System-book contract. | Partial | [System books](system-books.md). Handlers in `tb80r.sbk` expand. What they do on a running lesson is not a call log. 2026-12-03: roles, the message path, `forward`, the opening order, and the `TB80.INI` keys are recorded from the on-disk read. No `FUN_` in this repository sends them. | One traced call from a lesson into `tb80r.sbk`, without printing the lesson name. |
| GAP-U3 | 165 runs the disassembler left as data. | Partial | `archive/trail/tbwp0014/undisassembled-regions.md` counts runs of undefined bytes. The script that would disassemble them is described there and not shown as run. | That script's output, filed as a note of which runs became functions. |
| GAP-U4 | 192 versus 199 segments in `TB80BAS`. | Partial, Conflict | `docs/overview.md`. The crosswalk index row records 199. Segment 192 is one row, not a count of rows. | No new count. Cite the crosswalk row. |
| GAP-U5 | SoftICE breaks that were planned and not taken. | Untouched | `docs/softice.md` and `archive/prior/maps/bochs-20261020.md` record stops that did happen. A break that is only in a wish list is not a result. | Take the GAP-B1 stop before adding breaks. |

## Password

| Id | Question | Status | Evidence | Next step |
|---|---|---|---|---|
| GAP-P1 | The 10-byte keyed table. | Untouched | `docs/password.md`. The notes say it was not captured from a live failed password. The empty-key constant and the three adders are published. The table is not. | One capture of the 10 bytes at the failed dialog. |
| GAP-P2 | The program that compares the typed password. | Untouched | `docs/password.md`. It is not in the image set those notes used. | Name the module when it is in hand. |

## Naming and tooling

| Id | Question | Status | Evidence | Next step |
|---|---|---|---|---|
| GAP-N1 | Which `FUN_` bodies are still only a pattern hit? | Partial | `reference/worldview-v1.0.0r5/naming_summary.md` prints successive confirmed totals. `toolbook_naming_progress.md` prints pattern coverage near 17.5 percent. Those are not the same kind of number. | Use the confirmed-name column in `docs/naming.md`. Do not add the pattern list to it. |
| GAP-N2 | Unnamed BAS functions on the open and paint paths. | Partial | The open chain and the painters name some functions and leave the record reader unnamed. | GAP-B1, then the curve painter. |

## Superseded or stale

| What the older line says | What to use instead |
|---|---|
| Pattern coverage near 17.5 percent is the share of functions that have confirmed names. | It is the share a pattern marked nameable. `naming_summary.md` then prints more than one confirmed total, ending at the last table in that file. `archive/prior/rename/README.md` also says 112 confirmed. Do not add those figures together. |
| The per-module unique column adds up to the stated unique total. | `toolbook_naming_progress.md` says 8 of 13 modules were analyzed, leaves later rows as "not analyzed", and prints one total. Blank nameable cells are not zeros. The addition is not checked here. |
| `CDBSENDCREATE` is the record reader. | Retired. Ordinal 51 at `12c8:00BC` is the author create path. Sheets under `archive/trail/` that still say otherwise are stale. `docs/consolidated-20261016.md`. |
| Content rectangles and the polygon are solved, so the paint page should say Verified as a named load. | The live polygon painter is named (`FUN_1408_0376`). The on-disk count at `+0x1A` and the rectangle tail have no named load. `docs/paint.md` keeps that split. |
| `docs/paint.md` used "Verify, and it holds" and "From project notes" as headings, and placed the painter table after the author section. | Those paragraphs now use the same verified-from-project-notes mark as the rest of the page. The painter table is the section Reader painters. Author level is only the create path. |
