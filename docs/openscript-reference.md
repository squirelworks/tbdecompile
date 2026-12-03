# OpenScript reference

**Verified from project notes.** This page is the language as the notes describe it: where a script sits, how the bytes expand, and how an expression runs. The expanded Reader text is indexed in [Reader digest](openscript-reader-digest.md). Every distinct body is one line in [the catalog](openscript/reader-catalog.md). The extract is not copied.

The byte layout and the function offsets are also in [OpenScript](openscript.md).

## Where a script sits

**Verified from project notes.** `FUN_10d0_12e0` (`10d0:12E0`) picks the script by the class word at record `−2`.

| Object | Mode | Word beside it |
|---|---|---|
| Book, class 1 | Low two bits of `+0x22` | `+0x24` |
| Page and background | `+0x30` | `+0x2A` |
| Ordinary object | `+0x0A` | `+0x0B` |

**Verified from project notes.** Mode 0 is inline bytes. Mode 2 is a type 9 resource. A shared script is a separate request, type `0x13`. Evidence: the same function, and [Resources](resources.md).

**Unverified.** Modes 1 and 3 have no branch in `FUN_10d0_12e0`. The symbol map names `1028:203C` `CDBGETHANDLERBREAKCOUNT`, not a script loader.

**2026-12-03.** The on-disk handler for mode 2 is a type 10 resource, pointer at `+9`. The type 9 record with the same id does not hold those bytes. The book's on-disk mode byte in that read is `+0x26`, not the `+0x22` this table cites. Both offsets stay. The page mode at `+0x30` and the word at `+0x2A` are the same pair this table already uses, and those bytes are type 10. A shared script (type `0x13`, also called type 19) is 15 bytes, `0x0202`, pointer at `+9`, payload `01 02 13 00`, handler at the first `80 81`. Detail is in [OpenScript](openscript.md). The sentences above are not replaced.

## Handler form

**Verified from project notes.** A handler is a block that starts `to handle` and ends at `end`. The notes' own examples of real source, not of bytecode misread as text, are `send next`, `send previous`, and `go to page` with a quoted page id.

```
to handle buttonClick
  send next
end
```

**Verified from project notes.** The plain prefix is not stable in capitalisation. The same book can store `to handle`, `TO HANDLE`, and `To Handle`. A scan that requires one spelling under-counts. Evidence: `archive/prior/record/06-openscript.md`.

**Unverified** as a complete grammar. The system-book extract also uses `to get` for a value handler, `system` for a name shared past one handler, and `linkdll` / `end` around a Windows call. A short shape from that extract, not a handler body:

```
linkdll "user"
  WORD GetDesktopWindow()
end
```

**Unverified.** Arguments on the `to handle` line, `LOCAL`, and `if` / `else` / `end` appear in the same extract. This page does not treat one handler as the grammar of every book.

## Keyword map

**Verified from project notes.** `FUN_1040_0970` (`1040:0970`) classifies a compressed byte before a generic back-reference does.

| Range | What the byte is |
|---|---|
| `0x00`–`0x7F` | A literal character. |
| `0x80`–`0xBF` | A keyword. Index is `byte & 0xF`, or `((byte & 0xF) << 8) \| next` when bit 4 is set. A space is appended when bit 5 is clear. |
| `0xC0`–`0xDF` | A back-reference into the compressed input. |
| `0xE0`–`0xEF` | CR/LF plus spaces. |
| `0xF0`–`0xFE` | Spaces. |
| `0xFF` | A repeat of the next byte. |

**Verified from project notes.** The keyword pool is `TB80CMP` NE resource `0x77` (type 100, id 119). Resource `0x78` is the other emit routine. `COMPILERPROPINFOFROMINDEX` locks resource `0x70`. Property names are a different resource: BAS type `0x2D1`, id `0x2D0`.

**Unverified** as a named instruction that reads the count. The offset table starts at byte 2 plus the count times 4. An earlier loader used the count times 2. The notes state the stride. They do not name the instruction. This page does not print a keyword total. The names in the pool are the resource. A name there is not, by itself, proof a book emits it.

**Unverified.** The back-reference, as the notes record it: if bit 4 is clear, length is `(byte & 0xF) + 3` and the source is `(pos + 1) + (-4 - next byte)`; if bit 4 is set, length is `(byte & 0xF) + 4` and the source is `(pos + 1) + (-1 - word offset)`. The copy is from the compressed input, not from the output.

## Compile and expand

**Verified from project notes.** `COMPILERCOMPILETEXT` is CMP ordinal 1. `COMPILEREXPANDTEXT` is CMP ordinal 3. `CFUNEXECUTE` is 8. `CFUNEVALUATE` is 9. Entry offsets for those four ordinals are not in the chapter that lists them.

**Unverified.** A round trip — compile a short handler, save it, expand it, and compare — is written down and not run. Evidence: `archive/prior/record/06-openscript.md`. Until that run, the offset table and the names are what the resource holds, not a proof that Instructor 8 still emits them the same way.

## Expressions

**Verified from project notes.** `FUN_1008_2d31` (`1008:2D31`) is the expression switch at `1008:2DC7`. It stays in segment `1008`. The notes say it handles `+`, `-`, `*`, `/`, and `abs`, `sqrt`, `log`, `exp`, `sin`, `cos`, `atan`, `asin`, `acos`, and that it uses the FPU (`FLD`, `FSTP`, `FCLEX`). Evidence: `archive/trail/tbwp0016/`.

**Unverified.** Edge cases are not in that note: integer versus real division, the empty stack, and a call that is not one of those operators. `CFUNEVALUATE` (ordinal 9) is the export name. Its body was not read.

## Events and messages

**Verified from project notes.** An OpenScript `send` is not a Windows message. `send next` and `send previous` are handler names in the expanded text. `TBXEXECSCRIPT` is BAS ordinal 405 at `1268:060C`. The notes list five other exports in that family. They do not read the bodies.

**Verified from project notes.** Windows paint is a different path: `WM_PAINT` (`0x0F`) calls `CLIENTTOPAGE`, then BAS ordinal 26. See [Paint](paint.md).

**Unverified.** Which OpenScript events the engine enters by itself (`enterPage`, `enterSystem`, `buttonClick`, and the rest) is the set of handler names in the books, not a dispatch table this page can cite. A handler name in a book is evidence that book uses it.

## System books

**Verified from project notes.** A `.sbk` is the same container as a `.tbk`. `tb80r.sbk` stores handlers with the `to handle` prefix compressed, so a search for the plain words finds nothing and the expander still yields handlers. The expanded text and its handler index are the [Reader digest](openscript-reader-digest.md). Evidence for the compression: `archive/trail/tbwp0003/tb80r_compression.md`.

**Unverified** as a role list. The extract's opening handlers deal with application enter, a log file, and window enablement. That is not a catalogue of the book. `tb80anm.sbk` and `tb80hyp.sbk` are the other Instructor system books named in the module notes. Their handler text is not this extract.

**Unverified.** Shell initialisers, a session-open handler, and a page-list handler are names lessons call. They have not been watched as a call log, and `toolbook.lst` has not been watched as a live load order. This page does not print course book names.
