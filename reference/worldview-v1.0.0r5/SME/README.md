# ToolBook 11.5 and the TBKX export

Recorded 2026-10-12 from correspondence with the ToolBook writer who kept the public Knowledge Base. The correspondent's name and the Knowledge Base address are in [tbworldview](https://github.com/squirelworks/tbworldview/blob/main/docs/history/people.md).

## What the correspondent reported

ToolBook 9.5 and later can store a book as `.TBKX`. That file is a ZIP. Inside it are the images and other media, and an XML description of the book: pages, objects, bounds, layers, and properties.

The correspondent said ToolBook 11.5 has a hidden command that writes this ZIP. If an 8.1 lesson opens in 11.5, the export is a documented structure. The 8.1 on-disk records are not.

Two format notes match what is already known about these files:

- An 8.x book stream begins `03 4A 42 4F`.
- Later ToolBook files use a PE wrapper. The contractor's 8.1 shells already do. The first `0xC00` bytes are a PE stub, and the JBO stream starts at `ZZZTBKBOOKLOC`.

## Running 11.5

- 11.5 is 32-bit and runs on 64-bit Windows. ToolBook before 9.0 is 16-bit and does not.
- 11.5 requires MSXML 4. MSXML 6 is not a substitute.
- The last release is the 2012 installer, `TB115.zip`. Patch 4 is applied after install. Both are distributed from the Knowledge Base.
- The first launch starts a fully functional 30-day trial. An activation code is no longer available.
- A book saved by the trial forever shows "This was created using the Trial Version Of ToolBook" when the runtime opens it. Only a save from an activated copy clears that message. Exporting an existing book was not tested here, so it is not known whether an export counts as that save.

## Status on 2026-10-12

The correspondent had found archival notes for the path from 8.1 through 11.5 to `.TBKX`, and was testing them before sending the steps. The steps were not in hand when this note was written. No lesson from this set has been opened in 11.5 yet.

The 8.1 work is unchanged. Page markers, the OpenScript subset, and the polygon painter still stand. `.TBKX` is a second way to read the same books, if 11.5 will open them.

The unrun check is to open a lesson in 11.5, find the hidden save command, and compare the XML with the `80 65` records.

## Knowledge Base notes

Additional historical support material (activation constraints after EOL, Patch 4 contents, corruption recovery via the Repair Kit, and related publishing notes) is recorded in `kb-notes.md`. The source is the public ToolBook Knowledge Base. The correspondent's name and the Knowledge Base address are in [tbworldview](https://github.com/squirelworks/tbworldview/blob/main/docs/history/people.md).
