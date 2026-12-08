# Logger definitions

Files for **RomRaider Logger**, to log your car over the OBD port with a J2534 cable (Tactrix OpenPort 2.0 or
similar). They cover every 2.0 and 1.6 SH-ECU ROM this repo supports (WRX and WRX S4, Levorg 2.0 and 1.6, Forester XT, Legacy /
Outback), the 2019–2022 Ascent, the 2020–2022 Legacy / Outback XT and the 2013–2015 Forester XT; the table below has the details. The RH850 ECU (2022+ WRX, 2023+ Ascent and Legacy / Outback XT) logs through SUBUDS, under its
own logger protocol, RH850 ([below](#rh850-ecu-subuds)).

## Which file do I use?

| Your car | Your ROM | Use |
|---|---|---|
| Any model except the 2019–2022 Ascent and Legacy / Outback XT and the 2013–2015 Forester XT | stock or tuned, no logging patch | `FA20DIT_Logger.xml` |
| Any model except the 2019–2022 Ascent and Legacy / Outback XT | with the [logging patch](../tools/logpatch/) | `FA20DIT_Logger_LogPatch.xml` |
| Ascent (2019–2022) | stock or tuned, no logging patch | `FA24_Early_Logger.xml` |
| Ascent (2019–2022) | with the logging patch | `FA24_Early_Logger_LogPatch.xml` |
| Forester XT (2013–2015, FA20 Early) | stock or tuned (there is no logging patch for it) | `FA20_Early_Logger.xml` for SSM and OBD; for everything else, `DIT_Logger_SUBUDS.xml`, protocol **SH725XX** ([below](#logging-without-the-patch-subuds)) |
| Legacy / Outback XT (2020–2022, FA24 Early) | any, **no patch needed** | `DIT_Logger_SUBUDS.xml`, protocol **SH725XX** ([below](#logging-without-the-patch-subuds)); `FA24_Early_Logger.xml` for its OBD parameters. This ECU has no SSM services, so the SSM parameters and the logging patch don't apply |
| A ROM marked "yes" in the [README's](../README.md#rom-lists) Logging patch column (256 SH-ECU ROMs: every 2.0 and 1.6 ROM and the twenty Ascents) | any, **no patch needed** | `DIT_Logger_SUBUDS.xml`, protocol **SH725XX**, with a RomRaider build that has the SUBUDS protocols ([below](#logging-without-the-patch-subuds)) |
| RH850 ECU: 2022+ WRX, 2023+ Ascent and Legacy / Outback XT | any | `DIT_Logger_SUBUDS.xml` with the SUBUDS build, protocol **RH850** ([below](#rh850-ecu-subuds)) |

The `..._LogPatch_only.xml` files hold only the extra logging-patch parameters, if you want to add them to a logger
file of your own.

In RomRaider, load the file under Settings → Logger Definition Location, and pick the protocol (SSM, OBD, or for SUBUDS
SH725XX or RH850) under Settings → Logger Protocol. RomRaider logs one protocol at a time.

## What you can log

### On a stock ROM (SSM and OBD)

* **SSM** (the default): 46 parameters. Besides the basics (rpm, load, boost, timing, temperatures, A/F), these
  include DAM, the A/F sensor reading, injector pulse width, fan, purge and alternator duty, EGR valve position and the
  cam-timing solenoid currents.
* **DTC tab**: 157 trouble codes, each shown as pending (failed this drive) or stored. The other 74 codes in the 2.0
  and 1.6 code lists can't be read over SSM on a stock ROM; the logging patch adds them (231 in all), and SUBUDS reads
  every code without a patch (below).
* **OBD**: 32 standard OBD-II parameters. This is the only stock way to see **actual fuel rail pressure**, and it also
  gives the commanded A/F and oil temperature. OBD updates more slowly than SSM.

What a stock ROM can't give you over SSM or OBD: feedback and fine knock correction, target boost, target torque,
combustion mode and target rail pressure. For those, use either the logging patch or SUBUDS.

### With the logging patch

The [logging patch](../tools/logpatch/) is a small edit to your ROM (stock or tuned) that makes those hidden values
readable over normal SSM. It adds 24 parameters:

* **Torque:** target torque, throttle torque request
* **Timing and knock:** base timing, feedback knock correction, fine learning knock correction, knock correction
  advance, total knock correction
* **Fuel:** combustion mode, actual and target rail pressure, closed-loop target, A/F correction and learning,
  injector pulse width
* **Boost:** target boost, boost pressure, wastegate duty and its feedback
* **Throttle and cams:** throttle-model values, throttle target, intake and exhaust cam targets

Nothing else in the ROM changes, and the patch fixes the checksum for you.

### 2013–2015 Forester XT

This older ECU answers the same SSM requests, so `FA20_Early_Logger.xml` has the same 46 SSM parameters. The
differences:

* **Trouble codes** are this ECU's own: 144 over SSM. Read Codes over SUBUDS shows every code (below).
* **OBD**: 30 parameters. This ECU doesn't report intake air temperature or fuel rail pressure over OBD; SSM has the
  first, SUBUDS both.
* **No logging patch.** Use SUBUDS instead: it gives the same 24 extra values on a stock ROM.

### Ascent differences

The Ascent's ECU works the same way, so most of the above carries over. The differences:

* **Wastegate duty is left out** of the stock file. The Ascent has an electric wastegate, and that slot shows a WRX
  value nothing in the Ascent uses.
* **Trouble codes** are the Ascent's own: most match the WRX, a handful are different or Ascent-only.
* **Logging patch:** the two WRX wastegate parameters (wastegate duty at full resolution and its feedback) are dropped. Target boost and boost pressure are the
  Ascent's own, and eight parameters are added for the electric wastegate:

  | ID | Parameter | Unit |
  |---|---|---|
  | L25 | Wastegate motor duty (positive opens, negative closes) | % |
  | L26 | Wastegate position | % open |
  | L27 | Wastegate position command | % open |
  | E5 | Boost error (target minus actual; positive = under target) | psi, kPa |
  | L29 | Target boost from the table, before temperature and altitude corrections | psi, kPa |
  | L30 | Wastegate control mode (0 open at low rpm, 1 feed-forward only, 2 closed loop, 3 closed, 4 engine off, 5 fixed position, 6 sweep) | mode |
  | L31 | Wastegate position sensor voltage | V |
  | L32 | Wastegate feed-forward position | % open |

  0 % open means the wastegate is shut on its seat. Where 100 % falls is my best estimate, so the raw value is
  offered too.

### Parameter IDs

Parameters use RomRaider's standard Logger IDs wherever the value has a standard equivalent: Engine Speed is P8,
Coolant Temperature P2, Mass Airflow P12, Feedback Knock Correction E10, Target Boost E6, and so on. That lets
RomRaider's editor show live values on table axes and its Dyno and MAF tabs find what they need. Values with no
standard equivalent keep their own IDs (J, L and O on the 2.0, 1.6 and Ascent files, D on the RH850 part of the SUBUDS
file). Logger profiles saved before 2026-12-02 select parameters by the old IDs, so re-pick those parameters once.

The RomRaider definitions tag their axes with these IDs (RPM with Engine Speed, coolant axes with Coolant Temperature,
and so on). Open the ROM in RomRaider's editor, tick **Overlay Log**, and start logging: each open table marks the
breakpoint the engine is at. Pick the same unit in the logger as the table shows (the first unit is the default on
both).

## Logging without the patch (SUBUDS)

**SUBUDS** is a new logger protocol I added to RomRaider. It reads values straight from the ECU's memory, so a
**stock ROM** gives you everything the logging patch adds, with no reflash. It only uses diagnostic requests the ECU
allows without any unlock, and it only reads: it changes nothing in the ROM or in how the engine runs.

**You need:**

* A RomRaider build with SUBUDS. Stock RomRaider doesn't have it yet; Windows and Linux test builds are on my
  [RomRaider fork's subuds-protocols-3 release](https://github.com/Jengacat/RomRaider/releases/tag/subuds-protocols-3)
  (source: the [`subuds-pr` branch](https://github.com/Jengacat/RomRaider/tree/subuds-pr)). Earlier test builds
  can't use this file: they only know a protocol called SUBUDS, which the file no longer has.
* `DIT_Logger_SUBUDS.xml` from this folder: one file for the 256 SH-ECU ROMs that also have a logging-patch spec (every 2.0
  and 1.6 ROM and the twenty Ascents), the sixteen 2020–2022 Legacy / Outback XT ROMs, the 20 ROMs of the 2013–2015
  Forester XT and all 35 RH850 ROMs.
  The release has a copy too; this folder always has the latest.
* The same J2534 cable as for SSM.

**To use it:** load the file, choose the logger protocol for your ECU, and connect. The file has one SUBUDS protocol
per ECU family, each with its own parameters, so they don't mix:

* **SH725XX**: 2.0 and 1.6 cars get the 46 stock parameters plus the 24 logging-patch ones (70); the Ascent and the
  2020–2022 Legacy / Outback XT get the Ascent's 45 stock parameters plus its 30 logging-patch ones (75); the 2013–2015 Forester XT gets the 46 stock parameters plus
  the same 24 extra values (70). Its closed-loop A/F correction is stored differently on that ECU, so it has its own
  parameter, **A/F Correction (Closed Loop) (SH7059)**, in the same unit;
* **RH850**: the 2022+ WRX and 2023+ Ascent and Legacy / Outback XT, 97 parameters ([below](#rh850-ecu-subuds)).

RomRaider identifies your ECU first and shows only the parameters that exist on it.

The names and units match the other files, so a log from SUBUDS reads the same as one from SSM.

The memory location of each value differs from ROM to ROM. I checked every one in an emulator running each ROM's
own code: it had to return the same value the ECU's normal SSM read does, on all 276 SH ROMs that have SSM. The Legacy / Outback
XT has none: there each address was matched to the Ascent's through the two builds' code, and the emulator checked
that each value reads back from it. If your ECU isn't one of
the supported calibrations, it still connects, but no parameters show up; nothing is guessed.

### Trouble codes and learned values over SUBUDS (2.0, 1.6, Ascent, Legacy / Outback XT and 2013–2015 Forester XT)

These are in the subuds-protocols-3 test build (protocol SH725XX). Not tried on a car yet.

* **Read Codes** (Tools menu, as usual) asks the ECU for its trouble codes with one standard UDS request. It works on a
  stock ROM and shows every code the ECU has set, as pending or stored. The file lists 253 codes, every code in the
  2.0, 1.6, Ascent, Legacy / Outback XT and 2013–2015 Forester XT code lists, so one list fits every ROM; a code your ROM doesn't have just never shows.
* **Learning Table Values** (Tools menu) reads the learned values straight from the ECU's memory:
  * fine learning knock correction, the whole table: 35 cells, 7 rpm bands x 5 load bands, in degrees;
  * A/F learning, the whole table: 10 cells, 2 rpm ranges x 5 load ranges, in %;
  * DAM, and the four learned cam rest positions (intake and exhaust, both banks), in degrees.

  Open your ROM in RomRaider's editor first and the rows and columns show its own rpm and load ranges (those settings
  are in the ROM, which the ECU only lets UDS read with security access); otherwise they're numbered. On the
  2013–2015 Forester XT the ranges are fixed in the ECU software rather than set in the ROM, so this file lists them
  and RomRaider builds with the newest SUBUDS changes show them without an open ROM (older builds number them). Where each ROM keeps these values was checked by running each of the 292 ROMs' own code. The 2021–2022 Ascent (LT8H…, LT8J…)
  and the Legacy / Outback XT show everything but the cam positions.

For the standard OBD-II parameters, use the regular files.

## RH850 ECU (SUBUDS)

The 2022+ WRX and the 2023+ Ascent and Legacy / Outback XT use a newer ECU (Renesas RH850) with no SSM logging on CAN,
so the SSM files above don't apply to them. They log through SUBUDS, with the same `DIT_Logger_SUBUDS.xml`:

1. Load the file and choose **RH850** as the logger protocol. This ECU takes the SUBUDS requests only on CAN ID
   0x7A2 (0x7E0 answers OBD services only); the RH850 protocol's module (ECU, ticked by itself) talks on 0x7A2.
2. Connect. RomRaider identifies the ECU by its ID (UDS identifier F182) and shows the 97 parameters with that ECU's
   own addresses. All 35 supported RH850 ROMs are covered.

**Learning Table Values** (Tools menu) works on this ECU too: fine learning knock correction (4 rpm bands x 5 load
bands), A/F learning (2 x 5), DAM and the four learned cam positions, at each ROM's own addresses (checked by running
all 35 ROMs' own code). Open your ROM in RomRaider's editor first to see its rpm and load ranges on the rows and
columns.

The 97 parameters are the values the ECU itself publishes as UDS data identifiers (mode 22): feedback and fine-learning
knock correction, DAM, target boost, wastegate duty and position, wideband lambda, manifold and barometric pressure,
the cam advances and targets with the OCV duties and currents, throttle and pedal channels, ignition timing, the knock
gates, the clutch, brake and cruise switches, and the OBD values. SUBUDS reads each one where the ECU keeps it in RAM, so it logs the same raw value the
identifier returns, many at a time. The addresses come from each ROM's own identifier table, not from another ROM.
Identifiers that return a snapshot or history copy instead of a live value are left out.

**Not tested on a car yet**, and one thing is open: whether the car passes CAN ID 0x7A2 through the OBD port to the
ECU. If it doesn't, the ECU won't answer and nothing will log. Please open an issue with your calibration ID and the
result either way.

The trouble codes and the standard OBD-II parameters still come from RomRaider's OBD protocol.

## Status and feedback

None of these files has been run on a car yet. Every file is loaded with RomRaider's own code and every conversion
is checked, but real-world confirmation is still needed. If a value sits at a constant or reads nonsense, please
[report it](../../../issues/new?template=bug_report.yml), with your car, ROM and file. On a patched ROM, first check
that the L parameters move. If you try SUBUDS, please [let me know](../../../issues/new/choose) how it went.

Long-term fuel trim is 0.39 % per count. Older logger files elsewhere show double the real value.
