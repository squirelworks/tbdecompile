# Consolidated findings — 2026-10-16

**Unverified.** From project notes. Source file: `archive/prior/trail/20261016/00-consolidated.md`. The wording below is that note. The password mechanism it points at is [Password](password.md). This page does not add a later finding.

**Unverified.** The full statement that expanded this note is [archive/prior/record/](../archive/prior/record/00-how-to-read.md).

**Verified from project notes.** `CDBSENDCREATE` is ordinal 51 at `12c8:00BC`. Brings the recent corrections and traces into the operating picture. Older notes that treated it as a runtime waypoint are superseded by the finding below.

## 1. CDBSENDCREATE is author-only

**Verified from project notes.** `CDBSENDCREATE` (BAS ordinal 51, segment 12c8 offset 0xbc) creates or rewrites objects from the Instructor UI. It is not on the runtime book-open path. The runtime reader walks the TBK, recognizes `14 00 00` records, and creates objects without calling it. `FUN_12c8_0ef8` (bounds write) is also downstream of the author path.

**Unverified.** Prior notes that listed it as a step between file open and object creation are closed for runtime research. The sheet is `archive/trail/tbwp0025/cdbsendcreate-is-author.md`.

**Verified from project notes.** Cross-check: that sheet records the same ordinal and the same offset. `archive/prior/record/04-objects.md` records the same pair, `12c8:00BC`, ordinal 51. A later packet described the offset as unknown. The sheet and the record both name it.

## 2. WDW traces (tbwp0026)

**Unverified.** Three traces, no record reader. The review is `archive/trail/tbwp0026/trace-review.md`.

- **W16** (11 shots): platform detection, OLE init, 32-bit thunk setup. No book open. Names in the review: `GETPLATFORMREF`, `IS32BITENV`, `GETRUNTIMELOCALIZEDDLL`, `ACXINITIALIZETOOLBOOKSUPPORT`, `ACXOLEINITIALIZE`, `ASYM_STRINGFROMCLSID`, `SETTHUNKINGLAYERSERRORFUNC`, `LOADLIBRARYEX32W`, `GETPROCADDRESS32W`.
- **UTL** (53 shots): post-INITTASK utilities, task collections, help, metrics. No record walk. The review names `GETSTRMGRSTRING`, `PLUGINSVCINIT`, `GETTBKINIPROFILEINT`, `INITMETRICS`, `GHEAPCREATE`, and `SYMLOOKUPNUMBER` among them.
- **BAS** (173 shots): value constructors (`VALUENEWLONG` is a constructor), `OBJFILEOPEN` (frame `0x25A`), stack, chunk walkers. `CDBCHUNKFIND`, `CDBCHUNKLAST`, and `CDBCHUNKEND` walk text separators. They are not the page-record reader. `OBJFILEOPEN` is downstream of the reader.

**Verified from project notes.** No function in those steps reads a far pointer and compares the first word to `0x14`. No literal `14 00 00` appears in the stepped code. `FUN_10b0_00a6` dispatches on type codes including `0x14`. It is a type dispatcher.

**Verified from project notes.** The record reader is still in unstepped BAS. The review's next break is after `CDBFILEOPEN`. A later read, in [Book file](tbk.md), stepped `1048:2174` and then `1178:08B2` through `1160:02CC`. That chain reads an object body by the handle-table length. It was not shown to compare `14 00 00`.

## 3. Password

**Verified from project notes.** The consolidated note's third section is the location of the cipher: TBCBT NE segment 7, Ghidra `Code7:1030`, exports `KEYEDPASSWORDENCRYPTEX`, `MAKEKEYEDPASSWORDEX`, `ENCRYPTEX`, and `DECRYPTEX`. The mechanism is [Password](password.md).

## 4. File-open path status

**Verified from project notes.** SoftICE and WDW both reached `OBJFILEOPEN` and the buffered read in `FUN_1160_03de`. The raw DOS path at `04F3` is skipped when the buffer is satisfied. Dumps of a 4-byte read showed an internal pointer, not a page header. The reader that turns the stream into `14 00 00` records is still unnamed.

## Open

- Runtime record reader (post-`CDBFILEOPEN`, pre-paint).
- Curve, arc, and picture placement beyond bounds-only rectangles and kind-`0400` polygons.
- Author-side binaries for a full Instructor path.
