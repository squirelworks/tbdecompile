# TBDecompile

How the TB80 binaries work, from decompiling. What ToolBook is, and how a person uses it, is [tbworldview](https://github.com/squirelworks/tbworldview).

This repository is the internal account: the modules, the book file, and the functions that read them.

## How a line is marked

**Verified.** A note already in this repository names the function and the offset, and says what that code reads or writes. The citation is that function and offset.

**Unverified.** The notes do not name that instruction, or two notes disagree. The line stays, and it is marked.

Listing addresses are Ghidra bases from the load described in [Overview](docs/overview.md). `FUN_1028_218a` is base `1028`, offset `218A`.

Earlier notes, viewers, and runtimes are under [archive/](archive/). They are not a second copy of this write-up. Release history is [CHANGELOG.md](CHANGELOG.md).

## Pages

- [Overview](docs/overview.md) — the TB80 module map, and how a listing address is formed
- [Book file](docs/tbk.md) — the `.tbk` container and the open path that was stepped
- [Resources](docs/resources.md) — type directories, script resources, stored bitmaps
- [Objects](docs/objects.md) — pages, backgrounds, fields, buttons, bounds
- [OpenScript](docs/openscript.md) — where a script lives, how the bytes expand, what runs it
- [Paint](docs/paint.md) — the paint handoff and the painters
- [Runtimes](docs/runtimes.md) — launch, the shell, the book server
- [Derived indexes](docs/derived.md) — the collapsed-forwarder sheet
- [Open questions](docs/open-questions.md)
