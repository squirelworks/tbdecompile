# TBWorldview

Written record of the ToolBook 8 reverse-engineering work.
The books are a training course set that ran in Click2learn ToolBook II 8.1 shells.
The engine is the 16-bit Asymetrix runtime `TB80RTM`.

This repository is the notes. It does not contain the ToolBook binaries, the course books, or the reader source.

## Print

[`_production/TBWorldview_printable.pdf`](_production/TBWorldview_printable.pdf) is the double-sided binder for `v1.0.0r4`. It was not rebuilt for `v1.0.0r5`. The ledger is the r5 statement. Print the PDF duplex, flip on the long edge.

## In this directory

- `00_Index.pdf` — package map
- `01_Overview.pdf` — status of the work
- `02_Architecture.pdf` — runtime architecture
- `03_Naming_Progress.pdf` — function-naming coverage
- `ToolBook_Architecture.md`, `ToolBook_Chapter.md`, `naming_summary.md`, `toolbook_naming_progress.md` — source notes

## Subdirectories

- `Modules/tb80*_knownnames/` — confirmed renames and nameable lists, one directory per DLL
- `Modules/module_catalog.md` — what each runtime module does, and the export ordinals that matter
- `BookFormat/` — on-disk page and widget records
- `OpenScript/` — bytecode decoder notes
- `SoftICE/` — dynamic analysis
- `Runtimes/` — clean-room reader status
- `SME/` — the ToolBook 11.5 `.TBKX` export and Knowledge Base notes. The correspondent's name and the Knowledge Base address are in [tbworldview](https://github.com/squirelworks/tbworldview/blob/main/docs/history/people.md).
- `Worldview/` — the ledger, the reader notes, the Win16 tangent, and who used ToolBook. The current ledger is `v1.0.0r5`. The printable binder is still the `v1.0.0r4` PDF.

## Related repositories

- [toolbookunpacker](https://github.com/squirelworks/toolbookunpacker) — unpacks the Optloader-wrapped NE images
- [Foolbook](https://github.com/squirelworks/Foolbook) — modern viewer
- [TBpipeline](https://github.com/squirelworks/TBpipeline) — the reader and the 16-bit hosts. `documentation/` at `93ce117` is the record this print cites.
