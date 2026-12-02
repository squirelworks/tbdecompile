# OpenScript

**Unverified.** A script is bytes on an object, or a resource those bytes name. Compile and expand live in `TB80CMP`. The expression switch that was read lives in `TB80BAS`. The longer account, including the system-book extract, is [OpenScript reference](openscript-reference.md).

## Which bytes

**Verified from project notes.** `FUN_10d0_12e0` (`10d0:12E0`) picks the script by the class word at record `−2`.

| Object | Mode | Word beside it |
|---|---|---|
| Book, class 1 | Low two bits of `+0x22` | `+0x24` |
| Page and background | `+0x30` | `+0x2A` |
| Ordinary object | `+0x0A` | `+0x0B` |

**Verified from project notes.** The top bits of book `+0x22` are the color-screen flags. Mode 0 is inline. Mode 2 is a type 9 resource. Modes 1 and 3 have no branch in this function. A shared script is a separate request, type `0x13`.

**Unverified:** `FUN_1028_203c` as the loader, and the claim that an ordinary object tests the low 2 bits of `+0x0A`. The symbol map names `1028:203C` `CDBGETHANDLERBREAKCOUNT`. The function the notes say selects the script is `FUN_10d0_12e0`. That note says "mode" at `+0x0A`. It says "low two bits" for the book field at `+0x22` only. When the mode is 2, the word beside it is the resource number, and the resource type is 9. Lookup of that resource is `FUN_1028_218a`. See [Resources](resources.md).

## Bytes in the handler

**Verified from project notes** as the encoding `FUN_1040_0970` (`1040:0970`) classifies.

| Range | What the byte is |
|---|---|
| `0x00`–`0x7F` | A literal character. |
| `0x80`–`0xBF` | A keyword. The index is `byte & 0xF`, or `((byte & 0xF) << 8) \| next` when bit 4 is set. A space is appended when bit 5 is clear. |
| `0xC0`–`0xFF` | A back-reference. The copy is from the compressed input, not from the output. |
| `0xE0`–`0xEF` | CR/LF plus spaces. |
| `0xF0`–`0xFE` | Spaces. |
| `0xFF` | A repeat. |

**Verified from project notes.** The whitespace rows sit inside `0xC0`–`0xFF`. `FUN_1040_0970` classifies the byte before a generic back-reference does. The back-reference, as that note records it: if bit 4 is clear, length is `(byte & 0xF) + 3` and the source is `(pos + 1) + (-4 - next byte)`; if bit 4 is set, length is `(byte & 0xF) + 4` and the source is `(pos + 1) + (-1 - word offset)`.

**Verified from project notes.** The keyword pool is `TB80CMP` NE resource `0x77` (type 100, id 119). Resource `0x78` (id 120) is the other emit routine. `COMPILERPROPINFOFROMINDEX` locks resource `0x70`. Property names are a different resource: BAS type `0x2D1`, id `0x2D0`. See [Book file](tbk.md).

**Unverified** as a count stored by a named instruction. The offset table starts at byte 2 plus the count times 4. An earlier loader used the count times 2. The notes state the stride. They do not name the instruction that reads the count. This page does not repeat a keyword total.

**Verified from project notes.** `COMPILERCOMPILETEXT` is CMP ordinal 1. `COMPILEREXPANDTEXT` is CMP ordinal 3. `CFUNEXECUTE` is 8. `CFUNEVALUATE` is 9. Entry offsets for those four ordinals are not in the chapter that lists them.

## What runs a script

**Verified from project notes.** Three mechanisms stay separate. A script value is a heap tag and a payload (`VALUENEWLONG` is tag `0xB`, four bytes). A VBX view is `VBXNEWVIEW`: `0x11C` bytes, magic `0xABC1`. `VBXINIT` loads `TB80VBX.DLL` and calls `GetProcAddress` for `VbxInit`.

**Verified from project notes** as an export address. `TBXEXECSCRIPT` is BAS ordinal 405 at `1268:060C`. The notes list five other exports in the family (`TBXEXECSCRIPT_CALLBACK` at `1268:0488`, `TBXEXECSCRIPTVARIANT` at `1268:0516`, `TBXAUTOEXECSCRIPTVARIANT` at `12F8:0018`, `TBXEXECSCRIPTVARIANTSPCL` at `1008:09F8`, and `TBXEXECSCRIPTDYNAMIC`). They are six exports.

**Unverified:** the body of `TBXEXECSCRIPT` as the routine that runs a handler. The notes did not read those bodies. The role is the name and the export address.

**Verified from project notes.** Expressions that were read are `FUN_1008_2d31` (`1008:2D31`), the switch at `1008:2DC7`. It stays in segment `1008`. The notes say it handles `+`, `-`, `*`, `/`, and `abs`, `sqrt`, `log`, `exp`, `sin`, `cos`, `atan`, `asin`, `acos`, and that it uses the FPU (`FLD`, `FSTP`, `FCLEX`).
