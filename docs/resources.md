# Resources

**Verified from project notes.** Resource directories live in `TB80BAS`, one directory per type. `TB80BMP` ordinal 3 reads a DIB. `TB80FLT` registers import filters (`FUN_1028_2680` at `1028:2680`, `TBREGISTERFILTER`). The lookup of an id already stored in the book is the directory below.

## Directory lookup

**Verified from project notes.** `FUN_1028_218a` (`1028:218A`) is `OBJGETHDRLONG((type + 5) * 4)`. The first argument is the resource type. The dword it returns is an object reference to that type's directory, not a file offset. One stop at this function (live `2B9F:218A`, same Ghidra address) was called with type 9 and returned an object reference.

**Unverified.** The 21 October note gives the directory this layout:

| Offset | What |
|---|---|
| `+0x02` | Count |
| `+0x0E` | Near pointer to the id table. Each entry is 8 bytes. Word 0 is the id that is searched. Words at `+2` and `+4` are the resource object. |
| `+0x10` | Near pointer to names |

**Unverified:** `FUN_1028_2e9c` (`1028:2E9C`) as the caller. The symbol map lists that entry. No note describes its body or a call to `FUN_1028_218a`.

**Unverified:** names as 4 bytes each. The note says the names are a near pointer at `+0x10` and does not give the stride.

**Unverified** as a single rule for which word is the id. The same 21 October note says word 0 of the 8-byte entry is the id that is searched. A later claim, `FUN_1128_1e44` (`1128:1E44`), says that function accepts a match only when the scanned word is the fourth word of the entry, and that a button stores that id plus one. The two notes disagree.

**Verified from project notes.** The 21 October note states the field offsets above as the layout of the directory object. It does not name a separate instruction for the load of `+0x02`, `+0x0E`, or `+0x10`. `+0x0E` and `+0x10` are near pointers in that note, not inline arrays.

**Unverified** as a quoted subtract. The stop at `FUN_1028_218a` recorded its key words as type, id minus 1, and file. A button stores the directory id plus one. See [Objects](objects.md). No note quotes the instruction that subtracts 1.

## Types used by script and bitmap

**Unverified.** From the same note:

| Type | Use |
|---|---|
| 1 | Bitmap |
| 9 | Script resource, when the script mode is 2. See [OpenScript](openscript.md). |
| `0x13` | Shared script. A separate request from the per-object mode. 2026-12-03: the on-disk record is 15 bytes, pointer at `+9`, handler at the first `80 81`. See [OpenScript](openscript.md). |
| 10 | The handler bytes when the script mode is 2. The type 9 row with the same id does not hold those bytes. `FUN_10d0_12e0` still names type 9 for the lookup. |

## Stored bitmaps

**Verified from project notes** for the copy. `FUN_1118_0820` (`1118:0820`) copies the bytes. If bit 0 of the resource object's `+8` is clear, they are the near block at `+9`. If it is set, `HUGEGETDATA` reads them. The object's first word must be `0x201` for the bitmap message.

**Verified from project notes.** The buffer that note describes is an 8-byte prefix and then a Windows BMP. Word 0 of the buffer is `0x0201`. Word 1 is `0x0001`; the only read of it rewrites an old version-8 buffer. `BM` is at `+8`. The info header is at `+0x16`. Word 9 of the buffer is `bfOffBits`.

**Unverified** as a named instruction: take the bitmap length from `bfSize` in the `BM` header. That is the note's conclusion. It also says the prefix dword and `bfSize + 8` were not the same value on every bitmap it scanned. The instruction that reads `bfSize` is not named.

### Extract call order

**Verified from project notes** as the 14 October reading of `FUN_1028_23ec` (`1028:23EC`). `RESMGREXTRACT` is `FUN_1028_23ec(0, ...)`. `RESMGREXTRACTGDI` is `FUN_1028_23ec(1, ...)`.

**Verified from project notes.** When `param_2` is 0, the function builds a message and calls `RESMGRSENDMESSAGE`. When `param_2` is not 0, it calls `FUN_1028_2e76` (`1028:2E76`) to open the resource, then either `FUN_1008_0438` (`1008:0438`) if `param_1` is 0, or `FUN_1028_341c` and `FUN_1028_32c8` if `param_1` is not 0. It calls `OBJUNLOCK` before returning. `param_1` selects the flavor (0 simple, 1 GDI). `param_2` is the resource object.

**Verified from project notes.** The later resource-manager chapter did not re-read the body of `FUN_1028_23ec`. It records a different caller, `RESMGRGETREFCNT`, as `FUN_1028_2e76`, then `FUN_1008_0438`, then `OBJUNLOCK`, and it says the body of `FUN_1008_0438` was not read. The symbol map labels `1008:0438` `CDROMOBJINFO_OHANDLECHECK`.

**Unverified:** `FUN_1008_0438` as the function that reads the bitmap bytes. The function the 21 October note says copies those bytes is `FUN_1118_0820`.

**Unverified:** calling `FUN_1028_2e76` a lock. The 14 October note says it opens the resource. The same function is paired with `OBJUNLOCK` on the way out. The body of `FUN_1028_2e76` is not quoted.

**Verified from project notes.** `TB80BMP` ordinal 3 reads a DIB. `Lz77Expand` in that module is `FUN_1000_0031`. **Unverified** that `FUN_1118_0820` calls it. An id already stored in the book is resolved by `FUN_1028_218a` in BAS, not by a scan of the file for `BM`. The palette select after the copy is not named.
