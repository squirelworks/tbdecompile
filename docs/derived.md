# Derived indexes

**Unverified.** A derived index is built from a listing after the fact. It is not a function in `TB80BAS`, and it is not evidence about a function whose body was read later.

## Collapsed forwarders

**Unverified.** [archive/sheets/tbwp0039/redirectors.md](../archive/sheets/tbwp0039/redirectors.md) is that kind of index. Its own heading says it removed mini-functions that only forward to one callee, and it states its own count. The sheet is the list. This page does not copy it.

**Unverified.** The collapse rule, in the sheet's words: a mini-function whose listing shows only a forward to one callee was removed from the working set, and the row records the redirector and the callee.

**Unverified:** a "3D function web" and a collapse of 140 forwarders. Neither name nor that count appears in the repository. The sheet above is the collapsed-forwarder artifact that does.

**Verified from project notes.** The sheet is not a finding that every row is only a forward. [archive/sheets/tbwp0032/how-to-read-tb80bas.md](../archive/sheets/tbwp0032/how-to-read-tb80bas.md) says a function with one call can still do work after the call, and gives `FUN_1028_3adc` (`1028:3ADC`): it calls `FUN_1048_1766` and then copies the handles at `+0x88`, `+0x84`, and `+0x86`. The redirector sheet lists `FUN_1028_218a` as a forward to `FUN_1170_0242`. The later resource note reads `FUN_1028_218a` (`1028:218A`) as `OBJGETHDRLONG((type + 5) * 4)`. Use the later reading for that function. See [Resources](resources.md).
