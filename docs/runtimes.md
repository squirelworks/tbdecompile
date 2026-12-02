# Runtimes

**Unverified.** The process that shows a book is a 32-bit launcher, a 16-bit shell, and `TB80BAS`. Clean-room experiments live under [archive/efforts/](../archive/efforts/). They are not this runtime.

## Launch

`TB80RUN` starts `TB80NET.EXE` with the book on the command line. **Unverified** as an instruction offset: the runtime notes state that spawn and do not quote it.

**Unverified.** `TB80NET.EXE` is a 16-bit New Executable. It is the network provider (zlib, `TBKNET3WNDPROC`, `TBK.INI`, window class `TbkNet3TB80`). Page records are read in BAS.

**Verified from project notes.** `TB80RTM.EXE` is the 16-bit shell. Window classes the notes list: `TBKMain`, `TBKClient`, `TBKChildWindow`, `TBKReserved_1`, `SchedulerWndTB80`. A lesson click arrives on `TBKClient`. Paint leaves the shell at `CLIENTTOPAGE` and BAS ordinal 26. See [Paint](paint.md).

**Unverified.** `TB80MAIN.EXE` is a 32-bit stub. It calls `TB80RMT` `CreateRemoteCallServer` and pumps keys. The book engine is `TB80BAS`.

**Verified from project notes.** `tbload.exe` finds `ZZZTBKBOOKLOC` through `MINSTB32` (`FUN_00405460` in the runtime notes; the handoff is `FUN_00406a70` at `00406aa1`). See [Book file](tbk.md).

**Unverified.** `TB80W32.DLL` and `TB80W16.DLL` are the thunk halves. W16 is also the `DoCmd*` bus (`DoCmdDraw`, `DoCmdMouseDown`). `TBFILE32.DLL` supplies long filenames to the 16-bit engine.

## Book server

**Unverified.** `TB80BAS.DLL` is the 16-bit book server. Ordinals used in these pages:

| Export | Ordinal | Where |
|---|---|---|
| `CDBINIT` | 1 | Book init. Calls `OBJINIT`. |
| `CDBFILEOPEN` | 8 | Open export. Reaches `OBJFILEOPEN` through the helpers in [Overview](overview.md). |
| `CDBVIEWPAGE` | 15 | View a page. |
| `CDBVIEWBKGND` | 18 | View a background. |
| `CDBPAINTCLIENT` | 26 | Paint handoff from the shell. |
| `CDBSENDCREATE` | 51, `12c8:00BC` | Author create and rewrite. |
| `TBXEXECSCRIPT` | 405, `1268:060C` | Script export. Body unread. See [OpenScript](openscript.md). |

**Unverified.** `CDB*` is the book API other modules link. `OBJ*` is the object file and object memory inside BAS. Both are bodies. Outside BAS, the modules whose import table names `TB80BAS` are RTM, CMP, NET, and FLT.

## Neighbours

| Module | Role in the notes |
|---|---|
| `TB80CMP.DLL` | Compile and expand. [OpenScript](openscript.md). |
| `TB80UTL.DLL` | Type-name strings, string manager, metrics, heaps. |
| `TB80FLT.DLL` | Filter registration. [Overview](overview.md). |
| `TB80BMP.DLL` | DIB, metafile, blit. Ordinal 3 reads a DIB. `Lz77Expand` is `FUN_1000_0031`. |
| `TB80JPG.DLL` | JPEG. The version resource still says `TB60JPG.DLL`. |
| `TB80LNL.DLL` | MCI, wave, MMIO. |
| `TB80MM.DLL` | `tbkmmNotify`, `imageNotify`, `mciNotify`, `timerNotify`. |
| `TB80VBX.DLL` | VBX host. BAS loads it from `VBXINIT`. |
| `TB80RCR.DLL` | Button faces and bevels: `BMRDRAWBUTTON`, `BMRDRAWBEVEL`, `BMRDRAWSHADOW1`, `BMRDRAWSHADOW2`, `BMRDRAWSTATUSBAR`. Init does not open a book. |

**Unverified.** `linkDLL` libraries add commands when a handler links them. This page does not list them.

**Verified from project notes.** Author executables `TB80EDT.DLL` and `TB80.EXE` were not in the image set the notes used. The BAS exports `CDBEDITBOOK`, `CDBVIEWBOOK`, `CDBISVIEWERINGENERICEDITMODE`, and `TBXAUTHORMODE` are present. `CDBSENDCREATE` (`12c8:00BC`, ordinal 51) is the author create path that was read.
