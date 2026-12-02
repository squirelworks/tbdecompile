# Tooling

**Unverified.** How a listing address is read, and how a live stop is taken. No command here is a transcript of a session log. Machine paths, disk images, and snapshots are not in this page.

## Ghidra

**Verified from project notes.** A listing name `FUN_ssss_oooo` is base `ssss` and offset `oooo`. For this NE load the base is `0x1000 + (NE segment − 1) × 8`. NE segment `0x82` is base `1408`. Segment 2 is base `1008`. The selector of a running boot is not that base. Evidence: `archive/prior/maps/bas-ne-to-ghidra.md` and [Segments](segments.md).

**Unverified.** The crosswalk checked segment numbers, file offsets, lengths, and flags against one unpacked BAS image. Its index row for that listing records 199 segments. A count of 192 segments is a different claim. Segment 192 is one row of the table, not a count of rows.

**Verified from project notes.** A pattern hit in a nameable list is a candidate. A confirmed name is a row a person or a rename script applied because the body matched. The 17.5 percent figure in the 11 October summary is the candidate share. It is not the confirmed share. See [Naming](naming.md).

## SoftICE

**Verified from project notes.** SoftICE was the debugger inside a Windows 98 guest. Ctrl-D opens it and stops Windows. The screen is registers, a hex dump, the disassembly at CS:IP, and a command line. There is no call-stack window. Evidence: `archive/prior/manual/sources/appendix-g-softice.md`.

**Verified from project notes.** Commands that page records as used:

| Command | Effect |
|---|---|
| `BC *` | Clear every breakpoint. `BL` lists what remains. |
| `BPX TB80BAS.Ordinal_8` | Break on `CDBFILEOPEN`. The ordinal form is the same on the next boot. |
| `BPX TB80BAS!OBJFILEOPEN` | The same export by name. `!` is SoftICE's module mark. |
| `MAP TB80BAS` | Print this boot's selector for each NE segment. |
| `G` | Run until a breakpoint. `T` steps into a call. `P` steps over. `P RET` runs to the next return in this frame. |
| `D addr L n` | Dump `n` bytes. `DW` is the width that matches a stack slot. |

**Verified from project notes.** A breakpoint left on `GDI!POLYGON` or on `1408:0376` stops SoftICE as soon as a page scrolls. Clear it before the next stop.

**Unverified** as a method, from the same card. A dump file that starts with the command log, or with the DOS device names `CON`, `AUX`, or `PRN`, is not target memory. A dump is evidence when the bytes match a book string at an offset already known. Do not search all of memory for a short marker. One wide search faulted the guest.

## Bochs

**Verified from project notes.** Later opens used Bochs so the debugger stays outside the guest. A break does not need SoftICE inside Windows. Evidence: `archive/prior/manual/sources/appendix-l-bochs.md`.

**Verified from project notes.** Commands that page records as used:

| Command | Effect |
|---|---|
| `c` | Run the guest. One command per line. |
| `vb 0xSEL:0xOFF` | Break at a live selector and offset. |
| `info break` | List breakpoints. `bpd` and `bpe` use those numbers. |
| `r` | Registers. A 16-bit read is the low half. |
| `print-stack N` | N stack words. The addresses are linear. |
| `xp /Nwx ADDR` | N words at a linear address. |
| `info ldt` | Selectors. Match one to an NE segment with the crosswalk, then keep the offset. |

**Verified from project notes.** To see a function return, break on the instruction after the call, not on the first instruction of the callee. A far pointer comes back in DX:AX. A word comes back in AX.

**Unverified.** The record reader after `1180:03C8` returns. The notes name that return as the next stop. See [Book-open call chain](open-chain.md).
