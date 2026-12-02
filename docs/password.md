# Password mechanism

**Verified from project notes.** This page documents the password mechanism for knowledge and interoperability: where the cipher lives, how a key is applied, and how a protected save differs on disk. It does not print a plaintext password or ciphertext taken from a named book. The DLL was not re-read for this page.

## Where it lives

**Verified from project notes.** `TBCBT.DLL`, NE segment 7. Ghidra names that segment `Code7`, base `1030`. The listing rule `0x1000 + (NE − 1) × 8` puts segment 7 at `1030`. NE segment numbers stay fixed. Live selectors change.

**Unverified.** The consolidated note names four exports in that segment: `KEYEDPASSWORDENCRYPTEX`, `MAKEKEYEDPASSWORDEX`, `ENCRYPTEX`, and `DECRYPTEX`. The longer export list in the cipher chapter is `MAKEKEYEDPASSWORD`, `MAKEKEYEDPASSWORDEX`, `KEYEDPASSWORDENCRYPT`, `KEYEDPASSWORDENCRYPTEX`, `ENCRYPT`, `ENCRYPTEX`, `DECRYPT`, `DECRYPTEX`, `DECRYPTFILE`, `CREATEENCRYPTEDFILE`, `READENCRYPTEDFILE`, and `WRITEENCRYPTEDFILE`.

**Unverified.** The book path the notes name is `MAKEKEYEDPASSWORDEX`, then `KEYEDPASSWORDENCRYPTEX`.

**Verified from project notes.** Segment 7 was not mapped in the SoftICE session that listed TBCBT code segments `01`, `0E`, `02`, `0B`, `08`, `0D`, `04`, and `03`. Those loaded segments are stubs and KERNEL/USER imports. The dialog that asks for the password is an ordinary Windows dialog. The cipher is in segment 7.

**Verified from project notes.** After a failed password dialog, the typed string and the constants `0xA01` and `0x300` remain in memory. The notes used those constants to find the call site while segment 7 was unloaded.

**Verified from project notes.** `TBCBT` is loaded when a handler `linkDLL`s it. Writing a password into a book stores a property block. That write does not, by itself, map segment 7. A runtime open of a protected book does not present the password. The author path is the one that asks.

## Keyed adders

**Verified from project notes.** From `MAKEKEYEDPASSWORDEX`, `KEYEDPASSWORDENCRYPTEX`, and `FUN_1030_1046` (`1030:1046`, segment 7 offset `0x1046`). The inverse the notes give for each scheme is `plain = (cipher - key) & 0xFF`.

| Scheme | What is added | Key byte |
|---|---|---|
| `(0xA01, 0x300)` | `toupper` of the key byte | From a 10-byte table. Index is `local_16 % 10`, then `+ 0x32`. |
| `(1, 0x400)` | `toupper` of the key byte, wrap at `0xFF` | Same table. |
| `(1, 0x700)` | The raw key byte, wrap at `0xFF` | Same table. |

**Verified from project notes.** The live key is the 10 bytes that table selects. It is not the ASCII that was typed. **Unverified:** the 10-byte table itself. The notes say it has not been captured from a live failed password, and segment 7 has not been stepped on that dialog. A stand-in key checks the adder. It does not identify a book's password.

## Empty key

**Verified from project notes.** `ENCRYPTEX` with an empty key does not use the 10-byte table. The nine bytes at `DS:0x28` are the constant `BMWBMWBMW`, indexed by character position modulo 9. A letter encrypts as `((K + c - 0x82) mod 58) + 0x41`. `DECRYPTEX` subtracts `K`, adds 58 when the result is negative, then adds `0x41`.

**Verified from project notes.** A generic round-trip, not a password from a book: the letter `a` encrypts to `62`, and `62 6d 77 62` decrypts to `aaaa`. The same formula is not applied here to bytes taken from a named book.

## What is stored

**Verified from project notes.** One small book saved with a password and the same book saved without one differ from the first changed property block onward. The notes place that block at file offset `0xCEC` and say it begins `14 00 00 f0`. The tails do not meet again. The extra length is a shift of the following records, not a cipher trailer parked at the end of the file.

**Unverified.** A book whose record starts with a zero word does not carry this block. The author program that compares the typed password is not in the image set these notes used.
