# EcuFlash definitions

EcuFlash shows each table in one unit, so the definitions come in two sets with the same tables:

| Folder | Base file | Units |
|---|---|---|
| `Imperial/` | `FA20DIT_BASE_EcuFlash.xml` (plus `FA24_Early_BASE_EcuFlash.xml` for the Ascent / Legacy XT), `FB16DIT_BASE_EcuFlash.xml` (Levorg 1.6), `FA24DIT_BASE_EcuFlash.xml` (RH850 ECU: 2022+ WRX, 2023+ Ascent and Legacy / Outback XT), `FA20_Early_BASE_EcuFlash.xml` (2013–2015 Forester XT) | psi (gauge for boost), psia, °F, ft-lb, mph |
| `Metric/` | `FA20DIT_BASE_METRIC_EcuFlash.xml` (plus `FA24_Early_BASE_METRIC_EcuFlash.xml`), `FB16DIT_BASE_METRIC_EcuFlash.xml` (Levorg 1.6), `FA24DIT_BASE_METRIC_EcuFlash.xml` (RH850 ECU), `FA20_Early_BASE_METRIC_EcuFlash.xml` (2013–2015 Forester XT) | kPa (absolute for boost and manifold pressure), MPa (rail pressure), °C, Nm, km/h |

**Ascent and Legacy / Outback XT (FA24 Early):** their ROM files (`FA24_Early_LT8…`, `FA24_Early_LG7…`) include
`FA24_Early_BASE_EcuFlash.xml`, which includes `FA20DIT_BASE_EcuFlash.xml`: install both base files. EcuFlash and
FastECU both handle this.

**2013–2015 Forester XT (FA20 Early):** their ROM files (`FA20_Early_AF…`, `FA20_Early_LF…`) include
`FA20_Early_BASE_EcuFlash.xml` only. They use EcuFlash's built-in SH7059 (1536 KB) memory model, with no flash method
and no checksum module: EcuFlash opens, edits and saves these ROMs but doesn't correct the checksum, so run the
checksum tool on every edited ROM before flashing.

**FastECU** reads these EcuFlash files too, and shows the same values as EcuFlash. On the 2019+ (2.5 MB) ROMs the flash method is
FastECU's 2.5 MB protocol (`sub_ecu_hitachi_sh72544r_can_2_5mb`), so FastECU picks it and corrects the checksum on
save (0.1.0-beta.7 or later); EcuFlash shows that name under ROM Info and otherwise works as before.

Units both systems use (g/rev, RPM, %, AFR, degrees, g/s) are the same in both. **Install one set only:** the ROM
files in both have the same IDs, and EcuFlash would load whichever it finds first.

In each set a base file defines every table once (one base for the 2.0 ROMs, one for the Levorg 1.6 ROMs, one for the
RH850 ECU, and `FA24_Early_BASE` adding the Ascent's differences to the 2.0 base); each ROM has a small file named by
calibration ID (`FA20DIT_<calibration ID>_EcuFlash.xml`, `FB16DIT_…`, `FA24_Early_…` or `FA24DIT_…`) that gives that
ROM's addresses and whatever differs. EcuFlash picks the ROM
file by the ID inside your ROM, and the ROM file pulls in the base.

**Install:** from the folder you chose, copy the base file for your engine **and** the file(s) for your ROM(s) into the same folder
under your EcuFlash metadata folder (for example `rommetadata\subaru\FA20DIT\`), then restart EcuFlash. Copying the
whole folder is fine too. Without the base file, the ROM files don't load. To switch sets later, delete the old files
first.

**Using it:**
- Table folders are numbered in tuning order (`01.02 Fueling - …`).
- User level, under the options (gear icon) → User Level: **Beginner** shows the core tables (fueling, timing,
  boost, requested torque, rev limits, throttle maps), **Intermediate** and **Advanced** add more, and **Developer**
  shows everything, including the debug-level tables. Tables above your level are greyed out.
- **DTCs:** folder `11.03 Diagnostics & Switches - DTC Switches`, in code order. Every code has two tables next to
  each other: `(P0420) Catalyst System Efficiency Below Threshold (Bank 1)` (enabled or disabled) and the same name
  with `[Fail-Safe]` (whether a failed test of this code triggers fail-safe). EcuFlash can't show both in one table,
  as RomRaider does, because the two bits are in different parts of the ROM. The value shows the state and,
  in brackets, the whole byte the code shares with up to seven others, e.g. `enabled [41]`. **To flip a code, select
  the value and press Increment ( `]` ) once.** Don't use Decrement: from "enabled" it steps to a different byte and
  would change another code. If a table shows `(no match)`, too many of the other codes in its byte have been changed
  for the list to cover; use the 103-byte mask table in the same folder instead (each row lists the code on each bit;
  bit values 1, 2, 4 … 128).
- **Calibration switches:** folder `11.02 Diagnostics & Switches - Calibration Switches` (EGR Enable, the
  transmission coding and the rest). Each shows **on** or **off**; to flip one, select the value and press
  Increment ( `]` ). Most switches have their byte to themselves. Where a byte holds several (EGR Enable, for
  example), the value also shows the whole byte in brackets, `on [20]`, and the DTC rule applies: Increment once,
  no Decrement. The byte's other bits belong to other functions and are left as the ROM has them.
- **Checksum:** EcuFlash corrects the checksum when you save a 2015–2018 (2 MB) ROM. It can't for the 2019+ (2.5 MB)
  ROMs or the 2013–2015 Forester XT ROMs: fix those with the checksum tool (the 2.5 MB ROMs can also be edited in
  FastECU, which corrects it). Either way, run `verify` on the file you're about to
  flash (see the main README).

Writing to the ECU with EcuFlash has not been tested on this ECU yet.

## RH850 ECU (FA24DIT files): for FastECU only

`FA24DIT_BASE_EcuFlash.xml` (Metric: `FA24DIT_BASE_METRIC_EcuFlash.xml`) plus `FA24DIT_<calibration ID>_EcuFlash.xml`
for each supported RH850 ROM: 2022+ WRX, 2023+ Ascent and Legacy / Outback XT (the lists are in the main README).

**These files are for FastECU only.** FastECU opens the full 4032 KB image with them (set its EcuFlash definitions
folder to `Imperial/` or `Metric/`), and from 0.1.0-beta.7 it also corrects the checksum
on save ([miikasyvanen/FastECU#166](https://github.com/miikasyvanen/FastECU/pull/166)). EcuFlash itself can't open
these ROMs: it only opens a ROM through one of its built-in memory models, and none is the size of these images (the
full image gives "Unknown ROM Image"). Edit them in FastECU or RomRaider. DTCs show one table per code (enabled or
disabled). See the [2022+ WRX guide](../../docs/WRX_2022plus.md).
