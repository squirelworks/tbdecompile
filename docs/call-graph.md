# Call graph

**Verified from project notes.** The collapsed-forwarder sheet is `archive/sheets/tbwp0039/redirectors.md`. It is a derived index, not a function in the binary.

The collapse rule, in that sheet's own heading: a mini-function was removed from the working set when the listing showed it only forwarding to one callee. The row records the redirector and the callee. The sheet states its own count. This page does not copy the rows.

**Verified from project notes.** A function with one call can still do work after the call. `FUN_1028_3adc` (`1028:3ADC`) calls `FUN_1048_1766` and then copies the handles at `+0x88`, `+0x84`, and `+0x86`. Evidence: `archive/sheets/tbwp0032/how-to-read-tb80bas.md`. Calling that function a redirector drops the copies.

**Verified from project notes.** The same sheet lists `FUN_1028_218a` as a forward to `FUN_1170_0242`. The later resource note reads `FUN_1028_218a` (`1028:218A`) as `OBJGETHDRLONG((type + 5) * 4)`. Use the later reading. Evidence: `docs/resources.md` and `archive/prior/research/paint-20261021.md`.

**Unverified.** A "3D function web" and a collapse of 140 forwarders. Neither name nor that count appears in the repository. The sheet above is the collapsed-forwarder artifact that does.

**Verified from project notes.** `CDBFILEOPEN` (ordinal 8) reaches `OBJFILEOPEN` through `FUN_1048_1cc4`, `FUN_1030_02fc`, `FUN_1048_1766`, and `FUN_1048_2174`. Evidence: `archive/prior/record/20-cdb-obj.md`. The bodies of those helpers were not all read. The claim is the call order, not a description of what each one parses.

**Verified from project notes.** `CDBGETVALUEEX` locks with `OBJLOCKNEAR`, calls the code pointer in the `0x76` slot, and calls `OBJUNLOCK`. The index expression is `(param_7 & 0xff) * 0x76`. Evidence: the same chapter. The chapter cites a decompile line and does not give a segment:offset for `CDBGETVALUEEX`.
