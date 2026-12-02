# Glossary

Each entry is **Verified from project notes** when a file in this repository uses the term that way and names a function or an offset, and **Unverified** when the term is only a name in the notes.

| Term | Meaning | Status |
|---|---|---|
| NE | 16-bit New Executable. `TB80BAS.DLL` is one. | **Verified from project notes.** `archive/prior/maps/bas-ne-to-ghidra.md` |
| Selector | The live segment number for one boot. It changes on the next boot. | **Verified from project notes.** same file |
| Ghidra base | `0x1000 + (NE − 1) × 8`. Not a selector. | **Verified from project notes.** same file |
| `FUN_ssss_oooo` | Listing name: base `ssss`, offset `oooo`. | **Verified from project notes.** the rename tables |
| `CDB*` | Book API exported by `TB80BAS`. Other modules link these. | **Verified from project notes.** `archive/prior/record/20-cdb-obj.md`. Ordinals 1–56 are this prefix |
| `OBJ*` | Object file and object memory inside BAS. Also exported. | **Verified from project notes.** same chapter. Many sit in NE segment 47, Ghidra `1170` |
| Twip | 1/1440 inch. Bounds are stored in twips. | **Verified from project notes.** `FUN_1008_01dd` (`1008:01DD`) divides by `0x5A0` |
| Kind `0400` | On-disk polygon record. Not the live type byte. | **Unverified** as a named load. `archive/sheets/tbwp0033/` |
| Type `0x11` | Arc, seen on a live object at offset `−2`. | **Verified from project notes** as that sheet's live object |
| Script mode | Low bits that choose inline script or a resource. | **Verified from project notes.** `FUN_10d0_12e0` (`10d0:12E0`) |
| Resource type 1 | Bitmap directory. | **Verified from project notes.** `FUN_1028_218a` (`1028:218A`) |
| Resource type 9 | Script resource when the mode is 2. | **Verified from project notes.** `FUN_10d0_12e0` |
| `bfSize` | Length field in a Windows BMP header. | **Unverified** as a named instruction. The bitmap buffer is an 8-byte prefix plus a BMP. `FUN_1118_0820` |
| Author path | Create and rewrite in the author UI. | **Verified from project notes.** `CDBSENDCREATE` at `12c8:00BC`, ordinal 51 |
| Reader level | What the running shell does with an object already loaded. | **Verified from project notes** as the paint handoff, ordinal 26. The widget walker is still unnamed |
| Forwarder | A derived label for a one-call function. | **Verified from project notes** as the collapse rule in `docs/call-graph.md`. Not every one-call function is only a forward |
| `.tbk` / `.sbk` | Same container. One is a book, one is a system book. | **Unverified** as a named compare. `archive/prior/record/02-formats.md` |
| `.tbkx` | A ZIP of a ToolBook 11.5 XML export. | **Verified from project notes** as the export that was produced. `docs/tbkx.md` |
