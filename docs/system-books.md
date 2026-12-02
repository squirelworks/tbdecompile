# System books

**Verified from project notes.** A system book uses the same container as a lesson book. The extension is the role. The reader looks for magic `0x22222222` after the stub, usually at `0xC00`, and then anywhere if the stub is not that length. Evidence: `archive/prior/record/02-formats.md`.

## The Instructor books

**Verified from project notes.** The changelog names three Instructor system books that are a stub in the 11.5 tree, and names `TB80ANM.SBK` and `TB80R.SBK` at `a613`. Evidence: the v0.0.10 and v0.0.10r5 lines in `CHANGELOG.md`.

**Verified from project notes.** `tb80r.sbk` holds compressed handlers. A search for the plain words `to handle` finds none. The expander still yields handlers, because the prefix is keyword bytes. The expanded text is `archive/trail/tbwp0003/tb80r_polished.txt`. That file is vendor-authored and was not copied. The condensed account is [Reader digest](openscript-reader-digest.md).

**Unverified.** What those handlers do when a lesson is running has not been traced as a call log. The opening of the extract is application enter, a log file, and window enablement. That sample is not the book's contract.

**Unverified.** `tb80anm.sbk` and `tb80hyp.sbk` are named as animation and hyperlink books in the same notes. No expanded handler text for them is cited here. A later size check says the ToolBook 11.5 files of those three names are a short stub, not the 8.1 books. Evidence: the v0.0.10r5 changelog line.

## What a lesson asks of a shell

**Unverified.** Lessons call shell initialisers, a session-open handler, and a page-list handler by name. The names are in the lesson script. The call was not watched, and the order in `toolbook.lst` was not watched. Evidence: `archive/prior/record/15-system-books.md`. This page does not print the lesson's file name or the shell's file name.

**Verified from project notes.** Removing the books a lesson pushes changes what the running shell can do. The lesson file itself can still open. That sentence is a run note, not a function offset. Evidence: `archive/prior/record/01-corpus.md`, read for the behaviour and not for the book names.
