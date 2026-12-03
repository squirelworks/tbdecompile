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

## Messages and startup, 2026-12-03

opentoolbook8 `148d710`, `SETTLED.md` "Page messages", "Forward", "Opening messages", "TB80.INI", and "Calls". Tests: `tests/test_forward.py`, `tests/test_openscript.py` (`test_forward_runs_the_next_book`), `tests/test_startup_order.py`, `tests/test_sysbooks_messages.py`, `tests/test_enter.py`, `tests/test_tb80ini.py`. No `FUN_` in this repository's BAS notes is cited for the send. The order is the trace and the synthetic log. **Unverified** as a named instruction here.

**Message path.** A message goes to the object it names and then up: the groups that hold it, its page, the page's background, the book, then each `sysBooks` book. A message to a background starts at the background. A message to the book starts at the book. `forward` follows that same path. The next handler gets the same arguments and the same `target`. A level with no handler is skipped. A handler that does not `forward` ends the path. When no handler is left, a `handle` message goes to the host as a built-in of that name, and an unknown name is ignored. The lesson and its system books store no `to handle forward` and no `to get forward`.

**Leave and enter.** A `go to page` inside the book sends `leavePage` to the old page, then `leaveBackground` and `enterBackground` when the two pages do not share a background, then `enterPage` to the new page, while the handler that ran `go` is still running. A page name matches regardless of case. A go to a page of another book opens that book and sends `enterBook`, `enterBackground`, then `enterPage`.

**Opening order.** Opening a book sends, in this order, `enterSystem`, `enterApplication`, and `enterBook` to the book, then `enterWindow` to the book, `enterBackground` to the opening page's background, `enterPage` to the opening page, and `firstIdle` to the page. A synthetic log of those seven names is exactly that sequence. The opening page is the page a startup handler went to, otherwise the first stored page. A go to another book during any of them stops the sequence. After the first paint, `idle` is sent to the page on screen. `enterSystem` and `enterApplication` are the lesson's own handlers.

**`TB80.INI`.** The search is the book's folder, then `<windows>\asym\runtime`, then `<windows>`. The keys that are read are `startupSysBooks` (a comma list, stored lower-cased), `startupBook`, `startupWidth`, and `startupHeight`. A missing file or key keeps the default: no startup system books, no startup book, and no startup size. `startupWidth` and `startupHeight` are pixel sizes for the opening window. `startupBook` is the book to open when the command names none. Names the INI already listed are not repeated when a book binds the same name.

**Roles only.** The books a lesson pushes, first item first, answer by role. The trainer book answers `initializeTrnr`. The records book answers `initializeRecs` and `openSession`. The test book answers `initializeTest`. The base book answers `initializeBase` and `gotoPageList`. `tb80anm.sbk` is the animation book. `tb80r.sbk` is the reader book. A book whose startup pushes nothing leaves `sysBooks` empty. This page does not print the lesson's file name or the shell's file name.
