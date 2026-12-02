# Naming

**Verified from project notes.** The 2026-10-11 rename pass. A `FUN_` address got a candidate name when the body called a Windows API, matched a live trace, or tested a property id. A pattern hit is a candidate. The rows below are the ones that pass marked confirmed. The same BAS candidate file is `archive/prior/rename/bas_nameable.tsv` and [reference/worldview-v1.0.0r5/Modules/tb80bas_knownnames/bas_nameable.tsv](../reference/worldview-v1.0.0r5/Modules/tb80bas_knownnames/bas_nameable.tsv). Those two copies match. The scripts that applied the names are under [archive/prior/rename/](../archive/prior/rename/).

**Verified from project notes.** A later reading of the same body wins when it disagrees with the candidate. `FUN_1040_0970` is `ExpandTextCore` in the CMP list and is the byte classifier in [OpenScript](openscript.md). `FUN_1028_23ec` is only a GDI-category row in `bas_nameable.tsv`. The resource chapter reads that address as the shared extract body. See [Resources](resources.md).

**Verified from project notes.** Coverage figures in `naming_summary.md` and `toolbook_naming_progress.md` are that day's counts. The 17.5 percent line is pattern-nameable coverage, not confirmed names. The same summary file then prints more than one confirmed total. Those totals are not added together here. A blank Nameable cell is not zero, and the printed unique total is not a sum of the per-module column.

## TB80BAS

**Unverified.** Role in the known-name note: objects, properties, painters, twip scale.

| Address | Confirmed name |
|---|---|
| `FUN_1408_0376` | `PaintPolygon` |
| `FUN_13e8_00e6` | `PaintPolyline` |
| `FUN_10a0_0558` | `PaintArc` |
| `FUN_10a0_0458` | `PaintArcAlt` |
| `FUN_1020_03e4` | `PaintRectangle` |
| `FUN_1008_01dd` | `ScaleTwipsToScreen` |
| `FUN_12d0_03ec` | `SetProperty` |
| `FUN_1408_00d8` | `SetPointArray` |
| `FUN_12d0_086c` | `SetupPaintRect` |
| `FUN_1008_03f6` | `SetScriptProperty` |
| `FUN_1070_1774` | `ValidateProperty` |
| `FUN_1070_1b3c` | `CheckVertices` |
| `FUN_1230_2f1c` | `PaintEllipse` |
| `FUN_13d8_0066` | `PaintEllipseAlt` |
| `FUN_1230_2278` | `PaintRoundRect` |
| `FUN_1230_26f4` | `PaintRoundRectAlt` |
| `FUN_13e0_015a` | `PaintRoundRectAlt2` |
| `FUN_1230_2b5a` | `PaintArc2` |
| `FUN_10e0_208e` | `SetMultiProperty` |
| `FUN_10e8_33e8` | `SetMultiProperty2` |

**Verified from project notes.** `PaintPolygon`, `ScaleTwipsToScreen`, and `SetPointArray` are the same addresses the paint notes read. `FUN_13d8_0066` is also the ellipse call registered for class `0xC`. See [Paint](paint.md).

**Unverified.** Candidates: [bas_nameable.tsv](../reference/worldview-v1.0.0r5/Modules/tb80bas_knownnames/bas_nameable.tsv).

## TB80RTM

| Address | Confirmed name |
|---|---|
| `FUN_10e0_0050` | `PaintRectangle` |
| `FUN_1398_05c6` | `PaintRectangleAlt` (`PaintPageRect` in the same day's progress note) |
| `FUN_1070_0b32` | `BitBltHelper` |
| `FUN_10d0_2d4e` | `BitBltHelper2` |
| `FUN_10d0_2fa0` | `BitBltHelper3` |
| `FUN_10e0_0dea` | `BitBltHelper4` |
| `FUN_1130_32ce` | `BitBltHelper5` |
| `FUN_1010_1a0a` | `SendMessageHelper` |

**Verified from project notes.** The shell's paint handoff is still `CLIENTTOPAGE` then BAS ordinal 26. These RTM names are helpers inside the shell, not that handoff. Candidates: [rtm_nameable.tsv](../reference/worldview-v1.0.0r5/Modules/tb80rtm_knownnames/rtm_nameable.tsv).

## TB80BMP

| Address | Confirmed name |
|---|---|
| `FUN_1078_05c2` | `CreateDibBitmap` |
| `FUN_1090_0558` | `CreateDibBitmapAlt` |
| `FUN_1098_0874` | `CreateDibBitmapAlt2` |
| `FUN_10a0_16ee` | `CreateDibBitmapAlt3` |
| `FUN_1048_0116` | `BitBltBmp` |
| `FUN_1048_1250` | `BitBltBmp2` |
| `FUN_1048_2c5e` | `BitBltBmp3` |
| `FUN_1080_0194` | `BitBltBmp4` |
| `FUN_1010_18a4` | `SelectPaletteBmp` |
| `FUN_1030_03e4` | `GetDcBmp` |
| `FUN_1080_0548` | `SelectPaletteBmp2` |
| `FUN_1000_0031` | `Lz77Expand` |
| `FUN_1000_0162` | `Lz77ExpandCaller` |
| `FUN_1000_0752` | `Lz77ExpandCaller2` |

**Verified from project notes.** `FUN_1000_0031` is the same `Lz77Expand` the runtime notes name. A bitmap id stored in the book is still resolved by `FUN_1028_218a` in BAS. Candidates: [bmp_nameable.tsv](../reference/worldview-v1.0.0r5/Modules/tb80bmp_knownnames/bmp_nameable.tsv).

## TB80CMP

| Address | Confirmed name |
|---|---|
| `FUN_1010_0ee6` | `LoadCompilerResource` |
| `FUN_1010_1390` | `LockCompilerResource` |
| `FUN_1038_0dea` | `LockCompilerResource2` |
| `FUN_1040_0970` | `ExpandTextCore` |
| `FUN_1010_0070` | `CompilerStrLen` |
| `FUN_1010_1774` | `CompilerStrCpy` |
| `FUN_1010_1a28` | `CompilerStrCat` |
| `FUN_1038_06f8` | `CompilerStrHelper` |

**Unverified.** Candidates: [cmp_nameable.tsv](../reference/worldview-v1.0.0r5/Modules/tb80cmp_knownnames/cmp_nameable.tsv).

## TB80UTL, TB80W16, TB80LNL

| Module | Address | Confirmed name |
|---|---|---|
| UTL | `FUN_1000_093b` | `UtlAlloc` |
| UTL | `FUN_1018_1472` | `UtlLock` |
| UTL | `FUN_10b8_0eac` | `UtlAlloc2` |
| UTL | `FUN_10c0_028c` | `UtlLock2` |
| UTL | `FUN_1008_0504` | `UtlStrCpy` |
| UTL | `FUN_10b8_0000` | `UtlStrLen` |
| UTL | `FUN_10c8_001e` | `UtlStrCat` |
| W16 | `FUN_1010_1914` | `W16Alloc` |
| W16 | `FUN_1058_0f14` | `W16Lock` |
| W16 | `FUN_1058_2568` | `W16Alloc2` |
| W16 | `FUN_10b0_0060` | `W16Lock2` |
| W16 | `FUN_1030_003a` | `W16StrCpy` |
| W16 | `FUN_10b0_022c` | `W16StrLen` |
| W16 | `FUN_10c0_013a` | `W16StrCat` |
| W16 | `FUN_10c0_0310` | `W16StrHelper` |
| LNL | `FUN_1018_04a6` | `LnlAlloc` |
| LNL | `FUN_1050_043a` | `LnlLock` |
| LNL | `FUN_1070_203e` | `LnlAlloc2` |
| LNL | `FUN_10d8_097e` | `LnlLock2` |
| LNL | `FUN_1040_344c` | `LnlStrCpy` |
| LNL | `FUN_1040_40f0` | `LnlStrLen` |
| LNL | `FUN_1090_0130` | `LnlStrCat` |

**Unverified.** UTL candidates: [utl_nameable.tsv](../reference/worldview-v1.0.0r5/Modules/tb80utl_knownnames/utl_nameable.tsv). W16: [w16_nameable.tsv](../reference/worldview-v1.0.0r5/Modules/tb80w16_knownnames/w16_nameable.tsv). LNL: [lnl_nameable.tsv](../reference/worldview-v1.0.0r5/Modules/tb80lnl_knownnames/lnl_nameable.tsv).

The UTL classification strings (Page, Button, Field, and the rest) are a different table from these alloc and string helpers. The Book Format print puts that name table in `TB80UTL.DLL` at file `0xDED6`. **Unverified** as a code site: no function is named for that file offset.

## TB80FLT, TB80MM, TB80NET, TB80RCR

**Unverified.** These four lists have no nameable TSV in the package.

| Module | Address | Confirmed name |
|---|---|---|
| FLT | `FUN_1028_14be` | `FltBitBlt` |
| FLT | `FUN_1040_071a` | `FltBitBlt2` |
| FLT | `FUN_1028_0390` | `FltSendMessage` |
| FLT | `FUN_1028_2316` | `FltSendMessage2` |
| FLT | `FUN_1028_26ac` | `FltSendMessage3` |
| FLT | `FUN_1010_0e98` | `FltAlloc` |
| FLT | `FUN_1010_20b6` | `FltAlloc2` |
| FLT | `FUN_1000_093b` | `FltStrCpy` |
| MM | `FUN_1070_03f4` | `MmSendMessage` |
| MM | `FUN_1088_0200` | `MmSendMessage2` |
| MM | `FUN_1088_0642` | `MmSendMessage3` |
| MM | `FUN_1088_09f0` | `MmCreateWindow` |
| MM | `FUN_1048_00d0` | `MmAlloc` |
| MM | `FUN_1098_006a` | `MmAllocStr` |
| MM | `FUN_1098_0134` | `MmStrCpy` |
| NET | `FUN_1038_01b4` | `NetSendMessage` |
| NET | `FUN_1038_0484` | `NetSendMessage2` |
| NET | `FUN_1040_0000` | `NetSendMessage3` |
| NET | `FUN_1008_17c8` | `NetCreateWindow` |
| NET | `FUN_1008_0862` | `NetAlloc` |
| NET | `FUN_1008_136c` | `NetAlloc2` |
| NET | `FUN_1020_0410` | `NetStrCpy` |
| NET | `FUN_1020_0a10` | `NetStrCpy2` |
| RCR | `FUN_1008_158c` | `RcrBitBlt` |
| RCR | `FUN_1008_164c` | `RcrBitBlt2` |
| RCR | `FUN_1008_170e` | `RcrBitBlt3` |
| RCR | `FUN_1008_077a` | `RcrSendMessage` |
| RCR | `FUN_1008_0e94` | `RcrSendMessage2` |
| RCR | `FUN_1008_11aa` | `RcrSendMessage3` |
| RCR | `FUN_1008_08e2` | `RcrAlloc` |
| RCR | `FUN_1008_2190` | `RcrAlloc2` |
| RCR | `FUN_1008_aa62` | `RcrStrCpy` |

**Verified from project notes.** `FUN_1008_aa62` is also the first call inside `ASYMTBKFXINIT` in the RCR init note. The rename calls it `RcrStrCpy`. Both sentences are in the notes. See [Runtimes](runtimes.md).

**Unverified.** JPG and VBX have confirmed names in `naming_summary.md` (`JpgAlloc`, and six `Vbx*` helpers) and no `*_knownnames` folder in the v1.0.0r5 tree. The summary does not give those JPG and VBX addresses.
