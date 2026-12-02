# Reader OpenScript digest

**Verified.** This page condenses `archive/trail/tbwp0003/tb80r_polished.txt`. That file was not edited. Counts below come from `python3 docs/openscript/inventory.py`, which prints `declarations 10039 unique 796 pages 57 banners 62`. The name list is [handlers.tsv](openscript/handlers.tsv). Pages the script calls are [pages.tsv](openscript/pages.tsv). Section banners are [sections.tsv](openscript/sections.tsv).

The byte encoding of a handler is [OpenScript](openscript.md) and [OpenScript reference](openscript-reference.md). This page is only the expanded Reader text.

## What the extract is

**Verified.** The file is 95442 lines. It is expanded OpenScript: handlers begin `to handle`, `to get`, or `to set`, and comments begin with `--`. It is not a course book. The names in it are Reader system scripts (`ASYM_*`, `enterPage`, `buttonClick`, pages such as `Navigation Management` and `File Management`).

**Verified** from `archive/trail/tbwp0003/tb80r_compression.md` lines 8–36. `tb80r.sbk` stores handlers in the same compression as other books, including the `to handle` / `to get` prefix. A windowed decode left `?` marks. Decoding against the whole book dropped those marks from 14256 to 66, and the note says the 66 that remain are question marks in the script. Stream boundaries were a scan, not a length prefix. The note's named output is `tbwp0004/tb80r_handlers.json`, 33 handlers.

**Unverified.** That this polished file is that JSON, or that run. This file has 10039 declarations and 68 `?` characters (counted while reading it for this page). 476 comment lines match `-- 0x` plus a handler, for example line 1: `-- 0x71a2d  to handle _CMS_EnterApplication`. That looks like an expander that kept a file offset. Which program wrote the file is not named.

**Verified.** Declarations, comments skipped, first word `to handle` / `to get` / `to set`:

| Form | Declaration lines | What it is |
|---|---|---|
| `to get` | 7934 | A value handler. |
| `to handle` | 1858 | A command or event handler. |
| `to set` | 247 | A property setter. |

796 unique names. The same name is declared many times. `ASYM_ObjectCenter` is the high count, 52 lines, first at line 58430 in [handlers.tsv](openscript/handlers.tsv). **Unverified** that those copies are byte-identical. The section banners repeat the same titles (62 distinct titles, hundreds of copies), which fits one script stored on many objects.

## Handlers by role

**Verified.** A call `of page "Name" of self` is how one page of this system book reaches another. 57 page names, tally in [pages.tsv](openscript/pages.tsv). The highest are `Path Manager` (1035), `Object Management` (456), `String Management` (441), `data manipulation` (288), `System Info` (253).

**Verified.** Banners of the form `--**** TITLE` label the same work. They repeat because the script is repeated. Distinct titles are in [sections.tsv](openscript/sections.tsv). The title is the role. A one-line purpose below is the title itself, not a trace of the body.

| Role, from the banner or the page name | What the scripts are for | Where to start |
|---|---|---|
| System message handlers | `enterApplication`, `enterBook`, `enterPage`, `leavePage`, `buttonClick`, `keyDown`, `sized` | `enterApplication` at line 39719. Event names and counts are in [handlers.tsv](openscript/handlers.tsv). `buttonClick` has 32 declaration lines, first at 5072. |
| Navigation Management | Next, previous, first, and last navigable page | Page name in [pages.tsv](openscript/pages.tsv). `go to page "…"` does not occur. See Idioms. |
| Modal dialogs, message box, popup page, popup menu | `asym_ask`, `asym_request`, `ASYM_MessageBox`, `ASYM_PopupPage` | `asym_ask` at line 73947. |
| Path, file, extension | Path and file helpers, forwarded to `File Management` or `Path Manager` | `ASYM_GetFileDate` at line 73969. |
| String, data, date, sorting | Text and list helpers | Banner `STRING MANAGEMENT`. |
| Clip, media, slider | Clip control and slider get/set | `sliderMax` at line 45238. |
| Logging, bookmarks, CMS | Session log and one CMS enter handler | `_CMS_EnterApplication` at line 2. `CMS STUFF` is a banner. |
| Test item response, score, feedback, reset | Question widgets inside the Reader, not a course | Banners `TEST ITEM RESPONSE`, `TEST ITEM SCORE`, `TEST ITEM FEEDBACK`. |
| Hyperlink, glossary, help, RTF help | Jumps and help popups | Banners `HYPERLINK MANAGEMENT`, `HELP`, `RTF Help Popup`. |
| Cursor, clipboard, printing, windows | GDI and window helpers, `linkdll` | Lines 63–69. |
| LMS, INET, HTTP | LMS and network wrappers | Page `LMS Support`, banner `INET WRAPPERS`. |
| Initialization, viewer, task switch, error | Startup, viewer container, errors | Banners `INITIALIZATION`, `VIEWER MANAGEMENT`, `GENERIC ERROR`. |

**Unverified** as a complete catalogue. A name that is only in [handlers.tsv](openscript/handlers.tsv) and not in the table above is still a handler in the file. Its purpose is the name, until the body is read.

## Constructs the file uses

**Verified** by reading the lines cited. A line-start tally (comments skipped) was run while writing this page: `if` 6218, `else` 1922, `step` 460, `while` 464, `conditions` 433, `when` 1306, `forward` as the first word 295, `send` 1590, `return` 8898, `local` 549, `system` 432, `linkdll` 377, `push` 274, `pop` 350. That tally is not `inventory.py`. Re-run it before treating a figure as current.

### Statements and control

**Verified**, lines 4726–4753. `forward` passes the event on. `if` / `else` / `end` branch. `step i from 1 to itemCount(it)` walks a list. `break step` leaves the loop.

```
to handle enterPage
	forward
	fld = field "main list" of self
	if textOverflow of fld > 0
		borderStyle of fld = "scrolling"
	else
		borderStyle of fld = "rectangle"
	end
```

**Verified.** `conditions` / `when` is the other branch form. `enterApplication` uses it after line 39746. `while` is the third loop. `increment` updates a number. `break` leaves a handler, not only a loop. Line 60 is `break` inside `disableTaskSwitching`.

### Names and scope

**Verified**, lines 3 and 39720–39721. `system` is a name that outlives the handler (`system STRING s_ASYM_LogDir`, `system s_cbtrhypexterr, …`). `local` is the handler's own name (`local bookmarkFn, logFn, preferredLogFn`). A bare assignment (`fld = …`, `bk = target`) is also used. **Unverified** which of those bare names are local by default.

**Verified**, lines 45238–45244. `to get` returns a value. `to set name to value` stores it. The stored name is often a leading-underscore property of `target`.

```
to get sliderMax
	return _sliderMax of target
end

to set sliderMax to value
	_sliderMax of target = value
end
```

### Properties

**Verified.** `name of object` is the property read. `self`, `target`, `this book`, `mainWindow`, and `it` (the value of the last `get`) are the usual objects. Properties read in the `enterPage` excerpt: `textOverflow`, `borderStyle`, `textRightOverflow`, `customSize`. The getter excerpt uses `_sliderMax`. A full property dictionary is not in this file. Ids on disk are [Property ids](property-ids.md).

### Commands, messages, handlers

**Verified.** `send name` and `send name args to object` invoke a handler. Line 4756 is `send closeThisWindow`. Line 39743 sends `_CMS_EnterApplication` to `page "CMS EnterApplication" of self`. `forward` is the pass-along. `get name(args)` calls a getter. The result is `it` until the next `get` (lines 4720–4723).

**Verified.** `go to page "…"` does not occur. Two lines use `go to`: line 29065 `go to targetRef`, line 29128 `go to pg`. Navigation helpers are named `ASYM_FirstNavigablePage`, `ASYM_LastNavigablePage`, `ASYM_NextNavigablePage`, and `ASYM_PreviousNavigablePage` in [handlers.tsv](openscript/handlers.tsv). **Unverified** that those four are what the Reader calls for Next and Back. Their bodies were not read for this page.

**Verified**, lines 39746–39748. Reader and Author are a string compare, not two files.

```
if sysLevel = "reader"
```

The same identifier is compared with `"author"` elsewhere in the file. **Unverified** how many of those branches differ in behavior. The count of the two comparisons was 20 `reader` and 14 `author` in one scan of `sysLevel = "…"`.

### DLL calls

**Verified**, lines 63–69. `linkdll "user"` declares Windows calls, closed by `end`.

```
linkdll "user"
	WORD GetDesktopWindow()
	WORD GetWindow(WORD,WORD)
	WORD GetWindowTask(WORD)
	INT EnableWindow(WORD,WORD)
	WORD IsWindow(WORD)
end
```

**Verified** from the same line-start scan. `linkdll` also names `kernel`, `gdi`, `tbdos.dll`, `tbwin.dll`, `tbdlg.dll`, `tbfile32.dll`, `tbcbt.dll`, `tbreg.dll`, `mapi.dll`, `mmsystem`, and `shell.dll`, in more than one capitalisation. The cipher those `tbcbt` calls use is [Password](password.md). No password from a book is in this digest.

## Idioms

**Verified.** The Reader does not inline every body on every page. A public handler forwards, or returns a call `of page "Role" of self`.

```
to get ASYM_GetFileDate fName, formatString
	return _ASYM_GetFileDate(fName,formatString) of page "File Management" of self
end
```

Lines 73969–73971.

**Verified**, lines 73950–73956. `forward` then a fallback is the other pattern. If the forwarded `it` is null, the handler calls a private name on a named page.

**Verified**, lines 4726–4734. Page enter adjusts a field: overflow selects `borderStyle`, and `customSize` is `small`, `medium`, or `large`. That is layout, not a jump to another book.

**Verified**, lines 2–14 and 39719–39743. Application enter keeps log names in `system` variables and, when a course id is present, sends `_CMS_EnterApplication`. The course id call is `ASYM_CMS_CourseID()`. This digest does not follow it into a course book.

**Unverified.** Dialogs. `asym_ask` and `asym_request` are the names at lines 73947 and 74571. Their buttons and return values were not read. `ASYM_MessageBox` and `ASYM_PopupPage` are the neighbouring names in [handlers.tsv](openscript/handlers.tsv).

## Keyword and property index

Keywords here are words the expanded text uses as syntax. They are not a dump of `TB80CMP` resource `0x77`. That resource is [OpenScript reference](openscript-reference.md). **Unverified** which of these words are opcodes in `0x77` and which are names the script defined.

| Word | Role in this file |
|---|---|
| `to handle`, `to get`, `to set` | Handler header. |
| `end` | Closes a handler, `if`, `step`, `while`, `conditions`, or `linkdll`. |
| `if`, `else`, `conditions`, `when` | Branches. |
| `step`, `while`, `break`, `break step` | Loops. |
| `forward` | Pass the current message on. |
| `send` | Call a handler. |
| `get`, `return`, `it` | Call a getter and use the result. |
| `system`, `local` | Scope. |
| `linkdll` | Declare an external call. |
| `push`, `pop` | Stack values. The slider and list code use both. |
| `put`, `clear`, `increment` | Assign, blank, add one. |

Properties cited above: `textOverflow`, `textRightOverflow`, `borderStyle`, `customSize`, `caption`, `_sliderMax`, `_sliderMin`, `_sliderPos`, `sysLevel`. **Unverified** as the full set. [handlers.tsv](openscript/handlers.tsv) `to set` rows are the properties this book defines.

## Still unclear

- Which program wrote `tb80r_polished.txt`, and how it relates to the 33-handler JSON named in `tb80r_compression.md`.
- Why this file has 68 `?` characters and the compression note says 66 remain.
- Whether repeated declarations of one name are the same body.
- The body of the four navigable-page getters, and of `asym_ask` / `asym_request`.
- Which syntax words are resource `0x77` keywords.
- What `ASYM_CMS_CourseID` returns. Not followed into a course.
- The 10-byte password table. Not in this extract. [Password](password.md).
