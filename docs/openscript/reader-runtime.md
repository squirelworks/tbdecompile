# How the Reader scripts run

**Verified.** Line numbers are `archive/trail/tbwp0003/tb80r_polished.txt`. The handler index is [reader-catalog.md](reader-catalog.md), one line per distinct body. This page is the machinery those bodies share. It quotes only enough to show a construct.

## Two layers

**Verified**, lines 73969–73971 and 94914–94918. A public name often does no work. It returns the same call on a page of this system book. The page holds the private handler, usually with a leading underscore.

```
to get ASYM_GetFileDate fName, formatString
	return _ASYM_GetFileDate(fName,formatString) of page "File Management" of self
end
```

```
to get _ASYM_FirstNavigablePage
	in ASYM_WorkWindow()
		get firstPage(this book)
	end
	return it
end
```

**Verified** by `python3 docs/openscript/catalog.py`. 228 distinct bodies are only that page call. 670 distinct bodies contain a branch, a loop, a `linkdll`, or a `send`. The page names and how often they are called are [pages.tsv](pages.tsv). Section banners in the source (`--**** PATH MANAGER` and the rest) are [sections.tsv](sections.tsv). The same banner is repeated because the same page script is stored many times.

**Unverified.** That every public name has exactly one private implementation. 170 names have more than one distinct body. `buttonClick` has 19. The catalog lists each distinct body. Identical copies are one line.

## Entering the book

**Verified**, lines 39719–39791. `enterApplication` clears the session timer, then `forward`. If the target is not a book it uses `this book`. It asks `ASYM_CMS_CourseID()`. When that is not null it sends `_CMS_EnterApplication` to `page "CMS EnterApplication" of self`, with a bookmark file name built on `page "bookmarking" of self` when `ASYM_AutoBookMarks of bk` is true.

**Verified**, lines 39746–39773. The window chrome runs only when `sysLevel = "reader"`. A null caption is filled from `ASYM_Caption` of the book, otherwise `INFO_Title`. `ASYM_FullScreen` removes the caption bar and the border and maximizes. Otherwise the book's border style and caption bar are copied onto `mainWindow`. `ASYM_Modal` sets `ASYM_ModalState` of this book.

**Verified**, lines 39775–39788. Bookmarks are read from the bookmarking page. If `ASYM_LogStatus()` is null and the book's log type is not null and not `"none"`, `ASYM_LogStart` runs. A return of `"<exit>"` sends `_ASYM_ReaderExit`.

**Verified**, line 39791. The handler ends by assigning `matColor of mainWindow` to itself.

**Verified**, lines 39794–39797. `enterBook` forwards, then reads `ASYM_BookSysBooks of target`. The rest of that handler is in the catalog entry for `enterBook`.

## Entering a page

**Verified**, lines 40122–40221. The long `enterPage` stores whether the page and its parent are clean for `"htmlExport"`, sends `_ASYM_ResetPgWidgets "enterpage"` to the page named `Test Item Reset` (page 23 when that page has that name, otherwise the page looked up by name), then restores the clean flags so the reset does not mark the page dirty.

**Verified**, lines 40148–40154. When `s_ASYM_LogPages` is true it formats `ASYM_GetString("logPageEntry", …)` with `ASYM_NameOrID(this page)` and calls `ASYM_LogWriteEntry`. Then it `forward`s.

**Verified**, lines 40156–40212. After `forward` it walks `sysbooks`, counts short file names, and removes duplicate entries of any name that is not this system book's own short name. The loop uses `mmYield` / `mmyield` and `clear sysError` around the removal, and stops after ten passes.

**Verified**, lines 40214–40220. If this window is `ASYM_WorkWindow()`, it sends `ASYM_PageEntered` to `currentPage` of every other open window.

A shorter `enterPage` at lines 4726–4753 only adjusts `customSize` and `borderStyle` from `textOverflow` and `textRightOverflow`. That body is a different object. Both are in the catalog.

## Navigation

**Verified**, lines 94914–94948. Next, previous, first, and last are not `go to page` with a quoted id. Inside `ASYM_WorkWindow()` they call `firstPage(this book)`, `lastPage(this book)`, `nextPage(this page)`, and `previousPage(this page)`. Next returns null when `pageNumber of it` is less than `pageNumber of this page` (the built-in next wrapped). Previous returns null when the page number increased.

**Verified** by a scan of the extract while writing the digest. The text `go to page` does not occur. Two lines use `go to` with a reference: line 29065 `go to targetRef`, line 29128 `go to pg`. Those sit in `_ASYM_Reset`, catalogued under its line span.

The public getters `ASYM_NextNavigablePage` and the three siblings are one-statement page calls onto `"Navigation Management"`. The private bodies above are the implementation.

## Buttons, keys, and dialogs

**Verified**, lines 5072–5088. One `buttonClick` is the dialog button. `escape of target` closes the window. `help of target` calls `asym_winHelp` in `mainWindow`. Any other button stores `name of target` in `_s_ASYM_AskRequestCmdButtonResponse` and hides the window.

```
to handle buttonClick
	conditions
		when escape of target = true
			close this window
		when help of target = true
			in mainWindow
				get asym_winHelp(helpTopic,helpFile)
			end
		else
			hide this window
		end
end
```

The `in mainWindow` / `end` pair is a scope, the same shape as `in ASYM_WorkWindow()` in the navigation getters. **Unverified** how many other handlers use `in`. The catalog does not list `in` separately.

**Verified** from the catalog. Another `buttonClick`, lines 86396–86421, sends `ASYM_ButtonClick`. Nineteen distinct `buttonClick` bodies are in the catalog. They are not one handler.

**Verified**, lines 5091–5111. `keyDown` on arrow keys walks `objects of self`, drops objects whose `visible` is false, and treats `name of target` as a button number after clearing the first character. The rest of that body is the catalog entry.

**Verified** from the catalog. The long ask/request implementation is `_asym_ask_request` at lines 30461–30707. The name `asym_ask` also has a six-statement body at lines 74253–74264. `asym_request` has more than one distinct body. What each returns is the catalog line, not a second copy of the body here.

## Properties the scripts read and write

**Verified** by `python3 docs/openscript/catalog.py`, which writes [reader-properties.tsv](reader-properties.tsv). A row is an identifier immediately before `of target`, `of self`, `of mainWindow`, or `of this book`, and the number of such lines. Comments are skipped. 94 pairs.

The frequent ones:

| Property | Object | What the scripts use it for | Evidence |
|---|---|---|---|
| `validClip`, `isPlayable`, `clipSpec`, `whatStage` | self | Clip and media state on the stage page | The property table. Handlers `setClipControls`, `mediaPlaying`, `mediaPosition` in the catalog. |
| `name` | self, this book, target | Identity. Dialog `buttonClick` stores `name of target`. Page logging uses `ASYM_NameOrID`. | Lines 5086 and 40150. |
| `ASYM_WID_QType` | target | Question-widget type, read when resetting a page | Catalog entry `_ASYM_Reset`. |
| `_sliderPos`, `_sliderMax`, `_sliderMin`, `_thumbWidth`, `_thumbPosition`, `_sliderRatio` | target | Slider storage. The public get/set pair is the underscore name. | Lines 45238–45244. |
| `checked`, `borderStyle`, `checkedGraphic`, `normalGraphic` | target | Button and field appearance | Property table. |
| `caption`, `captionBar`, `borderStyle`, `matColor`, `state` | mainWindow | Reader chrome set from the book in `enterApplication` | Lines 39748–39767 and 39791. |
| `ASYM_AutoBookMarks`, `ASYM_LogDestination`, `ASYM_IsScored`, `ASYM_ModalState` | this book | Session flags | Lines 39738 and 39770. |
| `CDMediaPath`, `HDMediaPath` | this book | Where media is looked up | Property table. **Unverified** which getter reads them first. |
| `text`, `bounds`, `script` | self or this book | Rare in this pattern (one to five lines) | Property table. |

**Unverified.** Identifiers that are local variables written as `x of y` are in the same table. `i of this book` (11 lines) may be that, not a real property.

## DLL calls

**Verified**, lines 63–69, and [reader-dll.tsv](reader-dll.tsv) from the same script. `linkdll "library"` lists calls and is closed by `end`. The script also counts `linkDLL32`. A row is one declared function. 270 rows. The libraries that occur are `user` / `USER`, `kernel`, `gdi` / `GDI`, `tbdos.dll`, `tbwin.dll`, `tbdlg.dll`, `tbfile32.dll`, `tbcbt.dll`, `tbreg.dll`, `mapi.dll`, `mmsystem`, and `shell.dll`, plus a few `linkdll` lines whose library is an expression rather than a quoted name (line 127: `linkDLL ASYM_ProductPrefix() & "win.dll"`).

```
linkdll "user"
	WORD GetDesktopWindow()
	WORD GetWindow(WORD,WORD)
	INT EnableWindow(WORD,WORD)
end
```

**Verified**, lines 56–108. `disableTaskSwitching` uses those user calls to walk the desktop's windows and `EnableWindow` the ones in other tasks. It then translates message `0x0112` (`SC_*` comments in the following handler) to `_WM_SYSCOMMAND`. **Unverified** that every `0x0112` site is the same message. The comments on lines 113–116 name `SC_PREVWINDOW`, `SC_NEXTWINDOW`, `SC_TASKLIST`, and `SC_MINIMIZE`.

The `tbcbt` declarations are the password module's entry points. The cipher is [Password](../password.md). No password value is recorded here.

## Syntax this file actually uses

**Verified** by the bodies cited above, not by the keyword resource. Resource `0x77` is [OpenScript reference](../openscript-reference.md). **Unverified** which of these words are opcodes in that resource.

| Word | Where it shows up |
|---|---|
| `to handle`, `to get`, `to set` | Every declaration. |
| `end` | Closes the handler, and also `if`, `step`, `while`, `conditions`, `linkdll`, and `in`. |
| `end if` | Some bodies (line 3004). The column-zero parser treats the next declaration as the end of a body that never uses a column-zero `end`. Those bodies are still catalogued. |
| `if`, `else`, `conditions`, `when` | Branches. `enterApplication` uses both `if` and `conditions`. |
| `step`, `while`, `break step`, `continue step` | Page-enter's sysbook walk, lines 40161–40204. |
| `forward`, `forward to system` | Pass the current handler on. `enterApplication` forwards before it changes the window. `_WM_SYSCOMMAND` forwards to system in the `else`, line 119. |
| `send … to …` | A named handler on an object or on `page "…" of self`. |
| `get`, `it`, `return` | Call a getter. `it` is the value until the next `get`. |
| `in …` / `end` | Run the enclosed gets in another container. Navigation and help use it. |
| `system`, `local` | Scope. `system STRING name` and `local WORD i,j,n` both occur (lines 3 and 40126). |
| `put … after` | Builds the ini path, line 94958. |
| `clear`, `increment`, `decrement` | Lists and counters in the sysbook walk. |
| `push`, `pop` | Window lists in `disableTaskSwitching`. |
| `linkdll`, `linkDLL32` | External calls. |
| `translateWindowMessage` / `untranslateWindowMessage` | Binds a Windows message to a handler. |
| `close this window`, `hide this window` | Dialog `buttonClick`. |

## What is still unclear

- Which program wrote the polished file. The compression note's named output is a 33-handler JSON. This file is 95442 lines. See the digest overview.
- Whether two catalog lines whose statement lists match are the same behavior when the body is longer than the facts line shows. The facts line does not include every call.
- The 19 `buttonClick` bodies other than the dialog one and the `ASYM_ButtonClick` send. They are listed. Their difference is the catalog line, not a prose reading of each.
- `CDMediaPath` and `HDMediaPath`: present as properties, reader not named here.
- Names that look cut off (`ASYM_Fin`, `ASYM_Get`, `ASY`, `_ASYM_AppendFileToPa`). **Unverified** whether the expander dropped the rest of the identifier. They are in the empty-body section of the catalog.
- Seven header lines are `to get` or `to handle` with no name (lines 26674, 27025, 56439, 67862, 73308, 81601, 81878). They are not in the catalog.
