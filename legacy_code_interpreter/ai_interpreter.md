# AI Explanations of Complex Code

Codebase: DOOM, `linuxdoom-1.10/`. Explanations were generated with Claude from the source code. Nothing was compiled or run.

## Section 1 – Z_Malloc() (`z_zone.c`)
- **Plain English**: DOOM's own memory manager. It walks a circular list of memory blocks from where it last stopped, looking for a large enough free one. Along the way it throws out "purgable" blocks, such as cached data that can be loaded again. Leftover space is split into a new free block.
- **Pattern**: Next-fit allocator over a doubly linked list.
- **Issues**: Sizes are rounded to 4 bytes, which can misalign 64-bit pointers. The value `(void*)2` is used as a marker for "in use, no owner". Running out of memory ends the game.
- **Improvements**: Align to 8 bytes or more, replace the magic value with a named flag, and test splitting and purging.

## Section 2 – FixedDiv() and FixedDiv2() (`m_fixed.c`)
- **Plain English**: Divides two fixed-point numbers (16 bits for the whole part, 16 for the fraction). If the result would be too large, `FixedDiv` returns the largest or smallest integer. Otherwise `FixedDiv2` does the division using floating point.
- **Pattern**: Overflow guard followed by the calculation.
- **Issues**: `>>14` is an unexplained threshold. The error says "divide by zero" but the check is for overflow. An unused integer version is left in `#if 0`.
- **Improvements**: Comment the threshold, correct the message, remove dead code and test edge values.

## Section 3 – R_PointOnSide() (`r_main.c`)
- **Plain English**: Decides which side of a dividing line a point is on (0 = front, 1 = back). The renderer needs this to walk its map tree (BSP) in the right order.
- **Pattern**: Fast paths first: vertical line, horizontal line, then sign bits. Multiplication is the last resort.
- **Issues**: The bit tricks are hard to read, and shifting by `FRACBITS` discards precision.
- **Improvements**: Name the sign tests, and compare against a 64-bit cross product in tests. Changing the precision could break old demo playback, so keep behavior identical.

## Section 4 – P_CheckSight() (`p_sight.c`)
- **Plain English**: Checks whether one object, such as a monster, can see another. It first looks up a precomputed "reject" table of sector pairs that can never see each other. If that does not rule it out, it traces a line through the BSP tree.
- **Pattern**: Cheap lookup before an expensive search. Each sector pair is one bit.
- **Issues**: Results are passed through global variables, and there is no bounds check on the reject table, which comes from the game data file.
- **Improvements**: Check the table size when loading a level and pass trace state in a struct.

## Section 5 – P_UnArchiveThinkers() (`p_saveg.c`)
- **Plain English**: Loads a saved game's objects. It removes the current ones, copies each saved object back into memory and rebuilds its pointers from stored index numbers.
- **Pattern**: Raw memory dump with index-to-pointer conversion.
- **Issues**: Pointers are cast to `int`, which is unsafe on 64-bit systems. Indexes and buffer length are not validated, so a damaged save file can crash the game. Saves depend on the exact memory layout.
- **Improvements**: Save fields one at a time in a versioned format and check every index.
