# smol68k-bitstreams

FPGA recreations of classic 68k machines on the AS02MC04, a decommissioned Alibaba Cloud
NIC with a Kintex UltraScale+ XCKU3P and no DRAM (main memory lives in the host RAM).
These are the flash images for smol68k, an MC68030/MC68040-compatible SoC in
SystemVerilog, running Amiga, Atari, Macintosh, VME, HP, Sun and Apollo machines.

<p align="center"><img src="docs/epyc-rig.jpg" width="700" alt="The test rig"><br>
<em>Kindly built and tested by our friend Epyc and 4 AS02MC04s.</em></p>

<!-- table -->
| machine   | board    | label                          | build_id         | cpu   | mhz   | date       | status    | notes                                                                                                                                                                                                                                                             |
| --------- | -------- | ------------------------------ | ---------------- | ----- | ----- | ---------- | --------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| a1200     | AS02MC04 | Amiga 1200 (68040)             | 15a2f67e00000000 | 68040 | 76.9  | 2027-01-01 | tested    | IDE, AGA, floppy; blitter fill timing, Lisa FMODE 3 lane 0, Paula disk restart fixes                                                                                                                                                                              |
| a2000     | AS02MC04 | Amiga 2000 + A2630-style 68030 | 15a2f67e00000000 | 68030 | 76.9  | 2027-01-01 | tested    | OCS; A2091 SCSI (needs --a2091-rom); 8 MiB fast RAM; Paula disk restart (Golden Axe loader)                                                                                                                                                                       |
| a3000     | AS02MC04 | Amiga 3000 (68030)             | 15a2f67a30300000 | 68030 | 76.9  | 2027-01-01 | tested    | Elfmania fixed (blitter nasty slots); RTC; SCSI data through host memory; Golden Axe loader fixed; per-card A2065 MAC (smol68k 15a2f67)                                                                                                                           |
| a3000     | AS02MC04 | Amiga 3000 (68040)             | 15a2f67a30400000 | 68040 | 76.9  | 2027-01-01 | tested    | Zorro cards; Golden Axe loader fixed; per-card A2065 MAC (smol68k 15a2f67)                                                                                                                                                                                        |
| a4000     | AS02MC04 | Amiga 4000 (68040)             | 15a2f67a4b000000 | 68040 | 76.9  | 2027-01-01 | tested    | Zorro cards; blitter fill timing and Lisa FMODE 3 lane 0 fixed; per-card A2065 MAC (smol68k 15a2f67)                                                                                                                                                              |
| a4000t    | AS02MC04 | Amiga 4000T + Picasso IV       | 8dd0265400000000 | 68040 | 76.9  | 2027-01-02 | untested  | FPU: radix-4 divide, trimmed FP frame, FBcc and common FP forms on the fast path, up to 4 FP ops beside the integer pipe (smol68k main d3d1ee6b; Starstruck -30% CPI); card: AmigaOS 3.1.4, Linux, Starstruck; acct, Zorro cards, Workbench 3.1 from SCSI not run |
| dn3500    | AS02MC04 | Apollo DN3500                  | d4a7132600000000 | 68030 | 25.0  | 2027-01-01 | tested    | Domain/OS 10.4; calendar RAM persists (--calram)                                                                                                                                                                                                                  |
| falcon030 | AS02MC04 | Atari Falcon030                | 3598b12000000000 | 68030 | 16.1  | 2026-12-31 | tested    | TOS 4.04 / EmuTOS; IDE (EmuTOS); blitter HOG holds the CPU                                                                                                                                                                                                        |
| tt030     | AS02MC04 | Atari TT030                    | 750e154000000000 | 68030 | 32.3  | 2026-12-30 | tested    | TOS 3.06; 50 Hz ST mode, CPU throttle, PSG DC fix                                                                                                                                                                                                                 |
| hp340     | AS02MC04 | HP 9000/340                    | 4537600000000000 | 68030 | 16.7  | 2026-12-30 | tested    | 98265A SCSI                                                                                                                                                                                                                                                       |
| quadra700 | AS02MC04 | Macintosh Quadra 700           | 1212afb000000000 | 68040 | 25.0  | 2026-12-30 | tested    | Mac OS 7.5.3; boots from floppy at power-on                                                                                                                                                                                                                       |
| quadra800 | AS02MC04 | Macintosh Quadra 800           | 7b4b46e000000002 | 68040 | 83.3  | 2026-12-31 | tested    | boot with a fresh PRAM                                                                                                                                                                                                                                            |
| se30      | AS02MC04 | Macintosh SE/30                | 750e154000000000 | 68030 | 16.1  | 2026-12-30 | tested    | floppy (SWIM in IWM mode) fixed                                                                                                                                                                                                                                   |
| mvme147   | AS02MC04 | Motorola MVME147               | 2da7feed00000000 | 68030 | 25.0  | 2027-01-01 | tested    | 147-Bug (FPU incl. packed decimal, IOT;T); NVRAM persists (--nvram); U-Boot from ROM bank 2 (--rom2); Linux                                                                                                                                                       |
| mvme167   | AS02MC04 | Motorola MVME167               | 012e58ea00000000 | 68040 | 25.0  | 2026-12-31 | tested    | 167Bug, System-mode self-test (CD2401 DMA); NVRAM persists (--nvram)                                                                                                                                                                                              |
| bootslop  | AS02MC04 | Multiboot bootstrap (slot 0)   | 7d8ec40700000000 | none  | 100.0 | 2026-12-23 | bootstrap | multiboot bootstrap, flash slot 0                                                                                                                                                                                                                                 |
| sun3x     | AS02MC04 | Sun 3/80                       | 70a66cb700000000 | 68030 | 10.0  | 2026-12-31 | tested    | SunOS 4.1.1; Linux/Debian (64 MiB)                                                                                                                                                                                                                                |
<!-- /table -->

## Gallery

<table>
<tr>
<td align="center"><img src="docs/screenshots/a3000.png" width="400" alt="Amiga 3000"><br><b>Amiga 3000</b> &mdash; Elfmania</td>
<td align="center"><img src="docs/screenshots/a4000.png" width="400" alt="Amiga 4000"><br><b>Amiga 4000</b> &mdash; Superfrog</td>
</tr>
<tr>
<td align="center"><img src="docs/screenshots/a4000t.png" width="400" alt="Amiga 4000T + Picasso IV"><br><b>Amiga 4000T + Picasso IV</b> &mdash; an 800x600 RTG screen</td>
<td align="center"><img src="docs/screenshots/a1200.png" width="400" alt="Amiga 1200"><br><b>Amiga 1200</b> &mdash; Workbench 3.1 (AGA)</td>
</tr>
<tr>
<td align="center"><img src="docs/screenshots/tt030.png" width="400" alt="Atari TT030"><br><b>Atari TT030</b> &mdash; Xenon</td>
<td align="center"><img src="docs/screenshots/falcon030.png" width="400" alt="Atari Falcon030"><br><b>Atari Falcon030</b> &mdash; EmuTOS desktop, IDE disk</td>
</tr>
<tr>
<td align="center"><img src="docs/screenshots/quadra800.png" width="400" alt="Macintosh Quadra 800"><br><b>Macintosh Quadra 800</b> &mdash; Mac OS 7.5.3</td>
<td align="center"><img src="docs/screenshots/quadra700.png" width="400" alt="Macintosh Quadra 700"><br><b>Macintosh Quadra 700</b> &mdash; Mac OS 7.5.3</td>
</tr>
<tr>
<td align="center"><img src="docs/screenshots/se30.png" width="400" alt="Macintosh SE/30"><br><b>Macintosh SE/30</b> &mdash; the Finder</td>
<td align="center"><img src="docs/screenshots/mvme147.png" width="400" alt="Motorola MVME147"><br><b>Motorola MVME147</b> &mdash; 147-Bug, FPU test passed</td>
</tr>
<tr>
<td align="center"><img src="docs/screenshots/mvme167.png" width="400" alt="Motorola MVME167"><br><b>Motorola MVME167</b> &mdash; 167Bug diagnostics</td>
<td align="center"><img src="docs/screenshots/hp340.png" width="400" alt="HP 9000/340"><br><b>HP 9000/340</b> &mdash; boot ROM</td>
</tr>
<tr>
<td align="center"><img src="docs/screenshots/sun3x-prom.png" width="400" alt="Sun 3/80 boot PROM"><br><b>Sun 3/80</b> &mdash; boot PROM 3.0.3 and SunOS 4.1.1 booting</td>
<td align="center"><img src="docs/screenshots/sun3x.png" width="400" alt="Sun 3/80"><br><b>Sun 3/80</b> &mdash; Debian (Linux) login and shell</td>
</tr>
<tr>
<td align="center"><img src="docs/screenshots/sun3x-sunview.png" width="400" alt="Sun 3/80 running SunView"><br><b>Sun 3/80</b> &mdash; SunOS 4.1.1, SunView</td>
<td align="center"><img src="docs/screenshots/sun3x-openwindows.png" width="400" alt="Sun 3/80 running OpenWindows 2.0"><br><b>Sun 3/80</b> &mdash; SunOS 4.1.1, OpenWindows 2.0</td>
</tr>
<tr>
<td align="center"><img src="docs/screenshots/dn3500.png" width="400" alt="Apollo DN3500"><br><b>Apollo DN3500</b> &mdash; Domain/OS 10.4 shell</td>
<td align="center"><img src="docs/screenshots/a2000.png" width="400" alt="Amiga 2000"><br><b>Amiga 2000</b> &mdash; Workbench 3.1 from an A2091 SCSI disk</td>
</tr>
</table>

<p align="center">.. of course it can play <b>Starstruck</b> by TBL (and yes, I did waste ~7MB of storage space for this)<br><br>
<img src="docs/screenshots/a4000t-starstruck.gif" alt="Starstruck by The Black Lotus running on the A4000T"></p>
