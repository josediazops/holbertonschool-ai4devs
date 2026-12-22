# Risk Assessment - DOOM (linuxdoom-1.10)

| # | Risk | Severity | Notes | Mitigation |
|---|------|----------|-------|------------|
| 1 | Unvalidated save files | High | `P_UnArchiveThinkers` trusts indexes and data from the file (`p_saveg.c`) | Check buffer length and every index |
| 2 | Not safe on 64-bit systems | High | Saved-game code casts pointers to `int` | Use a portable save format and pointer-sized types |
| 3 | Unsafe string handling | High | 87 lines use `sprintf`, `strcpy` or `gets`; not all are necessarily exploitable | Review each and use bounded functions |
| 4 | No automated tests | High | Changes can break behavior without anyone noticing | Add tests for math, memory and save loading first |
| 5 | Outdated platform APIs | Medium | Needs OSS sound (`/dev/dsp`) and a 256-color X11 display | Move to a portable library such as SDL |
| 6 | 4-byte memory alignment | Medium | `Z_Malloc` may misalign 64-bit pointers | Align to at least 8 bytes |
| 7 | Heavy use of global state | Medium | For example, line-of-sight results pass through globals, making code hard to test | Pass data in structs, one module at a time |
| 8 | Misleading error message | Low | `FixedDiv2` reports "divide by zero" for an overflow | Correct the message |

## Priority
1. Add tests (risk 4), so later changes can be checked.
2. Fix save loading and 64-bit problems (risks 1 and 2).
3. Review string handling (risk 3).
4. Address the remaining risks.

## Basis
Severity is a judgment based on reading and searching the source. The code was not compiled or run, so these risks have not been reproduced.
