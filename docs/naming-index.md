# Naming tables

The full tables are the TSV files. This page does not copy them, so a later row does not require this page to change. A row is a candidate until the third column has a name.

| Module | Full table | Confirmed names, already extracted |
|---|---|---|
| `TB80BAS` | `archive/prior/rename/bas_nameable.tsv` | `docs/naming.md` |
| `TB80RTM` | `archive/prior/rename/rtm_nameable.tsv` | `docs/naming.md` |
| `TB80CMP` | `archive/prior/rename/cmp_nameable.tsv` | `docs/naming.md` |
| `TB80BMP` | `archive/prior/rename/bmp_nameable.tsv` | `docs/naming.md` |
| `TB80UTL` | `archive/prior/rename/utl_nameable.tsv` | `docs/naming.md` |
| `TB80W16` | `archive/prior/rename/w16_nameable.tsv` | `docs/naming.md` |
| `TB80LNL` | `archive/prior/rename/lnl_nameable.tsv` | `docs/naming.md` |

**Verified from project notes.** The BAS file at `archive/prior/rename/bas_nameable.tsv` matches `reference/worldview-v1.0.0r5/Modules/tb80bas_knownnames/bas_nameable.tsv`. Columns are `category`, `function`, `confirmed_name`.

**Verified from project notes.** The same columns and the confirmed rows are also under `reference/worldview-v1.0.0r5/Modules/`. FLT, MM, NET, and RCR have confirmed-name READMEs there and no TSV.

**Unverified** as addresses. `naming_summary.md` in that package names `JpgAlloc` and six `Vbx*` helpers and does not give their addresses.

**Verified from project notes.** A pattern name is a candidate. Where a later note reads the body, that reading wins. `FUN_1040_0970` is `ExpandTextCore` in the CMP list and is the byte classifier in `docs/openscript.md`. `FUN_1028_23ec` is only a category row in the BAS TSV. `docs/resources.md` reads it as the extract body.

The scripts that applied names are the `rename_*.py` files in `archive/prior/rename/`. **Verified from project notes** as the scripts present there. Running them wants the listing they were written against, which is not in this repository.
