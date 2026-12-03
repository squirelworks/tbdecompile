# The 11.5 export

**Unverified.** ToolBook 9.0 is the 32-bit product. The TB80 images are 16-bit New Executables. ToolBook 11.5 can write a second description of a book that 8.1 stored as records.

## What was checked

**Verified from project notes** as the export that was produced, from the format notes. In `Instructor115.ini`, under `[Options]`, `saveSpecial=true` is set. The book is opened, the version warning is answered, Author level is F3, and File → Save To XML writes a folder named for the book plus `TBX`. A `.tbkx` file is a ZIP of that folder. Opening the ZIP in 11.5 imports it and rebuilds a book.

**Unverified.** The schema says Bounds is required on a draw object and Vertices is optional. The 8.1 file stores bounds. The export expands those bounds into a Vertices list. The schema spells IrregularPolygon `IrregularPloygon`. Saving from the 11.5 trial converts the book. An 8.1 runtime cannot open that converted file. 8.1 stores an imported picture as a basic blob and turns it into a BMP. 11.5 stores WMF, JPG, TIF, BMP, PNG, and GIF as themselves.

**Unverified.** 11.5 is 32-bit and runs on 64-bit Windows. It requires MSXML 4. MSXML 6 does not stand in for it. The last installer noted in the SME folder is the 2012 package, with Patch 4 (4 August 2015) applied after install. The public Knowledge Base notes on activation after the product ended, and on the Repair Kit, are [reference/worldview-v1.0.0r5/SME/kb-notes.md](../reference/worldview-v1.0.0r5/SME/kb-notes.md). They do not describe the 8.1 record layout.

## What this page leaves in the source folder

**Unverified.** [reference/worldview-v1.0.0r5/SME/README.md](../reference/worldview-v1.0.0r5/SME/README.md) is the correspondence note. The correspondent's name and the Knowledge Base address are in [tbworldview](https://github.com/squirelworks/tbworldview/blob/main/docs/history/people.md).

**Unverified.** The hidden-command story in that note was still untested when it was written. The `saveSpecial=true` export above is the path the later format notes checked. Ledger entry WV-009 called the export a conjecture. The format chapter closed that conjecture for the specimen that was exported. WV-046 is the same shape: a `.TBK TBX` folder, and a `.tbkx` that is the folder zipped.
