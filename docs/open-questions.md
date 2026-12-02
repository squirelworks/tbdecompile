# Open questions

## Reader and Author

**Unverified.** The comparison of paint and hit-testing between Reader and Author is unpublished. This page records no offsets for it. No hit-test function is named in the notes this write-up uses.

## Not settled against the notes

**Unverified.** These are the claims this write-up was asked to carry and could not tie to one instruction, or that two notes state differently. The pages above keep the longer form.

- Product box name 8.0 against the notes' ToolBook II 8.1. The header bytes `01 00 00 08` are what the format notes record. No version-resource offset was quoted.
- A count of 192 segments in `TB80BAS`. The crosswalk's index row for the BAS listing records 199. Segment 192 is one row of that table.
- `FUN_1028_203c` as the script loader. The symbol map names `1028:203C` `CDBGETHANDLERBREAKCOUNT`. The selector the notes read is `FUN_10d0_12e0` (`10d0:12E0`).
- Low 2 bits of the flags at object `+0x0A`. `FUN_10d0_12e0` says "mode" at `+0x0A`, and "low two bits" only for the book at `+0x22`.
- `FUN_1028_2e9c` as the caller of `FUN_1028_218a`. The entry is in the symbol map. No note describes the call.
- Name-table entries of 4 bytes. The directory note gives a near pointer at `+0x10` and no stride.
- Which word of an 8-byte directory entry is the id: word 0 in the 21 October note, the fourth word in the note on `FUN_1128_1e44` (`1128:1E44`).
- A quoted instruction that subtracts 1 to form the directory search key. One stop annotated its key as type, id minus 1, file, and a button stores the id plus one.
- `FUN_1008_0438` as the reader of bitmap bytes. The copy the 21 October note names is `FUN_1118_0820` (`1118:0820`). The body of `FUN_1008_0438` was not read.
- The instruction that loads the background pointer at page `+0x47`, and the on-disk form of that pointer.
- The book's font-table pointer at `+0x28` and the lock table at `DAT_1630_0136` as one table.
- The body of `TBXEXECSCRIPT` (`1268:060C`).
- `TB80FLT` as only the filter for a pasted foreign file. Filter registration is `FUN_1028_2680`. Clipboard paste is described on BAS segment 1578, with no tie to `TB80FLT`.
- The function that walks nested widgets inside a page. The stepped open reads an object body by the handle-table length (`1178:08B2` through `1160:02CC`).
