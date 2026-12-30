# smol68k-bitstreams

<!-- table -->
| machine   | board    | label                        | build_id         | cpu   | mhz   | date       | status    | notes                                                                    |
| --------- | -------- | ---------------------------- | ---------------- | ----- | ----- | ---------- | --------- | ------------------------------------------------------------------------ |
| a4000t    | AS02MC04 | Amiga 4000T + Picasso IV     | fb1a588a4a400000 | 68040 | 76.9  | 2026-12-26 | tested    | Zorro cards, no A4091                                                    |
| a4000t    | AS02MC04 | Amiga 4000T + Picasso IV     | 1aae4f3a4a400000 | 68040 | 76.9  | 2026-12-30 | untested  | SCSI data through host memory; optional real bus errors                  |
| quadra800 | AS02MC04 | Macintosh Quadra 800         | 0bdce653a8000000 | 68040 | 76.9  | 2026-12-24 | tested    | boot with a fresh PRAM                                                   |
| se30      | AS02MC04 | Macintosh SE/30              | 0bdce6505e300000 | 68030 | 16.1  | 2026-12-24 | tested    |                                                                          |
| mvme147   | AS02MC04 | Motorola MVME147             | 0bdce65014700000 | 68030 | 25.0  | 2026-12-24 | tested    | 147-Bug                                                                  |
| bootslop  | AS02MC04 | Multiboot bootstrap (slot 0) | 7d8ec40700000000 | none  | 100.0 | 2026-12-23 | bootstrap | multiboot bootstrap, flash slot 0                                        |
| a4000     | AS02MC04 | Amiga 4000 (68040)           | 0bdce65a4b000000 | 68040 | 76.9  | 2026-12-24 | tested    | Zorro cards                                                              |
| a3000     | AS02MC04 | Amiga 3000 (68040)           | 0bdce65a30400000 | 68040 | 76.9  | 2026-12-24 | tested    | Zorro cards                                                              |
| hp340     | AS02MC04 | HP 9000/340                  | 4537600000000000 | 68030 | 16.7  | 2026-12-30 | tested    | 98265A SCSI                                                              |
| sun3x     | AS02MC04 | Sun 3/80                     | b02ddca000000000 | 68030 | 10.0  | 2026-12-30 | tested    | framebuffer, keyboard, mouse; serial console option                      |
| a3000     | AS02MC04 | Amiga 3000 (68030)           | 5960b2ea30300000 | 68030 | 76.9  | 2026-12-30 | tested    | Elfmania fixed (blitter nasty slots); RTC; SCSI data through host memory |
| tt030     | AS02MC04 | Atari TT030                  | 750e154000000000 | 68030 | 32.3  | 2026-12-30 | tested    | TOS 3.06; 50 Hz ST mode, CPU throttle, PSG DC fix                        |
<!-- /table -->
