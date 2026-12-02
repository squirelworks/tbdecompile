# TBDecompile

How the TB80 binaries work, from decompiling. What ToolBook is, and how a person uses it, is [tbworldview](https://github.com/squirelworks/tbworldview).

This repository is the internal account: the modules, the book file, and the functions that read them.

## How a line is marked

**Verified.** A note already in this repository names the function and the offset, and says what that code reads or writes. The citation is that function and offset.

**Unverified.** The notes do not name that instruction, or two notes disagree. The line stays, and it is marked.

Listing addresses are Ghidra bases from the load described in [Overview](docs/overview.md). `FUN_1028_218a` is base `1028`, offset `218A`. A line marked **from project notes** is taken from the owner's notes and checked against [archive/](archive/) where a matching sheet or chapter exists.

The TBWorldview package at tag `v1.0.0r5` is [reference/](reference/). Earlier notes, viewers, and the previous statement are [archive/](archive/). Release history is [CHANGELOG.md](CHANGELOG.md).

## Pages

The organised index is [docs/index.md](docs/index.md). The sheet-by-sheet timeline is [docs/timeline/README.md](docs/timeline/README.md).

- [Overview](docs/overview.md) — TB80, and how a listing address is formed
- [Modules](docs/modules.md) — process, book server, compiler, drawing, media
- [Naming](docs/naming.md) — confirmed renames, with the candidate lists linked
- [Book file](docs/tbk.md) — the `.tbk` container and the open path that was stepped
- [Book-open call chain](docs/open-chain.md) — that stepped read, in order
- [Object fields](docs/object-fields.md) — live offsets beyond the bounds words
- [Resources](docs/resources.md) — type directories, script resources, stored bitmaps
- [Objects](docs/objects.md) — pages, backgrounds, fields, buttons, bounds
- [OpenScript](docs/openscript.md) — where a script lives, how the bytes expand, what runs it
- [Paint](docs/paint.md) — reader-level painters, then the author create path
- [Password](docs/password.md) — where the cipher lives, and the adders
- [16 October note](docs/consolidated-20261016.md) — author-only create, the WDW traces, file open
- [Runtimes](docs/runtimes.md) — launch, the shell, the book server
- [SoftICE](docs/softice.md) — live stops and the painters they confirmed
- [Tooling](docs/tooling.md) — how a listing address and a live stop are read
- [11.5 export](docs/tbkx.md) — the TBX folder and the `.tbkx` zip
- [Derived indexes](docs/derived.md) — the collapsed-forwarder sheet
- [Open questions](docs/open-questions.md)
- [OpenScript reference](docs/openscript-reference.md) — handler form, the keyword bytes, compile and expand
- [Reader digest](docs/openscript-reader-digest.md) — the `tb80r` scripts, condensed
- [Research gaps](docs/appendix-research-gaps.md) — what is still open, by subsystem

## License

The new documentation is [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/): this README, [docs/](docs/), and the index we wrote in [reference/](reference/). Attribution is to the squirelworks project. The legal text is [LICENSE](LICENSE). What that text covers is [NOTICE](NOTICE).

`archive/` is not covered by this licence. Third-party material and course-derived extracts, including files kept under `reference/` that came from elsewhere, keep their own rights. Those sources are credited where the docs use them.
