# smol68k-bitstreams

<!-- table -->
| machine   | board    | label                        | build_id         | cpu   | mhz   | date       | status    | notes                                                                               |
| --------- | -------- | ---------------------------- | ---------------- | ----- | ----- | ---------- | --------- | ----------------------------------------------------------------------------------- |
| a1200     | AS02MC04 | Amiga 1200 (68040)           | 0b5fb8c000000000 | 68040 | 76.9  | 2026-12-30 | tested    | IDE, AGA, floppy                                                                    |
| a3000     | AS02MC04 | Amiga 3000 (68030)           | 5960b2ea30300000 | 68030 | 76.9  | 2026-12-30 | tested    | Elfmania fixed (blitter nasty slots); RTC; SCSI data through host memory            |
| a3000     | AS02MC04 | Amiga 3000 (68040)           | 0bdce65a30400000 | 68040 | 76.9  | 2026-12-24 | tested    | Zorro cards                                                                         |
| a4000     | AS02MC04 | Amiga 4000 (68040)           | 0bdce65a4b000000 | 68040 | 76.9  | 2026-12-24 | tested    | Zorro cards                                                                         |
| a4000t    | AS02MC04 | Amiga 4000T + Picasso IV     | 5960b2ea4a400000 | 68040 | 76.9  | 2026-12-30 | tested    | Zorro cards, no A4091; Picasso IV Auto display switch; IDE READ/WRITE MULTIPLE; RTC |
| dn3500    | AS02MC04 | Apollo DN3500                | 49a3a5b000000001 | 68030 | 10.0  | 2026-12-30 | tested    | Domain/OS 10.4; calendar RAM persists (--calram)                                    |
| falcon030 | AS02MC04 | Atari Falcon030              | 340cccf000000000 | 68030 | 16.1  | 2026-12-31 | tested    | TOS 4.04 / EmuTOS; IDE (EmuTOS)                                                     |
| tt030     | AS02MC04 | Atari TT030                  | 750e154000000000 | 68030 | 32.3  | 2026-12-30 | tested    | TOS 3.06; 50 Hz ST mode, CPU throttle, PSG DC fix                                   |
| hp340     | AS02MC04 | HP 9000/340                  | 4537600000000000 | 68030 | 16.7  | 2026-12-30 | tested    | 98265A SCSI                                                                         |
| quadra700 | AS02MC04 | Macintosh Quadra 700         | 1212afb000000000 | 68040 | 25.0  | 2026-12-30 | tested    | Mac OS 7.5.3; floppy boot at power-on not yet                                       |
| quadra800 | AS02MC04 | Macintosh Quadra 800         | 0bdce653a8000000 | 68040 | 76.9  | 2026-12-24 | tested    | boot with a fresh PRAM                                                              |
| se30      | AS02MC04 | Macintosh SE/30              | 750e154000000000 | 68030 | 16.1  | 2026-12-30 | tested    | floppy (SWIM in IWM mode) fixed                                                     |
| mvme147   | AS02MC04 | Motorola MVME147             | 0bdce65014700000 | 68030 | 25.0  | 2026-12-24 | tested    | 147-Bug                                                                             |
| mvme167   | AS02MC04 | Motorola MVME167             | 4cba7b8d00000000 | 68040 | 25.0  | 2026-12-31 | tested    | 167Bug; NVRAM persists (--nvram)                                                    |
| bootslop  | AS02MC04 | Multiboot bootstrap (slot 0) | 7d8ec40700000000 | none  | 100.0 | 2026-12-23 | bootstrap | multiboot bootstrap, flash slot 0                                                   |
| sun3x     | AS02MC04 | Sun 3/80                     | b02ddca000000000 | 68030 | 10.0  | 2026-12-30 | tested    | framebuffer, keyboard, mouse; serial console option                                 |
<!-- /table -->
