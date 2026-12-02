# Property ids

**Verified from project notes.** Standard property ids were recovered from NE resource type `0x2D1`, id `0x2D0`, in `TB80BAS`. `COMPILERPROPINFOFROMINDEX` locks a different resource, CMP `0x70`. The two pools are not the same table. Evidence: [OpenScript](openscript.md) and `reference/worldview-v1.0.0r5/ToolBook_Chapter.md`.

| Id | What the notes call it | Where a function is named |
|---|---|---|
| `0x4004` | Bounds | The chapter lists the id. No store instruction is named on this row. **Unverified** as a write. |
| `0x4023` | Script | Same. The script selector is `FUN_10d0_12e0`, which reads a mode and a word, not this id. |
| `0x402e` | Text | Same. Field text at object `+0x24` is [Objects](objects.md). |
| `0x4034` | Vertices | Same. |
| `0x4050` | Point array | **Verified from project notes.** `SetPointArray` is `FUN_1408_00d8` (`1408:00D8`). It stores the count at `+0x30`. |
| `0x409A` | `stretchGraphic` | **Verified from project notes** as bit 0 of the graphics block at `+2`. `FUN_1230_18d2` walks that block. |
| `0x4016` | Background size | **Unverified** as a named body. The paint note says the property asks the background object for its size. |
| `0x429d` | Forwarded property | **Unverified.** The same note says it is forwarded when the background reference is nonzero. |

**Unverified.** The registrar `FUN_1058_0a98` (`1058:0A98`) is the function [Book file](tbk.md) cites for property ids the author path writes. This table does not repeat ids that page does not name.

**Unverified.** An id in the resource is the name the author UI uses. It is not, by itself, the offset on the live object. Bounds on the live object are `+0x0F`, `+0x11`, `+0x13`, and `+0x15`. The id `0x4004` and those four words are two layers. The instruction that expands the on-disk property block into those words is not named. See [Research gaps](appendix-research-gaps.md).
