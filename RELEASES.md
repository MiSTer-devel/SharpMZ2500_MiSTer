# Release notes

Copy the newest `releases/SharpMZ2500_<date>.rbf` to `/media/fat/_Computer/` on the MiSTer SD card (setup, ROMs and
disks: [README](README.md#getting-started)). Newest first.

## 20261113

- Drives 1-2 also take raw `.hdm` images (640 KB: 80 tracks x 2 sides x 16 sectors x 256 bytes), such as MAME's Sharp
  Personal CP/M and COBOL disks, which MAME itself can't load. `tools/hdm2d88.py` converts them to D88 for other
  emulators.
- OSD: a line under **Boot mode** says that MZ-2000 disks (CP/M, TF-DOS) need MZ-2000 mode. They carry the same boot
  record as MZ-2500 disks, so in MZ-2500 mode the IPL shows their name and stops, as on the real machine; MZ-2500
  disks likewise stop at "IPL is loading" in MZ-2000 mode.
- Checked on hardware: Sharp CP/M from the raw `.hdm` boots to its VCCP screen, TF-DOS boots in MZ-2000 mode, and the
  14-title regression matches 20261104.

## 20261104 (first release)

- MZ-2500 and MZ-2520 models; 400- and 200-line modes (OSD **Lines**, applied at reset); MZ-2500, MZ-2000 and MZ-80B
  boot modes.
- Floppy: D88 disks in drives 1-2 with write-back (Ys III saves), the MB8876's rotation timing as in the reference
  emulator (the copy protection of Laydock, Macadam, Märchen Veil and Mugen II depends on it); sectors are fetched from
  the SD card while the disk turns, so loads take as long as on the real machine.
- Data recorder: MZT tapes in MZ-2500, MZ-2000 and MZ-80B modes at real speed. MAME `mz2000_snap` RAM images start
  at once (OSD **Load RAM image**).
- Video: text with kanji, PCG and 64 colours; 16-, 256- and 4096-colour graphics with scrolling, split screen and
  priority.
- YM2203 sound and beeper; RTC from the MiSTer clock; keyboard (Japanese positional or US symbols), mouse, joystick.
- Optional dictionary, phone and MZ-1R13 kanji ROMs in a longer `boot.rom` (`tools/make_bootrom.sh`).
- Framework: Template_MiSTer e901a9f (2026-11-03).

Test builds before this one were published in the development repository,
[alanswx/SharpMZ2500_MiSTer](https://github.com/alanswx/SharpMZ2500_MiSTer).
