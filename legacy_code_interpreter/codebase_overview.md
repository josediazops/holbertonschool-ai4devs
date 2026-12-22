# Codebase Overview - DOOM (linuxdoom-1.10)

Source: https://github.com/id-Software/DOOM (GPL-2.0)

## What It Is
The engine of id Software's first-person shooter DOOM. This overview covers the main game in `linuxdoom-1.10/`; the `sndserv/`, `ipx/` and `sersrc/` folders are separate helper programs.

## Age
- Game first released in December 1993.
- Source code released on December 23, 1997 (Linux version).
- Latest repository commit: January 16, 2024 (added GPL information).

## Size
| Metric | Value |
|--------|-------|
| Language | C |
| Files | 124 (62 `.c`, 62 `.h`) |
| Total lines | 54,640 |
| Non-blank lines (LOC) | 45,335 |

Measured with `cat *.c *.h | wc -l` and `cat *.c *.h | grep -cv '^\s*$'`. Non-blank lines include comments.

Largest `.c` files: `info.c` (4,670 lines), `tables.c` (2,130), `p_enemy.c` (2,008), `m_menu.c` (1,893), `wi_stuff.c` (1,850).

## Structure
File name prefixes group the modules: `d_` main loop and networking, `g_` game logic, `p_` gameplay simulation, `r_` rendering, `i_` system-specific code, `s_` sound, `w_` data files, `z_` memory.

## Main Dependencies
- GCC and Make
- X11 libraries (`libX11`, `libXext`)
- `libnsl` and the math library (`libm`)
- Linux sound interface (OSS), used with the separate `sndserv` program
- DOOM game data (WAD file), not included with the source

## Known Issues and Pain Points
- **No automated tests** were found in the repository.
- **Linux only:** the DOS version was not released because of a copyrighted sound library.
- **Old display support:** the video code requires a 256-color (8-bit PseudoColor) screen.
- **64-bit portability:** `p_saveg.c` casts pointers to `int` when handling saved games.
- **Unsafe string handling:** 87 lines use `sprintf`, `strcpy` or `gets`. Each needs review for buffer overflows.
- **Unfinished work:** 16 lines contain `FIXME`.
- **Movement and line-of-sight code:** John Carmack's README describes it as messy, with some failure cases.

## Scope of This Review
These findings come from reading and searching the source. The code was not compiled or run.
