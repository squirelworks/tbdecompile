# Release notes — v0.1.0

Draft. The version string lives in the `v0.1.0` heading of `CHANGELOG.md`. The owner confirms it and cuts the tag. This draft does not publish a release.

## What this is

The first structured account of how the TB80 binaries work, written from the decompile notes already in the repository. The pages are the repository README and `docs/`.

A reader can follow the module map, the `.tbk` container, resource directories, live objects, OpenScript bytes, the paint handoff, and the launch path. A line is marked verified when a note names the function and the offset. A line is marked unverified when the notes do not, or when two notes disagree.

The user-facing introduction stays in [tbworldview](https://github.com/squirelworks/tbworldview). This repository links to it once, from the README.

## What moved

The previous front door is `archive/prior/`: `record/`, `trail/`, `manual/`, `research/`, `maps/`, `rename/`, `repair/`, `cipher/`, `editions/`, and the old root and archive READMEs. Viewers, sheets, the numbered trail, and the early notes stay where they were, under `archive/`. Nothing was deleted. `archive/README.md` is the guide.

## Left unverified

- Box name 8.0 against the notes' ToolBook II 8.1. Header bytes `01 00 00 08` are what the format notes record.
- A count of 192 segments. The BAS crosswalk's index row records 199. Segment 192 is one row.
- `FUN_1028_203c` as the script loader. The symbol map names `1028:203C` `CDBGETHANDLERBREAKCOUNT`. The selector the notes read is `FUN_10d0_12e0`.
- Low 2 bits of object `+0x0A`. The selector says "mode" there, and "low two bits" only for the book at `+0x22`.
- `FUN_1028_2e9c` as the caller of `FUN_1028_218a`.
- Name entries of 4 bytes.
- Directory id at word 0 versus the fourth word (`FUN_1128_1e44`).
- A quoted subtract that forms the search key. One stop annotated "id minus 1", and a button stores the id plus one.
- `FUN_1008_0438` as the bitmap-byte reader. The copy the later note names is `FUN_1118_0820`.
- The load of page `+0x47`, and its on-disk form.
- One font table versus the lock table at `DAT_1630_0136`.
- The body of `TBXEXECSCRIPT`.
- `TB80FLT` as only a paste filter for foreign files.
- A "3D function web" of 140 collapsed forwarders. The sheet in the archive removes one-callee forwarders and states its own count. See `docs/derived.md`.

Reader and Author paint and hit-testing offsets are unpublished. `docs/open-questions.md` records the gap and no offsets.

## Not in this text

Course pages, password recovery, emulator images, and session dumps stay in the archive. The new pages do not link to them. The pull request lists the paths for an owner decision. They were not deleted.
