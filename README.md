# subaru-dit-defs

RomRaider and EcuFlash definitions, logging tools and a tuning guide for Subaru's Direct-Injected Turbocharged engine ECUs, covering the FA20DIT, FB16DIT and FA24DIT engine platforms. The Japanese-market 1.8 DIT (CB18) has RomRaider definitions and an experimental logger. The list of supported ROMs is below.

The definitions were built from scratch from my own analysis of stock ROMs. No existing community definition was
used as a source, so table names, scalings and descriptions are my own. Every table in every ROM's definition is
placed from that ROM's own code. Every table also carries
a plain-English summary and a description of what the ECU does with it.

Across the supported ROMs, each definition averages roughly **1,920 entries**: about 1,310 maps and curves and
about 610 single values and switches. On top of that, each has a table for every trouble code (about 220 to 310,
depending on the ECU), with its enable and fail-safe settings. The exact count for
each ROM is in the [ROM lists](#rom-lists). The 2013–2015 Forester XT definitions (an older ECU, first release) are
smaller so far: about 660–770 entries each. The CB18 definitions (1.8 DIT, first release) have about 2,000 entries each,
plus 356 trouble codes.

> **Status: beta.** Read the [known issues](#known-issues) before you use them, and always keep a stock read of the
> ECU.

## Downloads

Download the zip for the tool you use from the [releases](../../releases), or Universal for everything. Each has a
folder per ECU family, plus a `START_HERE.md` with the steps:

| Zip | Contents |
|---|---|
| `subaru-dit-defs_<version>_EcuFlash-Imperial.zip` | EcuFlash / FastECU definitions, imperial units |
| `subaru-dit-defs_<version>_EcuFlash-Metric.zip` | EcuFlash / FastECU definitions, metric units |
| `subaru-dit-defs_<version>_RomRaider.zip` | RomRaider definitions with their checksum plug-ins |
| `subaru-dit-defs_<version>_Logging.zip` | RomRaider logger definitions: SUBUDS (every ECU, stock ROM; the CB18's is separate and experimental) and the stock SSM files |
| `subaru-dit-defs_<version>_Universal.zip` | All of the above in this repository's layout, with the READMEs, tuning guide and CAN extras |

| Folder | Cars |
|---|---|
| `FA20DIT/` | 2014–2021 WRX and WRX S4, 2015–2018 Forester XT and tS, 2015–2017 Legacy and Outback, Levorg 2.0, and the 2019–2022 Ascent and Legacy / Outback XT (SH72544R ECU) |
| `FB16DIT/` | 2014–2020 Levorg 1.6 |
| `FA24DIT/` | 2022+ WRX, 2023+ Ascent and Legacy / Outback XT (RH850 ECU) |
| `FA20_Early/` | 2013–2015 Forester XT (1.5 MB SH7059 ECU; calibration IDs AF5…, AF6A…, LF61…, LF6A…, LF7B…) |
| `CB18DIT/` | Japanese-market cars with the 1.8 DIT (CB18), 2020 and later (MPC5746R ECU; calibration IDs ADEI…, ADEJ…, ADEK…). RomRaider and logger only |

The zips are as of their release; this repository always has the newest files (the [changelog](CHANGELOG.md) lists
what changed).

## Quick start

Check that your ROM is supported first: find its calibration ID in the [ROM lists](#rom-lists) below. [What's
included](#whats-included) describes every folder.

### Editing with RomRaider
1. Use **[RomRaider 1.1.1](https://github.com/RomRaider/RomRaider/releases)** (or later). The definitions need it:
   RomRaider 1.0.0 and 1.1.0 can't open the ROMs with them. 1.1.1 is fully supported: I've tested opening, editing and
   saving 2 MB, 2.5 MB and RH850 (2022+) ROMs in it, DTC tables included, and it corrects the checksum on save.
   Keep the `checksum/` folder next to the XML files, since that's where RomRaider loads the checksum module from.
   Add `definitions/romraider/FA20DIT_RomRaider.xml` in RomRaider's Definition Manager (for a Levorg 1.6,
   `FB16DIT_RomRaider.xml`; for a 2022+ WRX or a 2023+ Ascent / Legacy / Outback XT, `FA24DIT_RomRaider.xml`, see the [2022+ WRX guide](docs/WRX_2022plus.md); for a
   2013–2015 Forester XT, `FA20_Early_RomRaider.xml`; for a Japanese-market 1.8 DIT, `CB18DIT_RomRaider.xml`; the
   Ascent and Legacy XT (FA24 Early) are in the FA20DIT file; having several installed is fine).
2. Open your ROM. Tables are grouped by purpose (Fueling, Ignition Timing, Boost Control, …) in tuning order.
3. Set the user level (Settings → User Level) to match what you want to see: **Beginner** and **Intermediate** cover
   normal tuning; **Debug** shows tables your ROM's own calibration switches off, tables of unused code paths, and
   tables only the other transmission uses. Also
   untick "List tables that are above my userlevel" if you want higher-level tables hidden rather than greyed out.

**Trouble codes (DTCs)** are in Diagnostics & Switches → DTC Switches, one table per code, in code order. Each has
two cells: **Enabled** (1 = the code can set and report, 0 = it never sets) and **Fail-Safe** (1 = a failed test of
this code raises the ECU's fail-safe request; what that request limits isn't decoded yet). They work in RomRaider
1.1.1: changing a cell and saving changes exactly that code's bit (RomRaider versions before 1.0.0 would change the
wrong one).

### Editing with EcuFlash or FastECU
Neither covers the 1.8 DIT (CB18): edit those ROMs in RomRaider.

Both read the EcuFlash-format files in `definitions/ecuflash/`. Pick a unit system: `Imperial/` (psi, °F, ft-lb, mph)
or `Metric/` (kPa / MPa, °C, Nm, km/h). You need that folder's base file (`FA20DIT_BASE_EcuFlash.xml`, or
`FA20DIT_BASE_METRIC_EcuFlash.xml`; for a Levorg 1.6, `FB16DIT_BASE_EcuFlash.xml` or `FB16DIT_BASE_METRIC_EcuFlash.xml`;
for an Ascent or Legacy XT, the FA20DIT base **and** `FA24_Early_BASE_EcuFlash.xml` or
`FA24_Early_BASE_METRIC_EcuFlash.xml`) and the file for your ROM, in one folder. The base file is required: it holds
the table definitions, and the ROM file only its addresses. Install only one of the two sets: both use the same ROM
IDs. Table folders are numbered in tuning order (`01.02 Fueling - …`). For a 2022+ WRX or a 2023+ Ascent / Legacy /
Outback XT, see the [2022+ WRX guide](docs/WRX_2022plus.md).

- **EcuFlash:** put the files in a folder under your EcuFlash metadata folder (for example
  `rommetadata/subaru/FA20DIT/`) and restart EcuFlash. Its user level (options, gear icon → User Level) works like
  RomRaider's: Beginner shows the core tables and Developer shows everything; tables above your level are greyed out.
  EcuFlash corrects the checksum on save for 2015–2018 (2 MB) ROMs only. On the 2019+ (2.5 MB) ROMs, ROM Info shows
  FastECU's protocol name as the flash method; that is for FastECU and doesn't affect editing in EcuFlash.
- **FastECU:** in Edit → Settings, under "EcuFlash Definition Files Directory", choose the folder with the files
  (subfolders are searched too) and make sure EcuFlash definitions are enabled. Open your ROM and FastECU finds its
  definition by calibration ID, which also selects the right protocol. FastECU has no user levels, so every table is
  listed. On save it corrects the checksum of both 2015–2018 (2 MB) and 2019+ (2.5 MB) ROMs, Ascent and Legacy XT
  included. Tested with FastECU 0.1.0-beta.7; older FastECU releases don't correct the 2.5 MB checksum, so use the [checksum tool](tools/README.md#checksum) with those.

Each DTC has two tables next to each other, in code order: the code itself (enabled or not) and `[Fail-Safe]`
(whether it triggers fail-safe). The calibration switches (folder 11.02, EGR Enable and the like) show as on/off. The
value in brackets is the whole byte, which the switch shares with others.

- **EcuFlash:** to flip one, select its value and press **Increment ( `]` ) once**; don't use Decrement.
- **FastECU:** each one is a drop-down. Pick the entry just above or below the current one with the other word (for
  example `yes [0F]` → `no [0E]`), so that only this switch's bit changes.

The [EcuFlash README](definitions/ecuflash/README.md) explains why.

### Logging

Use **[RomRaider 1.2.0](https://github.com/RomRaider/RomRaider/releases)** or later and the files in `logger/`.

**SUBUDS** is the way to log these cars. It's a RomRaider logger protocol (in RomRaider since 1.2.0) that reads values
straight from the ECU's RAM over CAN, using diagnostic services the ECU allows without a security unlock, so it works
on a stock or tuned ROM with no reflash. One logger file, `logger/DIT_Logger_SUBUDS.xml`, covers every ROM in the
[ROM lists](#rom-lists), with one logger protocol per ECU:

- **SH725XX**: the 2.0 and 1.6, the 2019–2022 Ascent and Legacy / Outback XT, and the 2013–2015 Forester XT. On the
  2.0 and 1.6 that's 70 parameters: the 46 stock SSM ones plus target and throttle torque, base timing, FBKC / FLKC /
  KCA / total knock correction, combustion mode, rail pressure actual and target, target boost, boost pressure,
  wastegate duty and feedback, closed-loop target, A/F correction and learning, throttle-model values, the throttle
  target, cam targets and injector pulse. The Ascent and Legacy / Outback XT get 75, with the electric wastegate's
  values in place of the WRX wastegate pair.
- **RH850**: the 2022+ WRX and 2023+ Ascent and Legacy / Outback XT (below).

SUBUDS also reads every pending and stored trouble code (Read Codes) and the learned values (Learning Table Values:
fine knock learning, A/F learning and the learned cam rest positions). If you try it, please
[open an issue](../../issues/new/choose) with how it went. Details: [logger README](logger/README.md#logging-with-subuds).

The stock files work over SSM and OBD with any RomRaider: `logger/FA20DIT_Logger.xml` (every 2.0 and 1.6 ROM; I
checked each ROM's own SSM parameter table against it) has 46 SSM parameters and shows 233 trouble codes in the DTC
tab; switch the logger protocol to OBD for 32 standard OBD-II parameters, including actual fuel rail pressure. The
**Ascent** has its own, `logger/FA24_Early_Logger.xml`: its SSM table has the same layout, so the stock parameters
carry over, except wastegate duty (the Ascent drives an electric wastegate, and that slot shows a value nothing uses),
and its DTC tab lists the Ascent's own codes. The **Legacy / Outback XT (FA24 Early)** ECU has no SSM services at all,
so only the OBD parameters of that file apply there. On a stock SSM table the most useful values (feedback knock
correction, target boost, target torque, combustion mode, the rail-pressure target) can't be read; SUBUDS has them.

The SSM files above don't cover the **RH850 ECU** (2022+ WRX, 2023+ Ascent and Legacy / Outback XT): it has no SSM
logging over CAN. It logs through SUBUDS, with the same `DIT_Logger_SUBUDS.xml` and the logger
protocol **RH850**: up to 124 parameters, at each ROM's own addresses, on all 48 supported RH850 ROMs. 97 are the
values the ECU itself publishes as UDS data identifiers (knock corrections, DAM, target boost, wastegate, wideband
lambda, cams and OCVs, throttle and pedal, switches and more); the other 27 are working values a tune is checked with
(base timing, combustion mode, boost error, lambda targets, target torque and more). RomRaider's OBD protocol still logs the standard OBD-II parameters.
Not tested on a car yet; see [the logger guide](logger/README.md#rh850-ecu-subuds).

The **1.8 DIT (CB18)** has its own SUBUDS file, `logger/CB18_Logger_SUBUDS_Experimental.xml`, with up to 130 parameters,
trouble codes and learned values on all 25 supported CB18 ROMs. **It is experimental:** every value was read from the
ROMs, and none has been checked on a car. See [the logger guide](logger/README.md#cb18-18-dit-experimental).

The **logging patch** (an edit to the ROM's SSM table that added the extra parameters) is retired: SUBUDS logs the same
values and more without changing the ROM. A ROM you patched earlier runs as before, and SUBUDS and the stock files log
it like any other ROM; the patch's tool, specs and logger files are in [v0.9.5.1-beta](../../releases/tag/v0.9.5.1-beta) if you still need them.

## What's included

| Folder | Contents |
|---|---|
| `definitions/romraider/` | `FA20DIT_RomRaider.xml`: one file covering every supported 2.0 ROM and the Ascent / Legacy XT (FA24 Early). `FB16DIT_RomRaider.xml`: the same for the Levorg 1.6. `FA24DIT_RomRaider.xml`: the 2022+ WRX and the 2023+ Ascent and Legacy / Outback XT (RH850 ECU). `FA20_Early_RomRaider.xml`: the 2013–2015 Forester XT (SH7059 ECU). `CB18DIT_RomRaider.xml`: the Japanese-market 1.8 DIT (CB18; RomRaider's own checksum code, no plug-in). Each corrects the checksum when you save, with the `checksum/` folder next to it (RomRaider 1.1.1 or later). |
| `definitions/ecuflash/Imperial/`, `definitions/ecuflash/Metric/` | The same EcuFlash definitions in two unit systems (EcuFlash can't switch units itself). Each folder has a base file per engine (every table) plus one small file per ROM; install one of the two. The Ascent / Legacy XT files are `FA24_Early_*`, on top of the FA20DIT base. The RH850 files (`FA24DIT_*`: 2022+ WRX, 2023+ Ascent and Legacy / Outback XT) are for FastECU only: EcuFlash can't open those ROMs. The 2013–2015 Forester XT files are `FA20_Early_*`, with their own base. |
| `logger/` | `DIT_Logger_SUBUDS.xml`: SUBUDS logging for every ROM in the lists (RomRaider 1.2.0 or later; protocols SH725XX and RH850), with trouble codes and learned values. `FA20DIT_Logger.xml` (stock SSM and OBD parameters, trouble codes; also for the Levorg 1.6), `FA24_Early_Logger.xml` (the same for the 2019–2022 Ascent; the Legacy / Outback XT has no SSM) and `FA20_Early_Logger.xml` (the 2013–2015 Forester XT). `CB18_Logger_SUBUDS_Experimental.xml`: SUBUDS for the 1.8 DIT (CB18), experimental and not tested on a car. |
| `tools/checksum.py`, `tools/checksum.ps1` | Check and fix the ROM checksum of 1.5 MB (2013–2015 Forester XT), 2 MB, 2.5 MB and RH850 (4032 KB: 2022+ WRX, 2023+ Ascent and Legacy / Outback XT) ROMs (Python, or PowerShell for Windows). Needed for 2019+ and 2013–2015 Forester XT ROMs edited in EcuFlash; `verify` checks any file before you flash it ([how to use](tools/README.md#checksum)). |
| `docs/guide/` | [The tuning guide](docs/guide/README.md): workflows, how the logic works, appendices and a table reference. |
| `extras/can/` | The CAN dictionary: every frame the ECU receives and sends, for 100 of the 2.0 and 1.6 ROMs (`FA20DIT_CAN_RAM.csv` lists them), with a DBC for CAN tools and each signal's RAM address per ROM. `FA24_Early_CAN.*`: a first pass for the Ascent, which uses different frame IDs. `FA24DIT_CAN.dbc`: the 2022+ WRX (read from the WRX; not checked on the RH850 Ascent and Legacy / Outback XT). |

## ROM lists

Open your model for its ROM list. Model years and markets are as the ROMs were supplied to me. For the ROMs I took
from Subaru's dealer software, model, year and market come from the package names; "(unconfirmed)" and "not
confirmed" mark the ones I could not check. Every ROM in these lists logs through SUBUDS ([Logging](#logging)).

★ marks the newest calibration Subaru released for that car (the one a dealer update installs). Unstarred ROMs
were later replaced by an update, or are builds that Subaru's update database doesn't cover (mostly JDM).

<details>
<summary><b>WRX and WRX S4</b>: 101 ROMs, 2014–2021</summary>

| Model | Model year | Transmission | Market | ROM (calibration ID) | Tables, scalars & switches | DTCs |
|---|---|---|---|---|---|---|
| WRX (early software) | 2015 | 6MT | Australia | **LV9N100F** | 1876 | 222 |
| WRX (early software) | 2015 | 6MT | Europe / General | **LV9N002I** | 1874 | 222 |
| WRX (early software) | 2015 | 6MT | Europe / General | **LV9N300F** | 1900 | 222 |
| WRX (early software) | 2015 | 6MT | Europe / General | **LV9N300I** | 1900 | 222 |
| WRX (early software) | 2015 | 6MT | Europe / General | **LV9N301F** | 1917 | 222 |
| WRX (early software) | 2015 | 6MT | Gulf (GCC) | **LV9N101I** | 1876 | 222 |
| WRX | 2015 | 6MT | Middle East | **LF75301P** | 1964 | 226 |
| WRX | 2015 | 6MT | USA | **LF75200S** | 1937 | 226 |
| WRX | 2015 | 6MT | USA | **LF75300S** | 1964 | 226 |
| WRX | 2015 | 6MT | USA | **LF75400S** | 1964 | 226 |
| WRX | 2015 | 6MT | USA | **LF75402S** | 1964 | 226 |
| WRX | 2015 | 6MT | USA | **LF75403S** | 1964 | 226 |
| WRX | 2015 | 6MT | USA | **LF75404S** ★ | 1964 | 226 |
| WRX | 2015 | 6MT | USA | **LV9H000D** | 1758 | 222 |
| WRX (early software) | 2015 | 6MT | not confirmed | **LV9N101F** | 1876 | 222 |
| WRX (early software) | 2015 | 6MT | not confirmed | **LV9N302F** ★ | 1917 | 222 |
| WRX (early software) | 2015 | 6MT | not confirmed | **LV9N302I** ★ | 1917 | 222 |
| WRX | 2015 | CVT | Canada | **LF75200T** | 1937 | 226 |
| WRX (early software) | 2015 | CVT | Europe / General | **LV9N001E** | 1874 | 222 |
| WRX (early software) | 2015 | CVT | Europe / General | **LV9N101G** | 1876 | 222 |
| WRX (early software) | 2015 | CVT | Europe / General | **LV9N101H** | 1876 | 222 |
| WRX (early software) | 2015 | CVT | Europe / General | **LV9N300E** | 1900 | 222 |
| WRX (early software) | 2015 | CVT | Europe / General | **LV9N300H** | 1900 | 222 |
| WRX (early software) | 2015 | CVT | Europe / General | **LV9N301E** | 1917 | 222 |
| WRX | 2015 | CVT | USA | **LF75300T** | 1964 | 226 |
| WRX | 2015 | CVT | USA | **LF75402T** | 1964 | 226 |
| WRX | 2015 | CVT | USA | **LF75403T** | 1964 | 226 |
| WRX | 2015 | CVT | USA | **LF75500T** ★ | 1964 | 226 |
| WRX (early software) | 2015 | CVT | USA | **LV9N101C** | 1876 | 222 |
| WRX | 2015–2016 (not stated) | CVT | not confirmed | **LF75300L** | 1964 | 226 |
| WRX (early software) | 2015 | CVT | not confirmed | **LV9N302E** ★ | 1917 | 222 |
| WRX (early software) | 2015 | CVT | not confirmed | **LV9N302G** ★ | 1917 | 222 |
| WRX (early software) | 2015 | CVT | not confirmed | **LV9N302H** ★ | 1917 | 222 |
| WRX (early software) | 2015 | not confirmed | not confirmed | **LV9N002E** | 1876 | 222 |
| WRX | 2016 | 6MT | Europe / General | **LF75300K** | 1964 | 226 |
| WRX | 2016 | 6MT | Europe / General | **LF75300M** | 1964 | 226 |
| WRX | 2016 | 6MT | Europe / General | **LF75400K** | 1964 | 226 |
| WRX | 2016 (supplied as 2014) | 6MT | Middle East | **LF75401P** ★ | 1964 | 226 |
| WRX | 2016 | 6MT | Singapore | **LF75301K** | 1964 | 226 |
| WRX | 2016 | 6MT | USA | **LF75402H** | 1964 | 226 |
| WRX | 2016 | 6MT | USA | **LF75404H** ★ | 1964 | 226 |
| WRX | 2016 | 6MT | not confirmed | **LF75300H** | 1964 | 226 |
| WRX | 2016 | 6MT | not confirmed | **LF75401K** ★ | 1964 | 226 |
| WRX | 2016 | 6MT | not confirmed | **LF75401M** ★ | 1964 | 226 |
| WRX | 2016 | CVT | Europe / General | **LF75300J** | 1964 | 226 |
| WRX | 2016 | CVT | Europe / General | **LF75301J** | 1964 | 226 |
| WRX | 2016 | CVT | Europe / General | **LF75301L** | 1964 | 226 |
| WRX | 2016 | CVT | Europe / General | **LF75400N** | 1964 | 226 |
| WRX | 2016 | CVT | USA | **LF75300G** | 1964 | 226 |
| WRX | 2016 | CVT | USA | **LF75401G** | 1964 | 226 |
| WRX | 2016 | CVT | USA | **LF75403G** | 1964 | 226 |
| WRX | 2016 | CVT | USA | **LF75500G** ★ | 1964 | 226 |
| WRX | 2016 | CVT | not confirmed | **LF75401J** ★ | 1964 | 226 |
| WRX | 2016 | CVT | not confirmed | **LF75401L** ★ | 1964 | 226 |
| WRX | 2016 | CVT | not confirmed | **LF75401N** ★ | 1964 | 226 |
| WRX | 2017 | 6MT | Europe / General | **LF79001R** | 1979 | 228 |
| WRX | 2017 | 6MT | Europe / General | **LF9C000R** | 2019 | 228 |
| WRX | 2017 | 6MT | USA | **LF79101P** | 1993 | 228 |
| WRX | 2017 | 6MT | USA | **LF79103P** ★ | 1993 | 228 |
| WRX | 2017 | 6MT | not confirmed | **LF79002P** | 1979 | 228 |
| WRX | 2017 | 6MT | not confirmed | **LF79100R** ★ | 1993 | 228 |
| WRX | 2017 | 6MT | not confirmed | **LF9C100M** ★ | 2019 | 228 |
| WRX | 2017 | 6MT | not confirmed | **LF9C100R** ★ | 2019 | 228 |
| WRX | 2017 | 6MT | not confirmed | **LF9C100X** ★ | 2019 | 228 |
| WRX | 2017 | 6MT (later revision) | not confirmed | **LF79100P** | 1993 | 228 |
| WRX | 2017 | CVT | Europe / General | **LF79002Q** | 1979 | 228 |
| WRX | 2017 | CVT | USA | **LF79002N** | 1979 | 228 |
| WRX | 2017 | CVT | USA | **LF79102N** | 1993 | 228 |
| WRX | 2017 | CVT | USA | **LF79110N** ★ | 1993 | 228 |
| WRX | 2017 | CVT | not confirmed | **LF79100N** | 1993 | 228 |
| WRX | 2017 | CVT | not confirmed | **LF79100Q** ★ | 1993 | 228 |
| WRX | 2018 | 6MT | USA | **LF9C001P** | 1979 | 228 |
| WRX | 2018 | 6MT | USA | **LF9C101P** | 2019 | 228 |
| WRX | 2018 | 6MT | USA | **LF9C102P** ★ | 2019 | 228 |
| WRX | 2018 | 6MT | not confirmed | **LF9C100P** | 2019 | 228 |
| WRX | 2018 | CVT | USA | **LF9C001N** | 2019 | 228 |
| WRX | 2018 | CVT | USA | **LF9C002N** | 2019 | 228 |
| WRX | 2018 | CVT | USA | **LF9C200N** ★ | 2019 | 228 |
| WRX | 2019 (2.5 MB ECU) | 6MT | USA | **LF9D010h** | 1931 | 229 |
| WRX | 2019 (2.5 MB ECU) | 6MT | USA | **LF9D012h** ★ | 1973 | 229 |
| WRX | 2019 (2.5 MB ECU) | CVT | USA | **LF9D010g** | 2041 | 229 |
| WRX | 2019 (2.5 MB ECU) | CVT | USA | **LF9D011g** | 2041 | 229 |
| WRX | 2019 (2.5 MB ECU) | CVT | USA | **LF9D030g** ★ | 2035 | 229 |
| WRX | 2020 (2.5 MB ECU) | 6MT | USA | **LF9G001T** | 2050 | 231 |
| WRX | 2020 (2.5 MB ECU) | 6MT | USA | **LF9G002T** | 2050 | 231 |
| WRX | 2020 (2.5 MB ECU) | 6MT | USA | **LF9G003T** | 2050 | 231 |
| WRX | 2020 (2.5 MB ECU) | 6MT | USA | **LF9G100T** ★ | 2050 | 231 |
| WRX | 2020 (2.5 MB ECU) | CVT | USA | **LF9G002S** ★ | 2050 | 231 |
| WRX | 2021 (2.5 MB ECU) | 6MT | USA | **LF9J001E** | 2056 | 231 |
| WRX | 2021 (2.5 MB ECU) | 6MT | USA | **LF9K000E** | 2056 | 231 |
| WRX | 2021 (2.5 MB ECU) | 6MT | USA | **LF9L000E** ★ | 2056 | 231 |
| WRX | 2021 (2.5 MB ECU) | CVT | USA | **LF9J000D** | 2050 | 231 |
| WRX | 2021 (2.5 MB ECU) | CVT | USA | **LF9K000D** ★ | 2050 | 231 |
| WRX S4 | 2015 | CVT | Japan | **LF75300F** | 1964 | 226 |
| WRX S4 (early software) | 2015 | CVT | Japan | **LV9N100B** | 1876 | 222 |
| WRX S4 | 2018 | CVT | Japan | **LF9C001K** | 1979 | 228 |
| WRX S4 (unconfirmed) | not confirmed | CVT | Japan (unconfirmed) | **LF79001M** | 1979 | 228 |
| WRX S4 (unconfirmed) | not confirmed | CVT | Japan (unconfirmed) | **LF79100M** | 1993 | 228 |
| WRX S4 (unconfirmed) | not confirmed | CVT | Japan (unconfirmed) | **LF79101L** | 1993 | 228 |
| WRX S4 (unconfirmed) | not confirmed | CVT | Japan (unconfirmed) | **LF79101M** | 1993 | 228 |
| WRX S4 (unconfirmed) | not confirmed | CVT | Japan (unconfirmed) | **LV9N301B** | 1917 | 222 |

</details>

<details>
<summary><b>WRX 2022+ (FA24DIT, RH850 ECU)</b>: 36 ROMs, 2022–2026 (first release, read the notes below)</summary>

| Model | Model year | Transmission | Market | ROM (calibration ID) | Tables, scalars & switches | DTCs |
|---|---|---|---|---|---|---|
| WRX | 2022 | 6MT | USA | **LHBHB10B** | 1590 | 254 |
| WRX | 2022 | 6MT | USA | LHBHD00B | 1590 | 254 |
| WRX | 2022 | 6MT | USA | LHBHE00B | 1590 | 254 |
| WRX | 2022 | CVT | USA | LHBH740C | 1590 | 254 |
| WRX | 2022–2023 | CVT | USA | LHBHC01C | 1590 | 254 |
| WRX | 2022 | CVT | USA | LHBHE00C | 1590 | 254 |
| WRX | 2022 | 6MT | Australia | LHBH900D | 1590 | 254 |
| WRX | 2022 | CVT | Australia | LHBHB00E | 1590 | 254 |
| WRX | 2023 | 6MT | USA | LHBKC30M | 1622 | 312 |
| WRX | 2023 | 6MT | USA | **LHBKC40M** | 1622 | 312 |
| WRX | 2023 | 6MT | USA | LHBKC50M | 1622 | 312 |
| WRX | 2023 | CVT | USA | LHBKC30N | 1622 | 312 |
| WRX | 2023 | 6MT | Australia | LHBKC40P | 1622 | 312 |
| WRX | 2024 | 6MT | USA | **LHBP400b** | 1626 | 312 |
| WRX | 2024 | CVT | USA | LHBP301c | 1626 | 312 |
| WRX | 2024 | 6MT | Australia | LHBP300d | 1626 | 312 |
| WRX | 2025 | 6MT | USA | LHBT120b | 1673 | 312 |
| WRX | 2025 | CVT | USA | LHBT120c | 1673 | 312 |
| WRX | 2025 | 6MT | Australia | LHBT110d | 1673 | 312 |
| WRX | 2026 | 6MT | USA | LHBT210U | 1673 | 312 |
| WRX | 2026 | CVT | USA | **LHBT210V** | 1673 | 312 |
| WRX | 2026 | 6MT | Australia | LHBT210W | 1673 | 312 |
| WRX | not confirmed | 6MT | not confirmed | LHBH720D | 1590 | 254 |
| WRX | not confirmed | 6MT | not confirmed | LHBKC20P | 1622 | 312 |
| WRX | not confirmed | 6MT | not confirmed | LHBT130h | 1673 | 312 |
| WRX | not confirmed | CVT | not confirmed | LHBH740A | 1590 | 254 |
| WRX | not confirmed | CVT | not confirmed | LHBH800A | 1590 | 254 |
| WRX | not confirmed | CVT | not confirmed | LHBHA00A | 1590 | 254 |
| WRX | not confirmed | CVT | not confirmed | LHBHB00A | 1590 | 254 |
| WRX | not confirmed | CVT | not confirmed | LHBKC20L | 1622 | 312 |
| WRX | not confirmed | CVT | not confirmed | LHBKC20R | 1622 | 312 |
| WRX | not confirmed | CVT | not confirmed | LHBP100a | 1626 | 312 |
| WRX | not confirmed | CVT | not confirmed | LHBP100e | 1626 | 312 |
| WRX | not confirmed | CVT | not confirmed | LHBT110a | 1673 | 312 |
| WRX | not confirmed | CVT | not confirmed | LHBT120a | 1673 | 312 |
| WRX | not confirmed | CVT | not confirmed | LHBT120g | 1673 | 312 |

Year and market come from the engine string in the ROM where it
has one, or from Subaru's bulletins; for the Australian ROMs, which have no engine string, from the label they were supplied
with. Where none of these says, they are "not confirmed". The model is WRX for all of them: those without an engine string share
most of their calibration with the WRX ROMs (60–85 %) and only about a third with the Legacy, Outback and Ascent ROMs
on this ECU. The transmission is read from each ROM's coding.

The 2022+ WRX has a new ECU generation: a Renesas RH850/E1M-S2 with new software, not a build of the SH software
the other definitions cover. 
Every tool works a little differently on this ECU, so read [2022+ WRX: what's different](docs/WRX_2022plus.md)
before you start.

This ECU has no SSM logging over CAN; it logs through SUBUDS (protocol RH850), see [Logging](#logging).

</details>

<details>
<summary><b>Forester XT and tS</b>: 32 ROMs, 2015–2018</summary>

| Model | Model year | Transmission | Market | ROM (calibration ID) | Tables, scalars & switches | DTCs |
|---|---|---|---|---|---|---|
| Forester XT (early software; briefly also the WRX CVT) — *outdated* | early 2015 | CVT | USA | **LV9N000C** | 1876 | 222 |
| Forester XT | 2016 (supplied as 2017) | CVT | Australia | **LF78002H** ★ | 1935 | 227 |
| Forester XT | 2016 | CVT | Europe / General | **LF78000D** | 1930 | 227 |
| Forester XT | 2016 | CVT | Europe / General | **LF78000F** | 1930 | 227 |
| Forester XT | 2016 | CVT | Europe / General | **LF78001E** | 1930 | 227 |
| Forester XT | 2016 | CVT | Europe / General | **LF78001G** | 1930 | 227 |
| Forester XT | 2016 | CVT | Europe / General | **LF78001Z** | 1930 | 227 |
| Forester XT | 2016 | CVT | not confirmed | **LF78001F** ★ | 1935 | 227 |
| Forester XT | 2016 | CVT | not confirmed | **LF78002D** ★ | 1935 | 227 |
| Forester XT | 2016 | CVT | not confirmed | **LF78002E** ★ | 1935 | 227 |
| Forester XT | 2016 | CVT | not confirmed | **LF78002G** ★ | 1935 | 227 |
| Forester XT | 2016 | CVT | not confirmed | **LF78002J** ★ | 1935 | 227 |
| Forester XT | 2016 | CVT | not confirmed | **LF78002Z** ★ | 1935 | 227 |
| Forester XT | 2017 | CVT | Europe | **LF9C000C** | 1979 | 228 |
| Forester XT | 2017 | CVT | USA | **LF78101B** | 1930 | 228 |
| Forester XT | 2017 | CVT | USA | **LF78102B** | 1930 | 228 |
| Forester XT | 2017 | CVT | USA | **LF78103B** | 1930 | 228 |
| Forester XT | 2017 | CVT | USA | **LF78104B** | 1930 | 228 |
| Forester XT | 2017 | CVT | USA | **LF78106B** | 1930 | 228 |
| Forester XT | 2017 | CVT | USA | **LF78200B** ★ | 1930 | 228 |
| Forester XT | 2018 | CVT | Malaysia | **LF9C000a** | 1979 | 228 |
| Forester XT | 2018 | CVT | USA | **LF9C000B** | 1979 | 228 |
| Forester XT | 2018 | CVT | USA | **LF9C002B** | 1979 | 228 |
| Forester XT | 2018 | CVT | USA | **LF9C200B** ★ | 1979 | 228 |
| Forester tS (STI) | 2016 | CVT | Australia | **LF78001H** | 1930 | 227 |
| Forester XT (unconfirmed) | 2016 | CVT | USA | **LF75200A** | 1937 | 226 |
| Forester XT (unconfirmed) | 2016 | CVT | USA | **LF75301A** | 1964 | 226 |
| Forester XT (unconfirmed) | 2016 | CVT | USA | **LF75402A** | 1964 | 226 |
| Forester XT (unconfirmed) | 2016 | CVT | USA | **LF75403A** | 1964 | 226 |
| Forester XT (unconfirmed) | 2016 | CVT | USA | **LF75500A** ★ | 1964 | 226 |
| Forester XT (unconfirmed) | not confirmed | CVT | Japan (unconfirmed) | **LF78003A** | 1930 | 227 |
| Forester XT (unconfirmed) | not confirmed | CVT | Japan (unconfirmed) | **LF9C000A** | 1979 | 228 |

</details>

<details>
<summary><b>Legacy and Outback</b>: 7 ROMs, 2015–2017</summary>

| Model | Model year | Transmission | Market | ROM (calibration ID) | Tables, scalars & switches | DTCs |
|---|---|---|---|---|---|---|
| Legacy | 2016 | CVT | Europe / General | **LV9N300L** | 1895 | 222 |
| Outback | 2015 | CVT | Europe / General | **LV9N301K** | 1895 | 222 |
| Legacy (unconfirmed) | 2016 | CVT | not confirmed | **LV9N302L** ★ | 1912 | 222 |
| Legacy (unconfirmed) | 2017 | CVT | Europe / General | **LV9N600M** | 1908 | 222 |
| Legacy (unconfirmed) | 2017 | CVT | not confirmed | **LV9N601M** ★ | 1908 | 222 |
| Outback (unconfirmed) | 2015 | CVT | not confirmed | **LV9N303K** ★ | 1912 | 222 |
| Outback (unconfirmed) | 2017 | CVT | not confirmed | **LV9N601N** ★ | 1908 | 222 |

</details>

<details>
<summary><b>Levorg 2.0</b>: 12 ROMs, 2014–2019</summary>

| Model | Model year | Transmission | Market | ROM (calibration ID) | Tables, scalars & switches | DTCs |
|---|---|---|---|---|---|---|
| Levorg 2.0 (early software) | 2014 | CVT | Japan | **LV9N301A** | 1917 | 222 |
| Levorg 2.0 (early software) | 2014 | CVT | Japan | **LV9N302A** | 1917 | 222 |
| Levorg 2.0 | 2015 | CVT | Japan | **LF75401D** | 1964 | 226 |
| Levorg 2.0 STI | 2017 | CVT | Japan | **LF79100K** | 1993 | 228 |
| Levorg 2.0 STI | 2017 | CVT | Japan | **LF79101K** | 1993 | 228 |
| Levorg 2.0GT-S (early software) | 2014 | CVT | Japan | **LV9N100A** | 1876 | 222 |
| Levorg 2.0GT-S | 2017 | CVT | Australia | **LF79100S** ★ | 1993 | 228 |
| Levorg 2.0GT-S | 2017 | CVT | Europe / General | **LF79002S** | 1979 | 228 |
| Levorg STI 2.0 (2.5 MB ECU) | 2019 | CVT | Japan | **LF9F000R** | 2028 | 231 |
| Levorg 2.0 (unconfirmed) | not confirmed | CVT | Japan (unconfirmed) | **LF75300D** | 1964 | 226 |
| Levorg 2.0 (unconfirmed) | not confirmed | CVT | Japan (unconfirmed) | **LF79001K** | 1979 | 228 |
| Levorg 2.0 or WRX S4 (unconfirmed) | not confirmed | CVT | Japan (unconfirmed) | **LV9N302B** | 1917 | 222 |

</details>

<details>
<summary><b>Levorg 1.6 (FB16DIT)</b>: 41 ROMs, 2014–2020</summary>

| Model | Model year | Transmission | Market | ROM (calibration ID) | Tables, scalars & switches | DTCs |
|---|---|---|---|---|---|---|
| Levorg 1.6 | 2014 | CVT | Japan | **LV9N303J** | 1927 | 222 |
| Levorg 1.6 | 2014 | CVT | Japan | **LV9N340J** | 1926 | 222 |
| Levorg 1.6 | 2015 | CVT | Europe | **LF76400Q** | 1970 | 226 |
| Levorg 1.6 | 2015 | CVT | Japan | **LF76401R** | 1970 | 226 |
| Levorg 1.6 | 2015 | CVT | Japan | **LF76500R** | 1970 | 226 |
| Levorg 1.6 | 2015 | CVT | Japan | **LF76600R** | 1970 | 226 |
| Levorg 1.6 | 2016 (supplied as 2015) | CVT | Europe | **LF76500Q** ★ | 1970 | 226 |
| Levorg 1.6 | 2016 | CVT | Europe / General | **LF76200Q** | 1950 | 226 |
| Levorg 1.6 | 2016 | CVT | Europe / General | **LF76301Q** | 1966 | 226 |
| Levorg 1.6 | 2016 | CVT | Japan | **LF76402R** | 1970 | 226 |
| Levorg 1.6 | 2016 | CVT | Japan | **LF79201U** | 1998 | 228 |
| Levorg 1.6 | 2016 | CVT | Japan | **LF79202U** | 2003 | 228 |
| Levorg 1.6 | 2016 | CVT | Japan | **LF79400U** | 1998 | 228 |
| Levorg 1.6 | 2017 | CVT | Europe | **LF79200T** | 1998 | 228 |
| Levorg 1.6 | 2017 | CVT | Europe | **LF79300T** ★ | 1998 | 228 |
| Levorg 1.6 | 2017 | CVT | Europe / General | **LF79101T** | 1999 | 228 |
| Levorg 1.6 | 2017 | CVT | Japan | **LF79200U** | 1998 | 228 |
| Levorg 1.6 | 2017 (facelift) | CVT | Japan | **LF9B003U** | 2029 | 228 |
| Levorg 1.6 | 2017 (facelift) | CVT | Japan | **LF9B200U** | 2025 | 228 |
| Levorg 1.6 | 2018 (facelift; supplied as 2017) | CVT | Europe | **LF9B100G** ★ | 2029 | 228 |
| Levorg 1.6 | 2018 | CVT | Europe / General | **LF9B002G** | 2029 | 228 |
| Levorg 1.6 | not confirmed | CVT | not confirmed | **LF9B002U** | 2029 | 228 |
| Levorg 1.6 | 2018 | CVT | Europe / General | **LV3C001T** | 2095 | 228 |
| Levorg 1.6 | 2018 | CVT | not confirmed | **LV3C100T** ★ | 2095 | 228 |
| Levorg 1.6 | 2019 (2.5 MB ECU) | CVT | Europe | **LF9D100e** ★ | 2043 | 229 |
| Levorg 1.6 | 2019 (2.5 MB ECU) | CVT | Europe / General | **LF9D001e** | 2047 | 229 |
| Levorg 1.6 | 2019 (2.5 MB ECU) | CVT | Japan | **LF9D000d** | 1989 | 229 |
| Levorg 1.6 | 2019 (2.5 MB ECU) | CVT | Japan | **LF9D200d** | 2047 | 229 |
| Levorg 1.6 | 2020 (2.5 MB ECU) | CVT | Europe | **LF9F100Q** ★ | 2032 | 231 |
| Levorg 1.6 | 2020 (2.5 MB ECU) | CVT | Europe / General | **LF9F000Q** | 2034 | 231 |
| Levorg 1.6 | 2020 (2.5 MB ECU) | CVT | Japan | **LF9F100P** | 2034 | 231 |
| Levorg 1.6 | 2020 (2.5 MB ECU) | CVT | Japan | **LF9F200P** | 2034 | 231 |
| Levorg 1.6 | not confirmed | CVT | not confirmed | **LF76100R** | 1950 | 226 |
| Levorg 1.6 | not confirmed | CVT | not confirmed | **LF76200R** | 1950 | 226 |
| Levorg 1.6 | not confirmed | CVT | not confirmed | **LF76301R** | 1966 | 226 |
| Levorg 1.6 | not confirmed | CVT | not confirmed | **LF76400R** | 1970 | 226 |
| Levorg 1.6 | not confirmed | CVT | not confirmed | **LF79101U** | 1999 | 228 |
| Levorg 1.6 | not confirmed | CVT | not confirmed | **LF79300U** | 1998 | 228 |
| Levorg 1.6 | not confirmed (2.5 MB ECU) | CVT | not confirmed | **LF9F000P** | 2034 | 231 |
| Levorg 1.6 | not confirmed | CVT | not confirmed | **LV9N301J** | 1923 | 222 |
| Levorg 1.6 | not confirmed | CVT | not confirmed | **LV9N302J** | 1927 | 222 |

</details>

<details>
<summary><b>2.0, model not confirmed</b>: 44 ROMs</summary>

Calibrations that aren't in Subaru's update database, so model, year and market aren't known. The transmission is read from each ROM's own coding.

| Model | Model year | Transmission | Market | ROM (calibration ID) | Tables, scalars & switches | DTCs |
|---|---|---|---|---|---|---|
| not confirmed | not confirmed | 6MT | not confirmed | **LF75600H** | 1964 | 226 |
| not confirmed | not confirmed | 6MT | not confirmed | **LF75600S** | 1964 | 226 |
| not confirmed | not confirmed | 6MT | not confirmed | **LF79120P** | 1993 | 228 |
| not confirmed | not confirmed | 6MT | not confirmed | **LF79130P** | 1968 | 228 |
| not confirmed | not confirmed | 6MT | not confirmed | **LF9C300P** | 2019 | 228 |
| not confirmed | not confirmed | 6MT | not confirmed | **LF9C400P** | 1993 | 228 |
| not confirmed | not confirmed (2.5 MB ECU) | 6MT | not confirmed | **LF9D000j** | 1983 | 229 |
| not confirmed | not confirmed (2.5 MB ECU) | 6MT | not confirmed | **LF9D000m** | 1983 | 229 |
| not confirmed | not confirmed (2.5 MB ECU) | 6MT | not confirmed | **LF9D040h** | 2041 | 229 |
| not confirmed | not confirmed (2.5 MB ECU) | 6MT | not confirmed | **LF9D050h** | 2029 | 229 |
| not confirmed | not confirmed (2.5 MB ECU) | 6MT | not confirmed | **LF9F000V** | 2028 | 231 |
| not confirmed | not confirmed (2.5 MB ECU) | 6MT | not confirmed | **LF9F000Y** | 2028 | 231 |
| not confirmed | not confirmed | CVT | not confirmed | **LF73100A** | 1906 | 226 |
| not confirmed | not confirmed | CVT | not confirmed | **LF75100D** | 1937 | 226 |
| not confirmed | not confirmed | CVT | not confirmed | **LF75300E** | 1964 | 226 |
| not confirmed | not confirmed | CVT | not confirmed | **LF75401E** | 1964 | 226 |
| not confirmed | not confirmed | CVT | not confirmed | **LF75401F** | 1964 | 226 |
| not confirmed | not confirmed | CVT | not confirmed | **LF76000C** | 1898 | 199 |
| not confirmed | not confirmed | CVT | not confirmed | **LF77000C** | 1926 | 227 |
| not confirmed | not confirmed | CVT | not confirmed | **LF77000D** | 1848 | 227 |
| not confirmed | not confirmed | CVT | not confirmed | **LF77000Q** | 1888 | 227 |
| not confirmed | not confirmed | CVT | not confirmed | **LF78001C** | 1930 | 227 |
| not confirmed | not confirmed | CVT | not confirmed | **LF78002C** | 1935 | 227 |
| not confirmed | not confirmed | CVT | not confirmed | **LF780Z2E** | 1935 | 227 |
| not confirmed | not confirmed | CVT | not confirmed | **LF79001L** | 1979 | 228 |
| not confirmed | not confirmed | CVT | not confirmed | **LF79100L** | 1993 | 228 |
| not confirmed | not confirmed | CVT | not confirmed | **LF9C000E** | 1979 | 228 |
| not confirmed | not confirmed | CVT | not confirmed | **LF9C000F** | 1979 | 228 |
| not confirmed | not confirmed | CVT | not confirmed | **LF9C000L** | 2019 | 228 |
| not confirmed | not confirmed | CVT | not confirmed | **LF9C000Q** | 2019 | 228 |
| not confirmed | not confirmed | CVT | not confirmed | **LF9C000Y** | 2019 | 228 |
| not confirmed | not confirmed | CVT | not confirmed | **LF9C000Z** | 1979 | 228 |
| not confirmed | not confirmed | CVT | not confirmed | **LF9C000b** | 1979 | 228 |
| not confirmed | not confirmed | CVT | not confirmed | **LF9C001D** | 1979 | 228 |
| not confirmed | not confirmed (2.5 MB ECU) | CVT | not confirmed | **LF9D000f** | 1983 | 229 |
| not confirmed | not confirmed (2.5 MB ECU) | CVT | not confirmed | **LF9D000i** | 1983 | 229 |
| not confirmed | not confirmed (2.5 MB ECU) | CVT | not confirmed | **LF9D000k** | 1983 | 229 |
| not confirmed | not confirmed (2.5 MB ECU) | CVT | not confirmed | **LF9D000n** | 1983 | 229 |
| not confirmed | not confirmed (2.5 MB ECU) | CVT | not confirmed | **LF9F000U** | 2028 | 231 |
| not confirmed | not confirmed (2.5 MB ECU) | CVT | not confirmed | **LF9F000W** | 2028 | 231 |
| not confirmed | not confirmed (2.5 MB ECU) | CVT | not confirmed | **LF9F000Z** | 2028 | 231 |
| not confirmed | not confirmed (2.5 MB ECU) | CVT | not confirmed | **LF9J000C** | 2050 | 231 |
| not confirmed | not confirmed | CVT | not confirmed | **LV9N000A** | 1874 | 222 |
| not confirmed | not confirmed | not confirmed | not confirmed | **AV9D100E** | 1379 | 297 |

</details>

<details>
<summary><b>Ascent and Legacy / Outback XT (FA24 Early: FA24DIT on the SH72544R)</b>: 36 ROMs, 2019–2022 (read the notes below)</summary>

| Model | Model year | Transmission | Market | ROM (calibration ID) | Tables, scalars & switches | DTCs |
|---|---|---|---|---|---|---|
| Ascent 2.4 | 2019 (2.5 MB ECU) | CVT | USA | **LT8D510A** | 2023 | 250 |
| Ascent 2.4 | 2019 (2.5 MB ECU) | CVT | USA | **LT8D600A** | 2023 | 250 |
| Ascent 2.4 | 2019 (2.5 MB ECU) | CVT | USA | **LT8D700A** | 2023 | 250 |
| Ascent 2.4 | 2019 (2.5 MB ECU) | CVT | USA | **LT8D800A** | 2023 | 250 |
| Ascent 2.4 | 2019 (2.5 MB ECU) | CVT | USA | **LT8DA00A** | 2023 | 250 |
| Ascent 2.4 | 2019 (2.5 MB ECU) | CVT | USA | **LT8DB00A** | 2023 | 250 |
| Ascent 2.4 | 2019 (2.5 MB ECU) | CVT | USA | **LT8DB01A** | 2023 | 250 |
| Ascent 2.4 | 2019 (2.5 MB ECU) | CVT | USA | **LT8DB02A** ★ | 2023 | 250 |
| Ascent 2.4 | 2020 (2.5 MB ECU) | CVT | USA | **LT8F101C** | 2023 | 250 |
| Ascent 2.4 | 2020 (2.5 MB ECU) | CVT | USA | **LT8F200C** | 2023 | 250 |
| Ascent 2.4 | 2020 (2.5 MB ECU) | CVT | USA | **LT8F300C** | 2023 | 250 |
| Ascent 2.4 | 2020 (2.5 MB ECU) | CVT | USA | **LT8F600C** | 2023 | 250 |
| Ascent 2.4 | 2020 (2.5 MB ECU) | CVT | USA | **LT8F601C** | 2023 | 250 |
| Ascent 2.4 | 2020 (2.5 MB ECU) | CVT | USA | **LT8F602C** ★ | 2023 | 250 |
| Ascent 2.4 | 2021 (2.5 MB ECU) | CVT | USA | **LT8H100D** | 1996 | 251 |
| Ascent 2.4 | 2021 (2.5 MB ECU) | CVT | USA | **LT8H300D** | 1994 | 251 |
| Ascent 2.4 | 2021 (2.5 MB ECU) | CVT | USA | **LT8H601D** | 1998 | 251 |
| Ascent 2.4 | 2021 (2.5 MB ECU) | CVT | USA | **LT8H602D** ★ | 1998 | 251 |
| Ascent 2.4 | 2022 (2.5 MB ECU) | CVT | USA | **LT8J501F** | 1998 | 251 |
| Ascent 2.4 | 2022 (2.5 MB ECU) | CVT | USA | **LT8J502F** ★ | 1998 | 251 |
| Legacy / Outback XT 2.4 | 2020 (2.5 MB ECU) | CVT | USA | **LG7D430B** | 2004 | 250 |
| Legacy / Outback XT 2.4 | 2020 (2.5 MB ECU) | CVT | USA | **LG7D501B** | 1991 | 250 |
| Legacy / Outback XT 2.4 | 2020 (2.5 MB ECU) | CVT | USA | **LG7D900B** | 2000 | 250 |
| Legacy / Outback XT 2.4 | 2020 (2.5 MB ECU) | CVT | USA | **LG7D901B** | 2000 | 250 |
| Legacy / Outback XT 2.4 | 2020 (2.5 MB ECU) | CVT | USA | **LG7D902B** ★ | 2000 | 250 |
| Legacy / Outback XT 2.4 | 2021 (2.5 MB ECU) | CVT | USA | **LG7F301F** | 2003 | 250 |
| Legacy / Outback XT 2.4 | 2021 (2.5 MB ECU) | CVT | USA | **LG7F600F** | 2004 | 250 |
| Legacy / Outback XT 2.4 | 2021 (2.5 MB ECU) | CVT | USA | **LG7F601F** | 2004 | 250 |
| Legacy / Outback XT 2.4 | 2021 (2.5 MB ECU) | CVT | USA | **LG7F602F** ★ | 2004 | 250 |
| Legacy / Outback XT 2.4 | 2022 (2.5 MB ECU) | CVT | USA | **LG7G500G** | 2004 | 250 |
| Legacy / Outback XT 2.4 | 2022 (2.5 MB ECU) | CVT | USA | **LG7G501G** | 2004 | 250 |
| Legacy / Outback XT 2.4 | 2022 (2.5 MB ECU) | CVT | USA | **LG7G502G** ★ | 2004 | 250 |
| Outback Wilderness 2.4 | 2022 (2.5 MB ECU) | CVT | USA | **LG7G500H** | 2004 | 250 |
| Outback Wilderness 2.4 | 2022 (2.5 MB ECU) | CVT | USA | **LG7G501H** | 2004 | 250 |
| Outback Wilderness 2.4 | 2022 (2.5 MB ECU) | CVT | USA | **LG7G502H** ★ | 2004 | 250 |
| Legacy / Outback XT 2.4 | not confirmed (2.5 MB ECU) | CVT | not confirmed | **LG7F300F** | 2003 | 250 |

Years: Subaru bulletin 09-117-24 lists LT8DB01A, LT8F601C, LT8H601D and LT8J501F (2019–2022 Ascent), LG7D901B,
LG7F601F and LG7G501G (2020–2022 Legacy & Outback) and LG7G501H (2022 Outback Wilderness) as the update calibrations;
the other IDs take their year from the ID and the same-code group, and LT8D510A / LT8D600A are in Subaru's update
database. ★ is on the 02 revisions, which are later than the ones the bulletin lists.

The Ascent and Legacy XT run a later build of the same ECU software, so most tables are the FA20DIT ones. Boost
control is different: they have an electric wastegate, with its own Boost Control group (target, wastegate
position, feedback and actuator limits).

**Logging.** The Ascent logs through SUBUDS like the 2.0, and over SSM with `FA24_Early_Logger.xml`. The
Legacy / Outback XT ECU has no SSM services (its diagnostic service table has no SSM init or read; read in every
Legacy XT build), so it logs through SUBUDS (`DIT_Logger_SUBUDS.xml`, protocol SH725XX): the Ascent's 75 parameters, Read Codes
and Learning Table Values, at each ROM's own addresses. RomRaider's OBD protocol logs the standard OBD-II parameters.

**Use the FA24 Early files, not FA24DIT.** The above models have the FA24DIT engine,
but their ECU's runs a later build of the FA20DIT software, so their definitions build on the FA20DIT ones. RomRaider
sections are in `FA20DIT_RomRaider.xml`, and the EcuFlash files need `FA20DIT_BASE_EcuFlash.xml` as well as
`FA24_Early_BASE_EcuFlash.xml`. The `FA24DIT_*` files are for the 2022+ WRX and the 2023+ Ascent and Legacy /
Outback XT (RH850 ECU, next section).

</details>

<details>
<summary><b>Ascent and Legacy / Outback XT 2023+ (FA24DIT, RH850 ECU)</b>: 12 ROMs, 2023–2025 (first release, read the notes below)</summary>

| Model | Model year | Transmission | Market | ROM (calibration ID) | Tables, scalars & switches | DTCs |
|---|---|---|---|---|---|---|
| Ascent 2.4 | 2023 | CVT | USA | **LHBK240Y** | 1603 | 311 |
| Ascent 2.4 | not confirmed | CVT | not confirmed | LHBP201A | 1626 | 312 |
| Legacy / Outback XT 2.4 | 2023 | CVT | USA | LHBK240G | 1603 | 311 |
| Legacy / Outback XT 2.4 | 2025 | CVT | USA | LHBR200G | 1627 | 312 |
| Legacy / Outback XT 2.4 | 2025 | CVT | USA | LHBR300G | 1627 | 312 |
| Legacy / Outback XT 2.4 | not confirmed | CVT | not confirmed | LHBK230H | 1603 | 311 |
| Outback XT 2.4 | 2023 | CVT | USA | LHBK230G | 1603 | 311 |
| Outback XT 2.4 | 2024 | CVT | USA | LHBKG00H | 1622 | 312 |
| Outback XT 2.4 | 2024 | CVT | USA | LHBKG01G | 1622 | 312 |
| Outback XT 2.4 | 2024 | CVT | USA | **LHBKG01H** | 1622 | 312 |
| Ascent 2.4 (unconfirmed) | not confirmed | CVT | not confirmed | LHBK231Z | 1603 | 311 |
| Ascent 2.4 (unconfirmed) | not confirmed | CVT | not confirmed | LHBK240Z | 1603 | 311 |

These cars moved to the same RH850 ECU as the 2022+ WRX, with the same software line: 98–99.7 % of their functions
are the WRX ROMs' own. **Use the `FA24DIT_*` files** and
read [2022+ WRX: what's different](docs/WRX_2022plus.md); everything in it (ROM size, checksum, RomRaider and
FastECU) applies to these ROMs too. The calibration is their own: only about a third of it matches the WRX.

The 2023 Ascent and Legacy / Outback XT builds (LHBK2…) have no second set of surge damping phase factors above
1800 RPM, so those tables and their RPM split aren't in their files. One fewer DTC there: P0047 isn't in their
fault table.

Year and market come from Subaru's bulletins where a ROM is listed; otherwise they are "unknown". For those, the model
comes from the calibration: LHBP201A matches the 2023 Ascent for 99 % of its calibration, LHBK230H the 2023 Legacy /
Outback for 99.9 %. LHBK240Z and LHBK231Z are closer to the Ascent (89 %) than to the Legacy / Outback (78 %), not
enough to be sure, so they are listed as unconfirmed.

This ECU has no SSM logging over CAN. They log through SUBUDS like the 2022+ WRX, with
each ROM's own addresses ([logger guide](logger/README.md#rh850-ecu-subuds)).

</details>

<details>
<summary><b>Forester XT 2013–2015 (FA20 Early: SH7059 ECU)</b>: 20 ROMs, 2013–2015 (first release, read the notes below)</summary>

| Model | Model year | Transmission | Market | ROM (calibration ID) | Tables, scalars & switches | DTCs |
|---|---|---|---|---|---|---|
| Forester XT — *outdated* | 2014 | CVT | USA | **AF56E01B** | 670 | 291 |
| Forester XT | 2014 | CVT | USA | **AF56E03B** ★ | 670 | 291 |
| Forester XT | 2015 | CVT | USA | **LF61803B** ★ | 675 | 294 |
| Forester XT | 2013 | CVT | Europe / General | **AF6A601C** ★ | 773 | 291 |
| Forester XT | 2013 | CVT | Europe / General | **AF6A601D** ★ | 773 | 291 |
| Forester XT | 2013 | CVT | Europe / General | **AF6A601F** ★ | 773 | 291 |
| Forester XT | 2013 | CVT | Europe / General | **AF6A601G** ★ | 773 | 291 |
| Forester XT | 2013 | CVT | Europe / General | **AF6A601H** ★ | 773 | 291 |
| Forester XT | 2014 | CVT | Europe / General | **AF6A601E** ★ | 773 | 291 |
| Forester XT | 2014 | CVT | Europe / General | **LF6A601C** ★ | 773 | 291 |
| Forester XT | 2014 | CVT | Europe / General | **LF6A601D** ★ | 773 | 291 |
| Forester XT | 2014 | CVT | Europe / General | **LF6A601F** ★ | 773 | 291 |
| Forester XT | 2014 | CVT | Europe / General | **LF6A601G** ★ | 773 | 291 |
| Forester XT | 2014 | CVT | Europe / General | **LF6A601H** ★ | 773 | 291 |
| Forester XT | 2014 | CVT | Europe / General | **LF6A601I** ★ | 773 | 291 |
| Forester XT | 2015 | CVT | Europe / General | **LF6A601E** ★ | 773 | 291 |
| Forester XT | 2015 | CVT | Europe / General | **LF7B201B** ★ | 730 | 292 |
| Forester XT | 2015 | CVT | Europe / General | **LF7B201C** ★ | 730 | 292 |
| Forester XT | 2013–2014 | CVT | Japan | **AF5G200A** | 657 | 291 |
| Forester XT | 2013–2014 | CVT | Japan | **LF6A200A** | 663 | 291 |

These cars have the FA20DIT engine but an older ECU: a Renesas SH7059 with 1.5 MB of flash and its own software.
**Use the `FA20_Early_*` files**; the FA20DIT files don't fit these ROMs. Things to know:

- **Coverage.** Each definition has the core tuning tables (fuel, timing, boost, requested torque, AVCS, idle, the
  MAF scaling, the sensor and limit tables I could place), about 50–70 single values and switches (rev limit,
  injector scaling, boost and overboost limits, knock control limits and others) and a switch per trouble code:
  about 660–770 entries, fewer than the 2015+ definitions. An entry is in only where I matched it to this ECU's own
  code; the rest of the calibration isn't defined yet.
- **Names and descriptions** follow the 2015+ definitions where a table does the same job there; a few tables are
  this software's own. Some descriptions mention a related setting these files don't have yet.
- **Checksum.** RomRaider corrects it on save. EcuFlash has no checksum module for this ECU: after editing in
  EcuFlash, run `tools/checksum.py fix` (or `checksum.ps1`), then `verify`. The rule holds on every stock ROM I
  have, but I haven't confirmed it against the ECU's own check.
- **Reading and writing** these ECUs isn't covered by this repository; use the tool you already use for them.
- **Logging:** SUBUDS (`DIT_Logger_SUBUDS.xml`, protocol SH725XX) gives the same values as on the 2015+ cars on a
  stock ROM, with trouble codes and learned values; `FA20_Early_Logger.xml` has the stock SSM and OBD parameters. Details: [logger README](logger/README.md#20132015-forester-xt).
- **Stars:** the starred ROMs are the calibrations Subaru's dealer update installs for these ECUs. The two Japanese
  ROMs are unstarred because I can't confirm whether a newer one exists; AF56E01B was replaced by AF56E03B.
- **Not tested on a car yet.** Keep a stock read and check every change before you flash.

</details>

Notes on individual ROMs and credits are in the [definitions README](definitions/README.md#notes-on-individual-roms).

The calibration ID is the ROM's identifier, stored in the ROM itself; RomRaider/EcuFlash
pick the matching definition from it automatically. A ROM with a different ID is **not supported**, even if it is the
same model year; flashing with a definition for another ID will corrupt the calibration.

<details>
<summary><b>1.8 DIT, Japanese market (CB18: MPC5746R ECU)</b>: 25 ROMs, software dates 2020–2025 (first release, read the notes below)</summary>

| Vehicle code | Software date | Market | ROM (calibration ID) | Tables & scalars | DTCs |
|---|---|---|---|---|---|
| RE7 | 2020-05-27 | Japan | **ADEI200A00G** | 1972 | 356 |
| EQ3 | 2020-08-26 | Japan | **ADEI400G00G** | 1995 | 356 |
| RE7 | 2022-03-14 | Japan | **ADEI920a00G** | 1997 | 356 |
| RE7 | 2023-09-25 | Japan | **ADEI970a00G** | 2007 | 356 |
| RF6 | 2023-09-25 | Japan | **ADEI970b00G** | 2007 | 356 |
| EQ3 | 2023-09-11 | Japan | **ADEI970g00G** | 2007 | 356 |
| RG5 | 2023-09-25 | Japan | **ADEI980K00G** | 2001 | 356 |
| RF6 | 2024-05-13 | Japan | **ADEI990b00G** | 1998 | 356 |
| RG5 | 2025-08-06 | Japan | **ADEIC00Ky0G** | 1998 | 356 |
| RH4 | 2023-10-05 | Japan | **ADEIP01C00G** | 2001 | 356 |
| RJ3 | 2024-09-18 | Japan | **ADEIS00BA0G** | 1998 | 356 |
| EP4 | 2021-04-19 | Japan | **ADEJ400H00G** | 1997 | 356 |
| EP4 | 2021-09-07 | Japan | **ADEJ500H00G** | 1997 | 356 |
| EP4 | 2022-03-15 | Japan | **ADEJ700h00G** | 1997 | 356 |
| EP4 | 2023-09-11 | Japan | **ADEJ720h00G** | 2007 | 356 |
| EP4 | 2024-05-17 | Japan | **ADEJ730h00G** | 2007 | 356 |
| EM6 | 2023-10-06 | Japan | **ADEJB00E00G** | 2001 | 356 |
| EP4 | 2023-09-11 | Japan | **ADEJB00H00G** | 2001 | 356 |
| EN5 | 2023-09-11 | Japan | **ADEJB00L00G** | 2001 | 356 |
| EM6 | 2024-04-24 | Japan | **ADEJC00E00G** | 1998 | 356 |
| EP4 | 2024-05-17 | Japan | **ADEJC00H00G** | 1998 | 356 |
| GA9J | 2023-09-11 | Japan | **ADEK370d00G** | 2007 | 356 |
| GY2Y | 2023-07-13 | Japan | **ADEK800F00G** | 2009 | 356 |
| GY2Y | 2024-03-29 | Japan | **ADEKA00F00G** | 2009 | 356 |
| GX3Y | 2024-08-19 | Japan | **ADEKC00FA0G** | 2009 | 356 |

The vehicle code and the software date are what the ROM itself holds. I don't have a list that ties the codes to models, so
the models (Levorg, Forester, Outback and others were sold with this engine) are not confirmed.

- **RomRaider only.** Use `CB18DIT_RomRaider.xml`. EcuFlash can't open ROMs of this size (3,984 KB), and there are no
  FastECU files. RomRaider corrects the checksum when you save, with its own checksum code: no plug-in is needed.
- **Its own software.** This is a Denso ECU (MPC5746R), not related to the other ECUs here. Every table was read from
  this ECU's own code on one ROM (ADEI970a00G) and placed on the others by their code. Names follow the other
  definitions where a table does the same job.
- **What's covered:** base timing and its compensations, knock control, requested torque and the torque monitor, boost,
  injection timing, split and rail pressure, target lambda, lean combustion, the NOx catalyst (storage, purge and
  desulfation), EGR, cams, fuel cut, idle, start and idle stop, component protection and the sensor scalings.
- **What's left out:** about 600–670 tables per ROM that I haven't identified, and a few whose condition I couldn't
  read. "(Unused)" tables are at Debug: this software never uses them.
- **"(Monitor)" tables** are copies the ECU's torque monitor reads. If you raise Requested Torque, raise its monitor
  copies too, both sets, or the ECU may treat the extra torque as a fault.
- **Requested Torque** has two maps per drive mode: the plain one applies with the converter not locked up, the
  "(Converter Lock-Up)" one the rest of the time.

</details>

### Missing definitions

<details>
<summary><b>ROMs without a definition yet</b>, and why</summary>

| ROM | Why |
|---|---|
| LV9N101D (2015 USDM WRX), LV9N002F (2014 Australian WRX) | The only copies I have are incomplete (1.5 MB) reads. A complete read would make them supportable quickly. |
| Other 2015–2018 WRX and Forester XT calibrations | I don't have these ROMs. [Submit one](#submitting-a-rom) and I can add it. |
| Other 2013–2015 Forester XT calibrations (AF5G…, AF56…, AF6A…, LF61…, LF6A…, LF7B… IDs) | The same 1.5 MB ECU as the supported Forester XT ROMs (FA20 Early). A later calibration of a supported build ports quickly; [submit one](#submitting-a-rom) as a full 1.5 MB read. |
| Other 2019+ calibrations | These ECUs have 2.5 MB of flash and a newer boot block, like the supported 2019–2021 WRX (LF9D…, LF9G…, LF9K…) and Levorg STI (LF9F000R), so a complete read makes them supportable. EcuFlash can open 2.5 MB ROMs. |
| Other Ascent and Legacy / Outback XT calibrations (LT8…, LG7… IDs) | Same software family as the supported ROMs; each needs a read and a port. |
| Other RH850 calibrations (LHB… IDs: 2022+ WRX, 2023+ Ascent and Legacy / Outback XT) | The same ECU generation as the supported LHB… ROMs. A later calibration of a supported build ports quickly; a different build needs its code read again. [Submit one](#submitting-a-rom) as a 4032 KB or 4 MB image. |

</details>

A list of the calibration IDs known for these ECUs, and how each relates to the supported ROMs, is in
[docs/ROM_IDS.md](docs/ROM_IDS.md).

## Units

Every table whose unit depends on the system has both an imperial and a metric scale.

- **RomRaider:** one file with both. Tables open in: engine load in **g/rev** (% available as an alternate scale;
  100 % = 1.293 g/rev on the 2.0, 1.034 on the 1.6, 1.552 on the 2.4, 1.085 on the 1.8), torque in **ft-lb** (Nm), boost in **psi gauge** (kPa absolute, psia), manifold pressure in
  psia (kPa absolute), rail pressure in **psi** (MPa, kPa), temperatures in **°F** (°C), vehicle speed in **km/h** as
  stored (mph), AFR (λ), timing in degrees BTDC, injector size as flow in g/s. Switch scales from the table's View
  menu. Exception: about 40 tables (mostly coolant-temperature compensations) have a fixed list of temperatures as
  their axis, which RomRaider can't rescale; those labels are in °F.
- **EcuFlash:** has one scale per table, so there are two sets. **Imperial**: psi, °F, ft-lb, mph. **Metric**: kPa
  (absolute for boost and manifold pressure), MPa for rail pressure, °C, Nm, km/h. Units that both systems use (g/rev,
  RPM, %, AFR, degrees, g/s) are the same in both.
- **Logger:** every parameter with a unit-specific value already offers both (choose in RomRaider's logger).

## Known issues

- **Keep a stock read.** Start from a known good stock read, change little at a time and log everything.
- **Checksum.** A ROM with a bad checksum won't run. RomRaider 1.1.1 and FastECU (0.1.0-beta.7 or later) fix it when you
  save; EcuFlash does only for 2015–2018 (2 MB) ROMs, so run 2019+ and 2013–2015 Forester XT ROMs edited in EcuFlash through the
  [checksum tool](tools/README.md#checksum). Its `verify` checks any file before you flash it.
- **RomRaider 1.1.1 is required.** It's fully supported and tested with these definitions; RomRaider 1.0.0 and 1.1.0
  can't open the ROMs with them.
- **Ascent and Legacy / Outback XT (FA24 Early): first release.** Not yet checked against a read from a car. The checksum is the same as the 2.5 MB WRX's. These ROMs come
  from Subaru's dealer software, which has no boot block, so `verify` reports one boot marker as BAD on them; a full
  read from a car should pass.
- **RH850 ECU (2022+ WRX, 2023+ Ascent and Legacy / Outback XT): first release.** Not yet checked against a car. Its checksum
  rule is not yet proven on a car (see the [2022+ WRX guide](docs/WRX_2022plus.md)). The "(Monitor)" tables are copies the ECU's
  torque monitor reads: keep each one equal to its main table, or the monitor can close the throttle (see the
  [definitions README](definitions/README.md#notes-on-individual-roms)). Some codes in the DTC list have no name yet.
  Its EcuFlash-format files are for FastECU: EcuFlash can't open these ROMs, so edit them in RomRaider or FastECU.
- **2013–2015 Forester XT (FA20 Early, SH7059 ECU): first release.** Not yet tested on a car, and about 660–770
  entries per ROM so far. See the notes under its ROM list.
- **1.8 DIT (CB18): first release.** Not yet tested on a car: neither an edited ROM nor the logger. The tables were read
  from the ECU's code, and items I inferred are not all marked. RomRaider's save was tested on all of the ROMs' files
  only as a file check (the saved file passes the ECU's checksum rule). See the notes under its ROM list.
- **Ascent files renamed.** The Ascent and Legacy / Outback XT now use the FA24 Early files: their RomRaider
  sections are in `FA20DIT_RomRaider.xml`, and their EcuFlash, logger and CAN files are `FA24_Early_*`. Delete any earlier `FA24DIT_RomRaider.xml` or `FA24DIT_*_EcuFlash.xml` you
  installed for them; those names are the 2022+ WRX's now.
- **Inferred items** are marked "inferred" in their descriptions; everything else is read from the ECU code.

## Reading your ECU

Read your ECU and keep that stock file somewhere safe before you change anything. A complete read is exactly the size
below; a smaller file stopped partway and isn't usable. If the reading tool doesn't show a calibration ID, that's
fine: the ID is inside the file (open it with these definitions, or [submit it](#submitting-a-rom) and I'll identify it).

| ECU | Cars | Complete read | Read it with |
|---|---|---|---|
| Hitachi SH72543R, 2 MB | 2014–2018 2.0 and 1.6 | 2,097,152 bytes | EcuFlash, with the **2 MB** read setting |
| Hitachi SH72544R, 2.5 MB | 2019–2021 2.0 and 1.6, and the 2019–2022 Ascent and Legacy / Outback XT (all marked "2.5 MB ECU" in the lists) | 2,621,440 bytes | FastECU (reading tested on a 2020 WRX; tested on a 2020 WRX) |
| Renesas RH850, 4032 KB | 2022+ WRX, 2023+ Ascent and Legacy / Outback XT | 4,128,768 bytes | FastECU (read-only) |
| Denso MPC5746R, 3984 KB | Japanese-market 1.8 DIT (CB18) | 4,079,616 bytes | no reading tool tested yet |

**FastECU** (free, open source, works with a Tactrix OpenPort 2.0) has a protocol for each of the newer ECUs, both of
which I added to the project. They're in FastECU since 0.1.0-beta.7:

- **2.5 MB:** "Subaru 2019+ 2.0 DIT CAN (Hitachi SH72544R/2.5MB)"
  ([miikasyvanen/FastECU#159](https://github.com/miikasyvanen/FastECU/pull/159)).
- **RH850:** "Subaru 2022+ DIT CAN (Hitachi RH850/4MB)", under the vehicles WRX, Ascent, Legacy and Outback 2.4 DIT
  ([miikasyvanen/FastECU#165](https://github.com/miikasyvanen/FastECU/pull/165)). Writing is switched off in it.

Both read with the ECU's own diagnostic memory read, so nothing is written to the ECU. **The 2.5 MB protocol has read a
car:** a 2020 USA WRX 6MT (LF9G002T) came back complete, 2,621,440 bytes with a valid checksum, byte for byte the
same as the copy of that calibration I already had. The RH850 protocol hasn't been run on a car yet. If you try one,
please [let me know](../../issues/new/choose) how it went, with the size of the file you got.

**EcuFlash** reads the 2 MB ECU. For the 2.5 MB ECU, the read template `read_subaruhitachish72544.xml` (in
[`Imperial`](definitions/ecuflash/Imperial/read_subaruhitachish72544.xml) and `Metric`) adds a 2560k read, but
whether EcuFlash can actually read that ECU is untested. EcuFlash has no support for the RH850 ECU.

**PCMFlash** (commercial, licensed per module) is reported to read and write the 2 MB ECU with its "Subaru Hitachi"
module (module 16, [module list](https://ecutools.eu/chip-tuning/pcmflash/#subproduct-group-8037)) and to correct the
checksum when it flashes. A 2019 JDM Levorg STI 2.0 (LF9F000R) was read in full with its "Levorg 2018+ 2.0 DIT CAT
(Hitachi SH72544/2.5 MB)" module. I haven't tested PCMFlash myself.

**Writing:** since 0.1.0-beta.8, FastECU's 2.5 MB protocol also writes ([miikasyvanen/FastECU#169](https://github.com/miikasyvanen/FastECU/pull/169));
that write hasn't been tested on a car yet. Its RH850 protocol only reads.

## Submitting a ROM

Have a ROM that isn't supported, or a complete read of one listed above as incomplete? Open a
[ROM submission](../../issues/new?template=rom_submission.yml) issue. Please send a **raw `.bin` read of a stock
ECU**, made as described in [Reading your ECU](#reading-your-ecu), not a modified tune and not a container format from a flashing tool (those can contain your VIN). Issue
attachments are public, so don't include anything you wouldn't post publicly.

## Reporting a problem

If a table looks wrong, a scaling doesn't match what you log, or something behaves differently on the car, open a
[bug report](../../issues/new?template=bug_report.yml) with the ROM ID, the table name and, ideally, a log.

## Support the project

These definitions are free and take a lot of time to build, check and maintain across every ROM. If they saved you time or helped your tune, you can chip in by [donating through PayPal](https://paypal.me/jengacat). It's entirely optional, and it helps cover tools, hardware and the time that goes into new platforms.

## License

Copyright (C) 2026 Jengacat.

The definitions, logger files, documentation and tools in this repository are free software: you can redistribute
them and/or modify them under the terms of the GNU General Public License, version 3, as published by the Free
Software Foundation. See [LICENSE](LICENSE) for the full text. They are distributed in the hope that they will be
useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR
PURPOSE.

## Disclaimer

Modifying an engine ECU can damage the engine, void warranties, and may not be legal for road use (including
emissions rules) where you live.
These files are provided as-is, without warranty of any kind. You are responsible for what you flash to a car.
Subaru, WRX, STI, Forester, Levorg, SI-Drive and other Subaru model, trim and feature names are trademarks of Subaru
Corporation or its affiliates. Other product and company names (including Tactrix, OpenPort, EcuFlash, RomRaider,
PCMFlash, FastECU and Hitachi) are trademarks of their respective owners. This project is not affiliated with or
endorsed by any of them.

Generative AI tools were used in creating and maintaining this repository, including the analysis behind the
definitions, the documentation and the tooling. Check it against your own logs before relying on it.
