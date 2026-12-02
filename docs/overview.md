# Overview

**Unverified.** The binaries in this work are the TB80 set. Live stops the notes cite were taken on Windows 98 SE.

**Unverified.** The format notes record the book header's version bytes as `01 00 00 08`. Those same notes also call the product ToolBook II 8.1. This write-up uses TB80 for the module family. **Unverified:** which name is printed on the box. No note quoted here gives a version-resource offset that would decide 8.0 or 8.1.

**Verified from project notes.** `TB80BAS.DLL` is the book server. It is a 16-bit New Executable. A listing address in these pages is a Ghidra base from that load, `0x1000 + (NE segment − 1) × 8`, then the offset inside the segment. The crosswalk that checked segment numbers, file offsets, lengths, and flags against the unpacked BAS image is [archive/prior/maps/bas-ne-to-ghidra.md](../archive/prior/maps/bas-ne-to-ghidra.md). Its index row for the BAS listing records 199 segments. Segment 192 is one row of that table (`Code192`). **Unverified:** a count of 192 segments.

## Module map

**Unverified.** Roles from the runtime notes. Segment tables stay in the crosswalk.

| Module | Role |
|---|---|
| `TB80BAS.DLL` | Objects, properties, painters, file open, resource directories. `CDBINIT` is ordinal 1. `CDBFILEOPEN` is ordinal 8. `CDBVIEWPAGE` is 15. `CDBVIEWBKGND` is 18. `CDBPAINTCLIENT` is 26. Resource lookup is `FUN_1028_218a` (`1028:218A`). |
| `TB80RTM.EXE` | 16-bit window shell. See [Paint](paint.md). |
| `TB80RUN` | 32-bit launcher. It starts `TB80NET.EXE` with the book on the command line. **Unverified** as an instruction offset: the notes state the spawn and do not quote it. |
| `TB80NET.EXE` | 16-bit network provider: zlib, `TBKNET3WNDPROC`, `TBK.INI`. |
| `TB80CMP.DLL` | OpenScript compile and expand. `COMPILERCOMPILETEXT` is ordinal 1. `COMPILEREXPANDTEXT` is ordinal 3. `CFUNEXECUTE` is 8. `CFUNEVALUATE` is 9. The keyword pool is NE resource `0x77`. |
| `TB80UTL.DLL` | Type-name strings, the string manager, metrics, and heaps. |
| `TB80FLT.DLL` | Import-filter registration. `FUN_1028_2680` (`1028:2680`) calls `TBREGISTERFILTER`. The `0x14` in that function is a type-code limit. |
| `TB80BMP.DLL` | DIB, metafile, and blit. Ordinal 3 reads a DIB. A bitmap id already stored in the book is resolved by `FUN_1028_218a` in `TB80BAS`. |

**Unverified:** the claim that `TB80FLT` runs only when a foreign file is pasted. The notes describe filter registration. A separate note says BAS segment 1578 rebuilds objects pasted from the clipboard, and that this segment does not run when a `.tbk` loads. The notes do not tie `TB80FLT` to that paste.

**Verified from project notes.** `CDB*` and `OBJ*` are both exported bodies in `TB80BAS`. `CDBFILEOPEN` reaches `OBJFILEOPEN` through `FUN_1048_1cc4`, `FUN_1030_02fc`, `FUN_1048_1766`, and `FUN_1048_2174`. `CDBGETVALUEEX` locks with `OBJLOCKNEAR`, calls the code pointer in the `0x76` slot, and calls `OBJUNLOCK`. The index expression in that decompile is `(param_7 & 0xff) * 0x76`. The object chapter cites the decompile line and does not give a segment:offset for `CDBGETVALUEEX`.

**Verified from project notes.** `CDBSENDCREATE` is ordinal 51 at `12c8:00BC`. It creates or rewrites objects on the author path. The book-open read that was stepped is in [Book file](tbk.md).

**Unverified.** JPEG, media, OLE, VBX, and the thunk DLLs are in [Runtimes](runtimes.md).
