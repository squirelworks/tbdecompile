# Class 4 background paint

**Verified** against `TB80BAS.DLL.c` on 2026-10-21. Fred's offsets match. His line numbers are a little high. Two of his special-value sentences needed a condition he had already noticed and then left off the list.

## Record

**Verified.** The class word sits immediately before the record body. `FUN_10c8_0382` reads it at `-2` and requires `4`.

| Offset | What |
|---|---|
| `+0x49` | Cached brush. Written only when `+0x4B` is not 0. |
| `+0x4B` | Pattern byte. |
| `+0x4C` bit 0 | If set, paint ignores the stored colors and uses system colors. |
| `+0x57` | Second color. Red, green, blue, then the spare byte. |
| `+0x5B` | Fill color. Red, green, blue, then the spare byte. |
| `+0x5E` | Spare byte of the fill. The getter forces it to 0. |

## Fill color

**Verified.** Property `0x429d` is handled by `FUN_10e8_0adc`. It falls through to the same return as property `0x400d`: the four bytes at offset `0x5B`, read as one unsigned value.

```
return *(uint *)(iVar2 + 0x5b);
```

**Verified.** Ghidra typed that function as returning 16 bits. `TBXGETBKGNDRGBFILLCOLOR` (`1268:0d04`) treats the return as a dword, writes both halves, and clears byte 3. `LOCKPATTERN` reads the same color as the word at `+0x5B` and the word at `+0x5D`. Blue is the byte at `+0x5D`.

## Pattern

**Verified.** `FUN_10c8_02fc` is the loader. If `+0x4B` is not 0 and the call flags include bit 1, it calls `LOCKPATTERN` with the fill at `+0x5B`, the second color at `+0x57`, and the pattern byte, then stores the brush at `+0x49`.

**Verified.** `FUN_1020_16de` is the paint. With `+0x4C` bit 0 clear and `+0x4B` not 0, it makes the same call. With `+0x4B` equal to 0 it does not call `LOCKPATTERN`. It uses whatever is already at `+0x49`.

## `LOCKPATTERN` (`1098:0876`)

**Verified.** `DAT_1630_0208` selects the mode. Nonzero is a color screen. Zero ignores the stored colors.

Stock brushes, from `GETSTOCKOBJECT` at init:

| Global | Index | Brush |
|---|---|---|
| `DAT_1630_020a` | 5 | Hollow |
| `DAT_1630_020c` | 0 | White |
| `DAT_1630_020e` | 4 | Black |

| Pattern | Color screen (`DAT_1630_0208` nonzero) | The other mode |
|---|---|---|
| `0` | Not valid. `TOOLBOOKFATAL`. Callers skip it. | Same |
| `0xfd` | Hollow brush | Hollow brush |
| `0xfe` | Solid fill, the color at `+0x5B` | White stock brush |
| `0xff` | Solid second color, the color at `+0x57` | Black stock brush |
| `1`–`0x80` | 8×8 tile. Ink is `+0x57`. Paper is `+0x5B`. | Same tile, no colors |

**Verified.** The tile path is `FUN_1098_0514`. It does `SETTEXTCOLOR` with `+0x57`, `SETBKCOLOR` with `+0x5B`, and selects the tile with `pattern << 3`.

**Verified.** For a color viewer, use the left column.

`FUN_10c8_0382` and `FUN_10c8_02fc` are cited only in this note.