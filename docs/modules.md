# Modules

**Unverified.** Recorded from version resources and export names on the unpacked TB80 images, then checked against the later runtime notes. Segment counts and the NE-to-listing crosswalk stay in [archive/prior/maps/](../archive/prior/maps/). Per-DLL rename folders are in [reference/worldview-v1.0.0r5/Modules/](../reference/worldview-v1.0.0r5/Modules/).

**Verified from project notes.** `TB80BAS.DLL` is a 16-bit New Executable. The listing base is `0x1000 + (NE segment − 1) × 8`. See [Overview](overview.md).

## Process

| Module | Role |
|---|---|
| `tbload.exe` | Finds `ZZZTBKBOOKLOC` through `MINSTB32`. The handoff the notes quote is `FUN_00406a70`, virtual call at `00406aa1`. |
| `TB80RUN` | 32-bit launcher. Starts `TB80NET.EXE` with the book on the command line. The spawn is stated and not quoted. |
| `TB80NET.EXE` | 16-bit NE network provider: zlib, `TBKNET3WNDPROC`, `TBK.INI`, class `TbkNet3TB80`. |
| `TB80RTM.EXE` | 16-bit shell. Classes include `TBKMain`, `TBKClient`, `TBKChildWindow`, `TBKReserved_1`, `SchedulerWndTB80`. The export note also uses the `EGYPT*` prefix for the same frame (`MAINWNDPROC`, `EGYPTCLIENTWNDPROC`). A click arrives on `TBKClient`. |
| `TB80MAIN.EXE` | 32-bit stub. Calls `TB80RMT` `CreateRemoteCallServer` and pumps keys. |
| `TB80W32.DLL` | 32-bit thunk half. The catalog names `TBXInstance`, `MEM1632`, and DIB dither. |
| `TB80W16.DLL` | 16-bit thunk half and the `DoCmd*` bus (`DoCmdDraw`, `DoCmdMouseDown`). |
| `TB80F32L.dll` | Flat 32-bit entry and the common-dialog hook. |
| `TBFILE32.DLL` | Long filenames for the 16-bit engine. |

**Unverified.** `TB80RMT` is the remote-call server `TB80MAIN` uses. It is not on the path that opens a book.

## Book server

**Unverified.** `TB80BAS.DLL` is the book server. The version resource calls it "ToolBook Server DLL". Ordinals used in these pages:

| Export | Ordinal | Role |
|---|---|---|
| `CDBINIT` | 1 | Book init. Calls `OBJINIT`. |
| `CDBFILEOPEN` | 8 | Open export. Reaches `OBJFILEOPEN` through `FUN_1048_1cc4`, `FUN_1030_02fc`, `FUN_1048_1766`, and `FUN_1048_2174`. |
| `CDBFILESAVE` | 9 | Named in the module catalog. The save body is not read on these pages. |
| `CDBVIEWPAGE` | 15 | View a page. |
| `CDBVIEWBKGND` | 18 | View a background. |
| `CDBPAINTCLIENT` | 26 | Paint handoff from the shell. |
| `CDBSENDCREATE` | 51, `12c8:00BC` | Author create and rewrite. |
| `TBXEXECSCRIPT` | 405, `1268:060C` | Script export. Body unread. |

**Verified from project notes.** `CDB*` and `OBJ*` are both exported bodies. Ordinals 1 through 56 are `CDB*`. Ordinal 57 is `LOCKPATTERN` (`1098:0876`). `OBJ*` in NE segment 47 (Ghidra `1170`) is allocation, lock, and the object file: `OBJNEWNEAR`, `OBJLOCK`, `OBJUNLOCK`, `OBJFILEOPEN`, `OBJGETHDRLONG`, and the rest of that set. `CDBGETVALUEEX` locks with `OBJLOCKNEAR`, calls the code pointer in the `0x76` slot, and calls `OBJUNLOCK`. The index expression is `(param_7 & 0xff) * 0x76`.

**Unverified.** Outside BAS, the import tables that name `TB80BAS` are RTM, CMP, NET, and FLT. RTM's BAS relocations are `CDB*`, `VALUE*`, `STACK*`, `HEAP*` / `TBHEAP*`, and `RESMGR*`. The `OBJ*` name among them is `OBJBOOKVERSION`.

## Compiler, names, drawing, media

| Module | Role | Landmark |
|---|---|---|
| `TB80CMP.DLL` | Compile and expand. | `COMPILERCOMPILETEXT` ordinal 1, `COMPILEREXPANDTEXT` ordinal 3, `CFUNEXECUTE` 8, `CFUNEVALUATE` 9. Keyword resources `0x77` and `0x78`. `ExpandTextCore` is `FUN_1040_0970`. |
| `TB80UTL.DLL` | Type-name strings, string manager, metrics, heaps. | Confirmed helpers are alloc, lock, and string copies. See [Naming](naming.md). |
| `TB80RCR.DLL` | Button faces and bevels. | `BMRDRAWBUTTON`, `BMRDRAWBEVEL`, `BMRDRAWSHADOW1`, `BMRDRAWSHADOW2`, `BMRDRAWSTATUSBAR`. Init does not open a book. |
| `TB80ENU1.DLL` / `TB80ENU2.DLL` | English strings, 16-bit and 32-bit. | |
| `TB80BMP.DLL` | DIB, metafile, FX blit. | Ordinal 3 reads a DIB. `Lz77Expand` is `FUN_1000_0031`. |
| `TB80JPG.DLL` | JPEG. | Version resource still says `TB60JPG.DLL`. |
| `TB80FLT.DLL` | Import-filter registration. | `FUN_1028_2680` (`1028:2680`) calls `TBREGISTERFILTER`. |
| `TB80LNL.DLL` | MCI, wave, MMIO. | The notify callback is Lionel. |
| `TB80MM.DLL` | Notify callbacks. | `tbkmmNotify`, `imageNotify`, `mciNotify`, `timerNotify`. |
| `TB80VBX.DLL` | VBX host. | `VBXINIT` loads the DLL and calls `GetProcAddress` for `VbxInit`. |

**Unverified.** `TB80OLE`, `TB80OCX`, and `TB80ACX` are clipboard, control, and automation. They are not the page walker.

**Unverified.** `linkDLL` libraries add commands when a handler links them. The catalog names `TBDLG`, `TBWIN`, `TBDOS`, `TBREG`, `TBDB3`, `TBPDX`, and `TBCBT`. This page does not describe what those extensions store.

## System books

**Unverified.** `.sbk` is the same container as `.tbk`. A system book adds script above the book. The Asymetrix reader books named in the catalog are `tb80r.sbk` (reader script), `tb80hyp.sbk` (hyperlink and help), and `tb80anm.sbk` (path animation). They are not the engine. Later notes found compressed handlers in `tb80r.sbk` and found that the 11.5 files which reuse those three names are stubs. See the system-book chapter in [archive/prior/record/](../archive/prior/record/).

**Unverified.** Author binaries `TB80EDT.DLL` and `TB80.EXE` were not in the image set. BAS still exports `CDBEDITBOOK`, `CDBVIEWBOOK`, `CDBISVIEWERINGENERICEDITMODE`, and `TBXAUTHORMODE`.

## What the engine is not

**Unverified.** The clean-room readers under [archive/efforts/](../archive/efforts/) walk page markers and draw a subset. They are not `TB80RTM`. The Unicorn hosts did not finish a book open. Windows 98 can step the 16-bit engine. The images call 16-bit `USER`, `GDI`, and `KERNEL`. ToolBook 9.0 is the 32-bit product.
