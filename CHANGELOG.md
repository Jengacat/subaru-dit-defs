# Changelog

## v0.9.14-beta (2026-12-30)

- **Fixed: cranking fuel on the RH850 ROMs (2022+ WRX, 2023+ Ascent and Legacy / Outback XT).** The same mistake that
  v0.9.12-beta fixed on the 1.6 DIT and FA24 Early: the names were on the set of tables the ECU doesn't use. If you changed
  *Cranking Fuel (First Attempt)*, *(Repeat Attempt)* or the Secondary copies, the change did nothing: make it again in the
  table that has the name now. The set that isn't used is called "(Alternate Set, ...)" and shows at the Debug level (it was
  "(Stall Window, ...)").
- **More RH850 fixes:**
  - These ROMs choose the cranking fuel fade by start type, so the *Cranking Fuel Decay by Start Type* tables are the ones to
    edit. *Cranking Fuel Decay (First Attempt)* and *(Repeat Attempt)* aren't used and are at the Debug level now.
  - *After-Start Enrichment Coolant Multiplier (Repeat Start)* was described as never used. It is used.
- **New: 12 more 2022+ WRX ROMs.** USA: LHBHE00B and LHBHE00C (2022), LHBKC30N and LHBKC50M (2023), LHBT120b and LHBT120c
  (2025), LHBT210U (2026). Australia: LHBH900D and LHBHB00E (2022), LHBKC40P (2023), LHBT110d (2025), LHBT210W (2026).
  Definitions and SUBUDS logging for each, not tested on a car. LHBP300d is now listed as a 2024 Australian car.

## v0.9.13-beta (2026-12-30)

- **New ROM: LF9G100T**, the newest calibration for the 2020 USA WRX 6MT. It has the same tune as LF9G003T with newer software. RomRaider
  and EcuFlash definitions, and SUBUDS logging with trouble codes and learned values.
- **LF9L000E** is the newest calibration for the 2021 USA WRX 6MT. It was listed as "not confirmed"; the definitions and the
  ROM list have its details now.
- `DIT_Logger_SUBUDS.xml`: parameter descriptions no longer repeat themselves, and the two that still mentioned the logging patch
  are fixed. If you use this file, replace it to log an LF9G100T. Nothing else in it changed.

## v0.9.12.1-beta (2026-12-27)

- **Fixed: Low Voltage Idle-Up Idle Speed Minimum** showed about 13 rpm instead of 837.5 rpm on 164 ROMs (139 in the 2.0 /
  FA24 Early file, 25 on the 1.6). **If you changed it, set it again with the new files.** A normal idle speed typed in with the old ones
  could have been stored as a minimum of up to 3,187 rpm for when the battery voltage is low. The ROM's own value was never
  wrong, only the way it was shown. Reported by Reokov.
- **2013-2015 Forester XT:**
  - The three *Tip-In Retard Class* throttle tables, and *Transient Fuel Throttle-Rate RPM Multiplier* on the USDM ROMs, showed
    their engine speed axis as 0 to 47 rpm. It is 0 to 6,000 rpm.
  - *HPFP Feedforward Command* had the wrong name: it is the torque monitor's copy of a requested torque map. It has its right name
    now, and the other monitor copies are there too. If you change a requested torque map, change its "(Monitor)" copy to match.
    If you changed the old table as a pump command, set it back.
  - *Cruise Maximum Speed (mph Meter, Meter Cruise Option)* was the set speed step per press. The other step and speed difference
    tables are added.
  - *Requested Torque Limit by Gear* was missing on the ROMs that have it. Two torque model filter tables I couldn't confirm are
    gone from the two Japanese-market ROMs.
- The step size of idle speed settings is now one count (12.5 rpm).

## v0.9.12-beta (2026-12-24)

- **Fixed: cranking fuel on the 1.6 DIT and FA24 Early (Ascent, Legacy and Outback XT).** The ECU has two sets of cranking
  fuel tables, and on these cars the names were on the set it doesn't use. If you changed *Cranking Fuel (First Attempt)*,
  *(Repeat Attempt)*, their decays or the Secondary copies there, the change did nothing: make it again in the table that
  has the name now. On the 2.0 DIT they were right already. The set that isn't used is called "(Alternate Set, ...)" on
  every ROM and shows at the Debug level (it was "(Stall Window, ...)"). On the 2020-2022 Legacy and Outback XT,
  some cranking tables also pointed at the wrong data.
- **Fixed: Ignition Timing Per-Cylinder Trim Enable** pointed at the switch next to it on 72 ROMs (56 in the 2.0 / FA24
  Early file, 16 on the 1.6). If you changed it, set it back and check it again.
- **More fixes:**
  - *Target Rail Pressure (Combustion Mode 1, ...)*: on 14 Ascent ROMs the two tables are chosen by idle mode, so they are
    named that way now. Neither is a fallback.
  - The *(Alternate, ...)* A/C idle air tables are the ones in use on the 2.4 Ascent, Legacy and Outback and on seven
    2015-2017 2.0 Legacy and Outback CVT ROMs. The user levels and descriptions now match.
  - *After-Start Enrichment Coolant Multiplier (Repeat Start)* and the low-voltage idle threshold by alternator command
    were marked unused. Both are used.
  - Charging Feedback Minimum RPM on AV9D100E.
- **New settings, about 290 more entries per ROM** on the 2.0 DIT, 1.6 DIT and FA24 Early definitions:
  - **AVCS:** when the cams are parked (idle, fuel cut, coolant, time after start), minimum cam targets and the disable
    switches.
  - **Catalyst heating:** entry conditions, how long it lasts, and the rpm, torque and time windows for its fueling.
  - **Idle:** speed feedback and learning limits, minimum idle speeds with the A/C on, and the low-voltage idle-up.
  - **Knock:** where and when the DAM learns, its step counts, and the key-on reset and relearn conditions.
  - **Misfire monitor:** its thresholds and operating windows (Diagnostics, Monitor Thresholds).
  - **Fail-safe torque cut:** the rpm, speed and manifold pressure limits.
- **2013-2015 Forester XT: about 190 more entries per ROM.** New are the cranking fuel tables on every ROM, AVCS feedback,
  the throttle opening maps, target torque and torque limits with their monitor copies, cruise speeds, surge damping
  and post-start idle air. *Closed Loop Target Override* is **Fuel Target (Aggressive Throttle)** here too, the surge
  damping tables split at 3,000 rpm (the names said 1,800), and a few wrongly named tables have their right names.
- **New: 1.8 DIT, Japanese market (CB18), first release.** RomRaider definitions for 25 ROMs (software dates 2020 to 2025,
  calibration IDs ADEI…, ADEJ… and ADEK…), in one file, `CB18DIT_RomRaider.xml`: about 2,000 entries and 356 trouble
  codes each. They cover timing, knock, boost, torque and its monitor, injection, lean combustion, the NOx catalyst,
  EGR, cams, fuel cut, idle, idle stop and component protection. RomRaider corrects the checksum itself. RomRaider only:
  EcuFlash can't open ROMs of this size. Not tested on a car.
- **New: CB18 logger, experimental.** `CB18_Logger_SUBUDS_Experimental.xml` logs up to 130 parameters over SUBUDS on a stock
  ROM, with trouble codes and learned values (RomRaider 1.2.0 or later). Every value was read from the ROMs and none has
  been checked on a car.
- **2022+ WRX, 2023+ Ascent and Legacy / Outback XT (RH850): about 300 new entries per ROM**, 1,590 to 1,673 now. Most are
  cruise control, the torque monitor and its limits, closed-loop fueling, decel fuel cut staging, injection timing and split,
  tip-in fuel, idle airflow, timing retards and the radiator fan.
- **RH850 names cleaned up.** Around 130 tables that were called "Alternate", "Mode 1", "Set 2" and the like now say when the
  ECU uses them: "(MT or In Gear)", "(A/C On)", "(First Warm-Up)", "(2 Injections)". Every table and axis has a unit and
  every table a description. Where I couldn't work out the real scale, the unit says "ECU counts".
- **RH850 corrections:**
  - *AVCS Activation Delay (Current Coolant)* was named wrong. It is a fuel rail pressure: **Start Rail Pressure Threshold
    (Coolant)**. *Start Sequence Delay* is one too: **Start Sequence Minimum Rail Pressure**.
  - Manual cars use **Transient Fuel Throttle-Rate Gain (Main)** (was *Alternate A*), not the table the old description
    pointed at.
  - The idle state groups: a manual car always uses the "(MT or In Gear)" tables, in neutral too.
- **Tuning guide refreshed** for the current definitions (docs/guide): the transmission torque limit that holds the
  manual cars at the stock peak until raised (chapter 5), tip-in torque shaping and its gear factors (10.2),
  stationary over-rev protection and gear detection (9.6), the aggressive-throttle fuel target (6.5), knock channels,
  background floor and the DAM key-on reset (7, 16), surge damping arming (10.3), the decel fuel cut settings (10.5),
  cruise set-speed tables (10.9), radiator fan and charging (10.12), the torque monitor cross-check switch (1.7) and
  the 1.6 multi-injection tables (1.10). Every screenshot is re-rendered. The cranking fuel, catalyst heating and A/C idle
  air parts follow the fixes above.

## v0.9.11-beta (2026-12-21)

- **New settings**, on the 2.0 DIT, 1.6 DIT and FA24 Early definitions:
  - **Cruise control:** the set-speed step per press and while a switch is held, the stepped set-speed mode, the
    minimum set speed, the speed window in which cruise can be engaged, the cancel speed with the meter cruise
    option, a pedal-equivalent limit by speed, how fast the target follows a raised set speed, the ramp while
    coasting down and the first-press offsets, and the default runaway-acceleration threshold (Vehicle Functions,
    Cruise Control).
  - **Knock:** the background floor per cylinder and channel (Knock Detection), the per-channel knock switches, and
    the surge damping trigger times.
  - **Idle:** alternate idle speed targets for post-start and warm-up drive-off (Debug).
  - More exhaust temperature model tables (standstill high-load versions).
- **1.6 DIT:** the multi-injection settings (pulse count, angles and split shares).
- **FA24 Early:** wastegate position on mode change; the CAN torque pairs are named by EGR instead of DAM.
- **Checksum:** every ROM in the RomRaider files now carries RomRaider's checksum element, so RomRaider corrects the
  checksum when you save (RomRaider 1.1.1 or later, with the checksum folder next to the definition file).
- **Debug descriptions** now read the same on every ROM.

## v0.9.10.1-beta (2026-12-20)

- **Renamed:** *Closed Loop Target Override* is now **Fuel Target (Aggressive Throttle)**. It's the closed-loop fuel
  target used for an aggressive-throttle run, from a fast stab at the pedal (or the pedal held high while the car isn't
  gaining speed) until the pedal is released, and only where it is richer than the open-loop target. Thanks to the
  tuner who explained it; the description now says what selects it.
- **New settings** for that state, on the 2.0 DIT, 1.6 DIT and FA24 Early definitions:
  - Aggressive Throttle Entry Threshold and Entry Time, Exit Threshold and Exit Time (Fueling, Closed Loop). The same
    state also selects Injection Timing (High Pedal).
  - High Pedal Tip-In Hold Time and Confirm Time (AVCS, next to High Pedal Tip-In Rate Threshold), shared with the
    high-pedal cam targets.
  - The fuel target's coolant window and minimum DAM.
- **Fix:** FA24 Early *High Pedal Exit Threshold* pointed at a different latch's threshold; it now points at the right
  one.

## v0.9.10-beta (2026-12-16)

- **ECU IDs:** every RomRaider and EcuFlash definition now carries its ECU ID in the ROM ID block.
- **New settings**, on the 2.0 DIT, 1.6 DIT and FA24 Early definitions:
  - **Stationary Over-Rev Protection** (Torque Limits): with the car standing still and the pedal pressed, four rpm
    bands each have a time limit; once one runs out, fuel is cut above the cut rpm until the pedal is released or the
    car moves. Also the speed-signal checks it uses.
  - **Gear Detection** (Sensors): the rpm-per-km/h window for each gear on manual calibrations, plus the minimum
    speed and the confirm times. Every gear-based table uses the gear found here, so move the windows after a
    final-drive, gearbox or tire size change.
  - **Target Torque Rise gear factors** (Requested Torque): a per-gear multiplier on each rise stage, the
    conditions that switch the factors on (speed, torque margin, manifold pressure, pedal, delay), and the low-speed
    limit below which the torque request is not shaped.
  - **Transmission Torque Limit** (Torque Limits): the torque cap used on CVT calibrations when the transmission
    reports a fault or its torque message is missing, the manual fail-safe cap, and the manual per-gear limit.
- **Fixes:**
  - FA24 Early: the Idle Base Air tables were labeled one mode off; they're renamed to the right modes.
  - FA24 Early: *Exhaust Cam Coolant Offset 2A (High Pedal, Altitude)* was the high-pedal exhaust cam target map.
    The intake and exhaust cam targets (sets 1 to 3), their ceilings and offsets are now defined under their right
    names.
  - 1.6 DIT (LV3C): *Injection Timing Additive Multiplier* was a different table on these calibrations and is
    removed.

## v0.9.9-beta (2026-12-15)

- **Radiator fan**, in its own folder (Vehicle Functions // Radiator Fan; Charging keeps its own):
  - On every 2.0 DIT, 1.6 DIT and FA24 Early definition: the fan control strategy (relay stages or duty), coolant
    thresholds, stage grids by speed and A/C, speed bands, lift-off cooling, the stage 2 delay, and the
    driving-condition limits that pick between the two coolant threshold sets.
  - Duty-controlled fans: duty thresholds and levels. The FA24 Early duty curves were mislabeled and are renamed
    (Normal, Meter Value High, Alternate, High Load).
  - Renamed: *Radiator Fan Duty (Coolant, CAN 0x282 Value High)* is now *(Coolant, Meter Value High)*, and *Radiator
    Fan Duty (A/C, CAN 0x280 Value)* is now *(A/C)*.
  - 2020+ 2.0 DIT and FA24 Early: the fan demand model (demand from intake air and oil temperature, a speed factor,
    rise and fall rates) and the stages or duty it requests.
  - FA24 Early: the High Load fan set's switch-on load, delay and release settings. As calibrated, it is never
    switched on.
- **Decel fuel cut**, on every 2.0 DIT, 1.6 DIT and FA24 Early definition:
  - entry and re-entry margins and the minimum time after start;
  - resume rpm adders (A/C, fast rpm drop) and the low-speed threshold;
  - staging rpm bands and the cruise hold;
  - the timing retard during and after the cut, and on resume.
  - The "Alternate Set" staging tables are the CVT's normal staging tables. They're renamed *Decel Fuel Cut Staging
    Time (CVT, A/C On / Off)* and now show on CVT calibrations.

## v0.9.8-beta (2026-12-13)

- **New setting: DAM Key-On Reset Enable** (Ignition Timing, Knock Control, level 4) on every 2.0 DIT, 1.6 DIT and
  FA24 Early definition. When it is on (1), each key-on puts DAM back to DAM Initial Value if DAM is at or above it,
  clears the fine knock learning, and lets DAM relearn faster for a short while. Set it to 0 to keep the learned DAM
  and fine knock learning from one drive to the next. It is on in most calibrations and off in some Levorg 1.6 ones.
  The ECU only accepts one exact value as on, so enter 1 or 0. A/F learning and the resets after clearing codes or
  after a cam/VVT fault are not affected.
- **FA20 Early (2013–2015 Forester XT):** the Knock Window Overlap Margin tables are named by cylinder ("Event 1–4" is
  now "Cylinder 1–4"), like the other DIT definitions.

## v0.9.7.3-beta (2026-12-11)

- **RH850 logging (2022+ WRX, 2023+ Ascent and Legacy / Outback XT): 27 new parameters, 124 in all.** The ECU's own
  diagnostic list leaves out most of what a tune is checked with, so these come from the ECU's working values, at
  each ROM's own address: knock correction advance, knock control state, fine learning cell, base timing, timing
  target, fired timing, combustion mode, target boost (table), boost error, boost control pressure, wastegate
  feed-forward, closed-loop target / measured lambda / lambda error, open-loop target, filtered wideband lambda,
  injector pulse width and latency, fuel rail pressure (control), target torque, requested torque after limits, boost
  target torque, full-load reference torque, engine load, gear, EGR rate and idle speed error. 22 cover all 36 ROMs;
  six are missing on some ROMs, mostly the 2022 WRX. Not yet logged on a car.

## v0.9.7.2-beta (2026-12-11)

- **Fixed: the same garbled sentence on the RH850 files** (2022+ WRX, 2023+ Ascent and Legacy / Outback XT). The Knock
  Background Window Step descriptions in `FA24DIT_RomRaider.xml` and the two FA24DIT base EcuFlash files now read
  "does not read as knock", as the other definitions have since v0.9.7.1-beta. Nothing else changed.

## v0.9.7.1-beta (2026-12-11)

- **New ROM: LHBK230G (2023 Outback XT, CVT)**, in the `FA24DIT_*` files. It was read from a car with FastECU. Its
  layout is the same as LHBK230H's (1,271 tables, 311 DTCs), and the only calibration difference is one value pair
  that isn't defined. The ECU refused to hand out two small blocks that aren't calibration, so a read of this ECU is
  for editing definitions and viewing, not for flashing back.
- **Knock tables are named by cylinder** on the 2.0 DIT, 1.6 DIT and FA24 Early definitions. "Event 1–4" is now
  "Cylinder 1–4": the ECU numbers its knock events through the firing order 1-3-2-4, so the event number is the
  cylinder. The two knock threshold sets are renamed "Full Window" → **Extended Window** and "Short Window" →
  **Standard Window**. Values, addresses and units are unchanged; each description notes the old name, so edits
  carried over from an older definition can still be matched.
- **Fixed: a garbled sentence** in the Knock Background Window Step descriptions ("does not yet known as knock" now
  reads "does not read as knock").
- **Imperial EcuFlash files** label the fuel injector reference pressure 43.5 psi (it read 0.3 MPa). Metric is
  unchanged.

## v0.9.7-beta (2026-12-10)

- **New switch: Torque Monitor Cross-Check Disable** (Torque Limits & Engine Protection, level 1), on every 2.0 DIT,
  1.6 DIT, FA24 early and Legacy XT definition. The ECU checks Requested Torque and the other torque tables against
  their Monitor copies; if you change a main table without the matching Monitor table and the two differ by more than
  about 0.05 Nm, it can latch a torque fail-safe (target torque cut to about zero) until the next restart. Turn the
  switch on to skip that check, or keep each Monitor table identical to its main table. The ECU's processor, memory
  and supervisor self-checks feed the same fail-safe and have no switch; they are not affected by table edits.
- **No EcuFlash for the RH850 ROMs (2022+ WRX, 2023+ Ascent and Legacy / Outback XT).** EcuFlash has no memory model
  for these 4032 KB ROMs, and the 3 MB copy was only a workaround, so I no longer offer it: `tools/ef_view.py` and
  `ef_view.ps1` are removed, and the READMEs, the 2022+ WRX guide and the file headers now say to edit these ROMs in
  RomRaider or FastECU. The `FA24DIT_*_EcuFlash.xml` files stay; they are for FastECU, which opens the full ROM. No
  table changed.

## v0.9.6-beta (2026-12-09)

- **SUBUDS is in RomRaider.** The SUBUDS logger protocol is part of RomRaider since **1.2.0** (released 2026-12-09), so
  `logger/DIT_Logger_SUBUDS.xml` works with a stock RomRaider download. No more test builds from my fork; if you used
  one, switch to 1.2.0, which has everything they had. The READMEs, the logger guide and the tuning guide now point
  there.
- **The logging patch is retired.** SUBUDS logs the same extra values (and every trouble code and the learning tables)
  on a stock or tuned ROM without changing it, so the patch is gone: `tools/logpatch/` (the patch tool and its 256
  specs) and the four `*_LogPatch*` logger files are removed, and the ROM lists lose their Logging patch column (every
  ROM in them logs through SUBUDS). A ROM you already patched runs as before and logs with SUBUDS and the stock files
  like any other. If you still need the patch, it's in v0.9.5.1-beta.

## v0.9.5.1-beta (2026-12-09)

- **Fix: 2022+ WRX, 2023+ Ascent and Legacy / Outback XT folders.** v0.9.5-beta renamed three folders, but these
  definitions kept the old names for part of their tables, so each of those folders appeared twice. Start Sequence &
  Catalyst Heating, Base & Primary Timing and Charging & Radiator Fan are now single folders here too, and Base Timing
  (Pedal Released) sits under Idle & Closed-Pedal Timing like the other pedal-released timing tables.
- **2022+ WRX, 2023+ Ascent and Legacy / Outback XT: levels match the other definitions.** Every intake and exhaust
  cam target (high-pedal and altitude versions included) and Closed Loop Target Equivalence Ratio A / B are now at the
  beginner level; Injection Timing (TGV Open / Closed) is at the intermediate level.

## v0.9.5-beta (2026-12-09)

- **Primary Ignition maps moved to Ignition Timing → Base & Primary Timing, at the beginner level.** The four Primary Ignition
  tables (TGV open / closed, AVCS active / inactive) were under Torque & Throttle → Torque Model and only visible at
  the higher user levels. They are the knock-limited side of the timing: the ECU fires the lower of Base Timing (with
  its compensations) and Primary Ignition plus the knock correction advance and fine learning. In stock, Primary
  Ignition is the lower side at high load, so Primary Ignition together with Knock Correction Advance Max is what sets
  wide-open-throttle timing. They now sit right after the four Base Timing maps, visible at every user level, in the
  2.0, 1.6, Ascent and Legacy / Outback XT definitions (RomRaider and EcuFlash). Atlas calls these
  "Ignition → Primary".
- **Folders and user levels reorganized.** The same layout applies to every definition (2.0, 1.6, Ascent and
  Legacy / Outback XT, 2014–2015 Forester XT, 2022+ WRX; RomRaider and EcuFlash):
  - Calibration switches now sit with the tables they switch, not in a separate switches folder. EGR Enable is under
    EGR, visible at the beginner level. The pedal-released timing, alternate open-loop map, AVCS-not-ready VE,
    multi-injection and target-torque switches sit next to their tables.
  - Trouble-code limits sit with their system: P0087 / P0088 with rail pressure, P0244 with the wastegate.
  - Overboost Limit / Margin / Delay and the target-boost IAT and baro compensations are in Boost Targets. The
    wastegate-duty compensations are in Wastegate Duty.
  - Ignition Efficiency vs Retard sits next to Torque Reduction Spark Retard. The Base Timing DAM Blend tables are
    in Timing Compensations. The start spark targets are with the start sequence.
  - The knock torque cap settings sit with the knock torque cap maps, and the fault throttle limits sit with the
    fail-safe rev limits. Idle-air request tables are in Idle Airflow.
  - Renamed folders: Base & Primary Timing, Start Sequence & Catalyst Heating, Charging & Radiator Fan. Tables inside
    a folder are in a tidier order.
  - Levels: all intake and exhaust cam targets and all four Closed Loop Target maps are now at the beginner level.
    Injection Timing (Single Injection / High Pedal) and Volumetric Efficiency are now at the intermediate level.
- **Clearer names for 31 tables.** These names carried internal state numbers or flags. They now say when the table
  is used:
  - Knock: FBKC Retard Step (Knock), (Knock, Alternate), (Secondary Knock), (Secondary Knock, Alternate), and
    FBKC Recovery Step (Knock-Free).
  - Cruise: Cruise Speed Error Gain (Accelerate Tap), (Coast Tap), (Accelerate), (Coast).
  - Misfire: Misfire Threshold A / B and their coolant multipliers, (Transmission Signal A) and (Transmission
    Signal B).
  - Fueling: Event Fuel Adder Initial Hold and Decay Step, each in a plain version and an (AT/CVT, Modes 6/8)
    version, plus Start Injection Angle (Cranking Phase) and Purge Rate Limit (Idle, Input Off).
  - Idle: Idle Air Target-Change Feed-Forward (AT/CVT, Modes 6/8).
  - Radiator fan: Radiator Fan Duty (Coolant, Driving Condition).
  - Cams: Intake / Exhaust Cam Target Ceiling (Oil Temp Low / Mid / High).
  The tables and values are unchanged; only names, folders and levels moved. A tune saved by table name in another
  tool will need these tables picked again.

## v0.9.4-beta (2026-12-08)

- **New: 27 more Ascent and Legacy / Outback XT ROMs (FA24 Early), and AV9D100E.** Every Ascent and Legacy XT
  calibration I hold now has definitions (RomRaider and EcuFlash): the 2019–2022 Ascent (LT8D510A, LT8D600A,
  LT8DA00A, LT8DB00A/01A/02A, LT8F101C, LT8F600C/601C/602C, LT8H100D, LT8H601D/602D, LT8J501F/502F) and the
  2020–2022 Legacy / Outback XT and Outback Wilderness (LG7D900B/901B/902B, LG7F600F/601F/602F,
  LG7G500G/501G/502G, LG7G500H/501H/502H). These include the dealer-update calibrations that Subaru bulletin 09-117-24
  lists, and the 02 revisions, which are newer; ★ moved to those. The lists were ported from the closest supported
  builds, and every entry of those builds is placed (a few dozen are read by code the port did not see; they were
  placed by hand and checked against the reference builds' code). The Ascents get the logging patch, and all 27 are
  in `DIT_Logger_SUBUDS.xml` with Read Codes and Learning Table Values, including the learned cam rest positions. AV9D100E (a 2.0 build of unknown model and year) gets definitions with
  its own trouble-code list, the logging patch and SUBUDS; its 995 tables were each placed from its own code (this
  build has fewer tables than the 2015 WRX builds, so its list is shorter). Where its tables work differently they
  have their own names: knock thresholds by rpm only ("Knock Threshold (…, by RPM)"), and cruise maximum and
  minimum speeds by meter code, with no separate km/h and mph tables. Checked in an emulator on each ROM's own code,
  including the twelve update-file images, which carry no boot block of their own; not yet tried on a car.
- **SUBUDS: learned cam rest positions for every ROM.** Learning Table Values now shows the four learned cam rest
  positions on the 2021 Ascent, the 2020–2021 Legacy / Outback XT (LG7D430B, LG7D501B, LG7F300F, LG7F301F) and
  AV9D100E too, which had them left out; every ROM in `DIT_Logger_SUBUDS.xml` now has them. Each was checked by running the ROM's own
  reset in an emulator.
- **Fix: Ascent and Legacy XT RomRaider sections.** Six to ten 2.0 tables (catalyst heating coolant limits, boost
  feedback activation, overboost limit, the Intelligent-mode TGV torque thresholds, and on the Legacy XT a few more)
  came through from the 2.0 base at 2.0 addresses, which hold other data in these ROMs. They are gone; nothing the
  Ascent / Legacy XT lists define changed.
- **RomRaider definitions: table sizes from the base.** A ROM's section no longer repeats the size of a table its
  base already gives; RomRaider reads the same tables and values as before.
- **SUBUDS: 2020–2021 Legacy / Outback XT.** The four Legacy / Outback XT ROMs (LG7D430B, LG7D501B, LG7F300F,
  LG7F301F) are now in `DIT_Logger_SUBUDS.xml` (protocol SH725XX). This ECU has no SSM, but it answers the same SUBUDS
  requests as the Ascent, so it gets the Ascent's 75 parameters (stock values, knock, timing, boost and electric
  wastegate, torque, throttle model, cams, injector pulse), Read Codes, and Learning Table Values (fine learning knock
  correction, A/F learning, DAM). Each address was matched to the Ascent's through the two builds' code and read back
  through each ROM's own code in an emulator; not yet tried on a car.
- **LV9H000D (2015 USA WRX, early build): logging patch and SUBUDS.** The last 2.0 ROM without a logging-patch spec
  now has one (`tools/logpatch/specs/logpatch_LV9H000D.json`), and it is in `DIT_Logger_SUBUDS.xml` with Read Codes
  and Learning Table Values. Every supported 2.0 and 1.6 ROM now has both.
- **2013–2015 Forester XT: learned-value ranges.** This ECU fixes its knock and A/F learning ranges in its software
  rather than the ROM, so `DIT_Logger_SUBUDS.xml` now lists them for each Forester XT ROM. RomRaider builds with the
  newest SUBUDS changes label the Learning Table Values rows and columns with them (rpm and g/rev) instead of
  numbers; older builds ignore them.

## v0.9.3-beta (2026-12-07)

- **New: 2013–2015 Forester XT (FA20 Early, SH7059 ECU).** First definitions for the older 1.5 MB ECU in the
  2013–2015 Forester XT: 20 ROMs (USA, Europe / General and Japan), in RomRaider (`FA20_Early_RomRaider.xml`) and
  EcuFlash (`FA20_Early_*`, imperial and metric). About 500–600 entries per ROM, each placed from the ROM's own
  code: the core tuning tables, about 50–70 single values and switches (rev limit, injector scaling, boost and
  overboost limits, knock control limits ...) and a switch per trouble code; names, folders and user levels follow
  the 2015+ definitions. RomRaider corrects the
  checksum on save; after editing in EcuFlash, fix it with the checksum tool, which now handles 1.5 MB ROMs. Not yet
  tested on a car. The release zips have a new `FA20_Early/` folder.
- **2013–2015 Forester XT: logging.** The 20 Forester XT ROMs are in `DIT_Logger_SUBUDS.xml` (protocol SH725XX):
  the 46 stock parameters plus the 24 extra values the 2015+ cars get (knock, timing, boost, torque, rail pressure,
  closed-loop fuelling, throttle model and cam targets), Read Codes, and Learning Table Values (fine learning knock
  correction, A/F learning, DAM, cam rest positions; the bands are numbered, as this ECU's ranges are fixed in its
  software). The closed-loop A/F correction is a parameter of its own on this ECU, **A/F Correction (Closed Loop)
  (SH7059)**. New `FA20_Early_Logger.xml`: the stock SSM parameters and this ECU's 144 SSM trouble codes, plus 30 OBD
  parameters. The Forester XT RomRaider file now tags its axes for live values (Overlay Log). Every address was
  checked by running each ROM's own code in an emulator; not yet tried on a car.
- **2022+ (RH850): sensor scalings.** The 2022+ RomRaider and EcuFlash definitions now have the sensor conversions
  the 2015-2021 ones have, read from this ECU's own code, in all 35 supported ROMs (Sensors / Sensor Scaling & Limits):
  - coolant, oil and both intake air temperature sensor curves (Sensor Voltage axis);
  - charge air cooler temperature sensor curves (bank 1 and 2), identified from what the ECU reports in OBD PID 0x77;
  - exhaust gas temperature sensor 1 and 2 curves (OBD PID 0x7C), at the Debug level: no supported ROM has the
    sensors fitted;
  - barometric sensor multiplier and offset; rail pressure sensor gain, zero-pressure voltage and maximum, and the
    gain and zero-pressure voltage of the sensor's second signal (B, reported as fuel rail pressure B);
  - wastegate position sensor zero voltage, gain and offset (the position the ECU reports in OBD PID 0x72);
  - the missing sensor circuit voltage limits: P0113, P0117, MAP P0107/P0108 and MAF P0102/P0103.
- **SUBUDS logging: one logger protocol per ECU family.** `DIT_Logger_SUBUDS.xml` now has a protocol **SH725XX**
  (2.0, 1.6 and 2019-2021 Ascent) and a protocol **RH850** (2022+ WRX, 2023+ Ascent and Legacy / Outback XT) instead
  of one SUBUDS protocol, as the RomRaider maintainers asked: each family keeps its own parameters, so the RH850
  parameters now use RomRaider's standard Logger IDs too (Engine Speed P8, Coolant Temperature P2 ...), and the
  2022+ RomRaider definitions tag their axes with those IDs. Choose SH725XX or RH850 under Settings → Logger Protocol;
  the RH850 no longer needs its module ticked by hand. This needs the new
  [subuds-protocols-3 test build](https://github.com/Jengacat/RomRaider/releases/tag/subuds-protocols-3), which also
  has Read Codes and Learning Table Values over SUBUDS; earlier test builds can't connect with either protocol. Saved logger
  profiles for the 2022+ cars need their parameters picked again.
- **Logger parameter IDs follow RomRaider's standard Logger IDs** where the value has a standard equivalent (Engine
  Speed P8, Coolant Temperature P2, Mass Airflow P12, Feedback Knock Correction E10, Target Boost E6 ...), as the
  RomRaider maintainers asked. RomRaider's live values on table axes and its Dyno and MAF tabs depend on them. Each
  SSM parameter was matched to the standard one at the same SSM address. Nothing else in the logger files changed.
  Saved logger profiles need the renamed parameters picked again.
- **Live values on table axes in RomRaider.** RPM, coolant, intake air temperature, airflow, pedal, throttle,
  manifold and barometric pressure, vehicle speed, DAM, battery voltage, oil temperature, injector pulse width, rail
  pressure, target torque and boost axes now name the logger parameter that feeds them. With **Overlay Log** ticked,
  RomRaider's editor marks the breakpoint the engine is at while you log. 2.0, 1.6 and 2019-2021 Ascent / Legacy /
  Outback XT: the IDs of the stock, logging-patch and SUBUDS logger files. RH850: the SUBUDS file's RH850 parameters.
  An axis is tagged only where its unit matches the logger parameter's first unit. Nothing else in the RomRaider files
  changed.
- 2022+ WRX, 2023+ Ascent and Legacy / Outback XT: the two charge-control-after-start tables (Charge Control Delay
  After Start and Charge Control Charge After Start) have fuller descriptions, matching the 2019-2021 Ascent and
  Legacy / Outback XT.

## v0.9.2-beta (2026-12-01)

- **Smaller RomRaider files, same tables.** Each RomRaider file now has a middle base: the tables most code builds
  define the same way are written once, and each build lists only their addresses. FA20DIT 43.6 → 29.4 MB, FB16DIT
  16.3 → 10.5 MB, FA24DIT 30.5 → 15.6 MB. Still one file per family, nothing extra to download. Checked with
  RomRaider itself: every supported ROM (279) loads with identical tables, values, axes, units, user levels and
  descriptions.
- The README, tuning guide and release notes no longer say the definitions are untested on a car: they are in use.
  Caveats about specific features that haven't been tried yet stay where they apply.

## v0.9.1-beta (2026-12-01)

- **Release zips by tool** (from v0.9.1): `EcuFlash-Imperial`, `EcuFlash-Metric`, `RomRaider`, `Logging` and
  `Universal`, each with a folder per ECU family: `FA20DIT/` (now also the 2019–2021 Ascent and Legacy / Outback XT,
  which share its files), `FB16DIT/` and `FA24DIT/` (RH850). Universal keeps this repository's layout. The logging
  patch is no longer in any zip: SUBUDS logs the same parameters, trouble codes and learned values on a stock ROM.
  The patch and its specs stay in the repository for now.
- **No ECU memory addresses in table names or descriptions** (reported by reokov). Axes that carried a RAM variable
  are now plain names (Selector, Start Type, Throttle Request, Required Throttle Area, and two inputs marked
  unidentified); the cam target ceiling tables drop their breakpoint location ("Intake Cam Target Ceiling (Oil Temp
  Mid)"); about 120 descriptions lose a leftover location or build note. Only the names changed: the tables and their
  addresses are the same. The release now refuses to publish if one comes back.
- **Charging control on every ROM** (reokov's check):
  - The 2017+ charge-control start tables are now on LF9D050h (Charge Control Delay After Start (SOC, Battery
    Sensor)) and the 2021 Legacy / Outback XT, LG7F300F and LG7F301F (that table and Charge Control Charge After
    Start (SOC)).
  - **Battery Capacity** is now on the early 2014–2015 ROMs (LV9N…, LV9H000D), 20 builds.
  - Those early builds have no Battery State of Charge Reset Value or Battery Temperature Sensor Scaling in their
    code, so those two stay off them.
- **New ROM: LF9B002U** (Levorg 1.6, 2 MB ECU; model year and market not confirmed), from a submitted read. It runs
  the same code as LF9B003U, so its definition (1341 entries, 228 trouble codes) comes from LF9B003U's, every entry
  placed in its own ROM. It has a logging-patch spec and is in `DIT_Logger_SUBUDS.xml` (ECU ID B200A13107). Not tried
  on a car yet.
- **Trouble codes over SSM are complete** (`FA20DIT_Logger*.xml`, `FA24_Early_Logger*.xml`). RomRaider never read the
  last code in a logger file's DTC list (in RomRaider 1.1.1 too), so P013A was never checked; every list now ends with
  a placeholder entry, so every real code is read. The stock file adds P0140 (2019+ ROMs): 157 codes, the most a stock
  ROM's SSM can reach (the other 35 status bytes have no SSM entry in any of the 253 2.0 / 1.6 ROMs checked). Where a
  code differs between ROMs at one position, the name now says which ROMs have which, e.g. "(P226B on 2019+ ROMs)".
- **The logging patch now shows every trouble code.** Each of the 234 2.0 / 1.6 specs points 70 more unused SSM entries
  at the trouble-code bytes a stock ROM can't reach, so `FA20DIT_Logger_LogPatch.xml` shows all 231 codes in the 2.0
  and 1.6 code lists. Re-patch your ROM with the new spec to get them; an older patched ROM still logs as before but
  shows only the stock codes. Checked on every spec's ROM, and in an emulator running the ECU's own code.
- **Read Codes and Learning Table Values over SUBUDS** on the SH-ECU ROMs (`DIT_Logger_SUBUDS.xml`), for a RomRaider
  build that has them (my fork, newer than the subuds-22plus-update-2 test build; not released yet):
  - Read Codes asks the ECU for its trouble codes with one standard UDS request on a stock ROM: no patch, every code
    the ECU has set, shown as pending or stored. The file lists 253 codes (every code in the 2.0, 1.6 and Ascent code
    lists); the same list works on every ROM.
  - Learning Table Values shows the whole fine learning knock correction table (35 cells, 7 rpm x 5 load bands), the
    A/F learning table (10 cells, 2 rpm x 5 load ranges), DAM and the four learned cam rest positions, read from the
    ECU's memory. With your ROM open in RomRaider's editor, the rows and columns show its rpm and load ranges. Where
    each ROM keeps these was checked by running each of the 239 ROMs' own code; the 2021 Ascent (LT8H300D) shows
    everything but the cam positions.
  - Not tried on a car yet.
- Learned values on the RH850 ROMs (`FA24DIT_*`): the SUBUDS logger file now lists where every 2022+ WRX, Ascent and
  Legacy / Outback XT ROM keeps its fine learning knock correction (the 20 cells this ECU uses: 4 rpm x 5 load), DAM,
  A/F learning (10 cells) and the four learned cam positions, for a RomRaider build with Learning Table Values over
  SUBUDS. The RH850 definitions gain the A/F learning boundaries (LTFT RPM Range Boundary and LTFT Load Range Boundary
  1-4, Fueling - Closed Loop & Fuel Trims), which that view uses to label its A/F cells.
- First car read with FastECU's 2.5 MB protocol: a 2020 USA WRX 6MT (LF9G002T), complete (2,621,440 bytes, valid
  checksum) and identical to the reference copy. README updated.
- ROM lists: every 2.5 MB ROM is now marked "(2.5 MB ECU)" (31 were missing it). All 2014–2018 ROMs are 2 MB and all
  2019–2021 ROMs (Ascent and Legacy / Outback XT included) are 2.5 MB.
- README: "Reading your ECU" rewritten around what reads which ECU: a table of the three ECUs (2 MB, 2.5 MB and the
  2022+ RH850) with the size of a complete read and the tool for each. FastECU 0.1.0-beta.7 reads the 2.5 MB and RH850
  ECUs (read-only; not run on a car yet). The 2022+ WRX guide says the same.
- README: the "Fix the checksum before every flash" section is gone. Each editor's section says whether it fixes the
  checksum on save, Known issues says when to run the checksum tool, and the commands are in the
  [tools README](tools/README.md#checksum).
- **The RomRaider definitions now correct the checksum when you save.** What used to be the `_Checksum` files are now
  the regular ones: `FA20DIT_RomRaider.xml`, `FB16DIT_RomRaider.xml` and `FA24DIT_RomRaider.xml`, each with the
  `checksum/` folder next to it. They need RomRaider 1.1.1 or later; RomRaider 1.0.0 and 1.1.0 can't open the ROMs
  with them. The separate `…_Checksum.xml` files are gone: if you installed one, switch to the regular file.
- **FastECU now corrects the checksum of 2019+ (2.5 MB) ROMs on save.** The EcuFlash files of the 47 2.5 MB ROMs
  (29 2.0, 9 Levorg 1.6, the 9 Ascent / Legacy XT) name FastECU's 2.5 MB protocol as their flash method, so FastECU
  selects it by itself. Before, it picked its 2 MB protocol, said "Bad ROM size!" and saved without correcting the
  checksum. EcuFlash opens, edits and saves these ROMs as before (it isn't expected to write these ECUs).
- README: "Editing with EcuFlash" is now "Editing with EcuFlash or FastECU": how to point FastECU at the files, what
  it does with the checksum, and how to flip DTC and calibration switches in its drop-downs. Tested in FastECU's
  current source on 2 MB, 2.5 MB and Ascent ROMs.
- README: the definitions need RomRaider 1.1.1, which is fully supported. Tested in 1.1.1: opening, editing and saving
  2 MB, 2.5 MB and RH850 ROMs (checksum corrected on save, `checksum.py verify` OK) and the two-cell DTC tables.
- EcuFlash user levels fixed (the 2.0 / 1.6 files, the `FA24_Early` Ascent / Legacy XT files and the RH850 `FA24DIT_*`
  files). EcuFlash counts its levels the other way from RomRaider, so at Beginner the core tables were the ones greyed
  out. Now Beginner shows the core tables (fueling, timing, boost, requested torque, rev limits, throttle maps),
  Intermediate and Advanced add more, and Developer shows everything. FastECU has no user levels and is unaffected.
- EcuFlash file headers reworded.
- Real units on the RH850 ROMs (`FA24DIT_*`): about 125 tables and 30 axes that showed raw numbers now display in
  units. These include the cranking and after-start fuel multipliers and enrichments, the start-sequence, catalyst
  heating, idle state, surge damping and decel fuel cut staging times (in seconds), the TGV air flow limits (g/s),
  wastegate feed-forward and boost feedback (% of wastegate position), the exhaust temperature model filters, DAM step
  gain, the open-loop enrichment cap (as an AFR) and the rail pressure, closed-loop error and target torque axes.
  The calibration switches (Barometric Sensor Enable, EGR Enable, Open Loop Fueling: Use Alternate Map and others)
  are now on/off switches, as on the 2.0 ROMs. About 20 tables keep raw units because I haven't worked out what
  their numbers mean yet: the knock thresholds and a few start, learning and throttle model values.
- Cleaner descriptions everywhere: every table, value and logger parameter description in every definition and logger
  file now explains what the setting does, without memory addresses or notes on how it was found. Debug-level tables
  keep their plain explanation; the technical detail behind them is gone from the published files.
- Every table axis now has a real name (Engine Speed, Ignition Timing, Boost, Throttle Opening and so on). About
  4,000 axes in the 2.0 and 1.6 RomRaider files used to be labelled just "Axis".
- Logger parameters that used to carry an address in their name are renamed: Throttle Signal 2, Throttle or Pedal
  Signal A / B, Closed Loop Lambda, Closed Loop Target (Lambda), Fuel Correction, Knock Module Value A / B, AVCS
  Value 1-4, Long-Term Fuel Trim (Learned Cell) and A/F Learning (Active Cell). The cam advance / retard parameters
  keep their names without the address.
- New: **knock margin terms** on the 2019-2021 2.0 / 1.6 ROMs, the Ascent and the Legacy / Outback XT (5 tables,
  Knock Control). The knock margin index that the knock torque cap's margin trigger watches is Knock Margin Base
  (engine speed x load), less intake air temperature 2, plus a spark term (how far the primary ignition sits above
  the timing ceiling) and an A/F term (richer adds margin), each with its own weight map (0 in stock).
- New: **cam 2 AVCS tables** on 198 ROMs: the four Exhaust AVCS Feedback Oil Factor tables for cam 2 and the two AVCS
  Activation Delay After Start curves for cam 2. Stock data equals the cam 1 tables; until now only cam 1 was editable.
- New: **misfire detection thresholds** on the 2018-2021 2.0 / 1.6 ROMs, the Ascent and the Legacy / Outback XT (22
  tables, Diagnostics > Monitor Thresholds): two threshold sets (A and B) by engine speed and load, each with variants
  for two transmission flags, an alternate and a window map (65535 = no detection), coolant multipliers and a
  learned-value multiplier. The threshold logic is read from the code; that the monitor is the misfire monitor is
  inferred (it compares against a crank acceleration value).
- New: **Knock Event Enrichment** on every 2019-2021 2.0 and 1.6 ROM, the Ascent and the Legacy / Outback XT (5
  tables, folder Open Loop & Enrichment Targets). This is 2019+ code: while one of the knock torque cap's triggers is
  set, the ECU adds fuel from a table by engine speed and load (Trigger A, Trigger B, Margin), then fades it out (Decay)
  or ramps it (Ramp, margin trigger). In stock only Trigger A adds fuel, up to about 39 %. Read from the code: the
  value divides the lambda target by 1 + value / 256, the same 1/256-of-fuel unit as the other enrichments.
- New: **the logging patch and SUBUDS for 135 more ROMs**, 238 in all: every supported 2.0 and 1.6 ROM except
  LV9H000D, and all five 2019–2021 Ascents (LT8D700A and LT8F200C added). 101 of the new ones run byte-identical code to
  a ROM that already had a spec; 32 were moved from a sibling through its address map with a second sibling as the
  cross-check. Every patched image passes the patch tool's checks, and every SUBUDS address was checked in the emulator
  against the ECU's own SSM read (238 images, no mismatches). Not yet run on a car.
- Found: **the 2020–2021 Legacy / Outback XT ECU has no SSM services** (no SSM init or read in its diagnostic service
  table, read in all four ROMs), so the SSM logger files, the logging patch and SUBUDS don't apply to it; log it with
  RomRaider's OBD protocol for now.
- Changed: `make_logpatch.py` accepts a dealer-software image whose only differences from a car read are the reference
  words the ECU uses to skip its background checksum check, or a missing boot block; the patch touches neither.
- Docs: the README says once, in its introduction, that every definition is placed from its ROM's own code.
- Releases are built automatically: dating a version heading in this changelog makes GitHub build the four zips and
  publish the release.

## v0.9.0-beta (2026-11-25)

First public release. Downloads: one zip per ECU family (FA20DIT, FB16DIT, FA24 Early, RH850) on the
[release page](https://github.com/Jengacat/subaru-dit-defs/releases/tag/v0.9.0-beta).

- Docs: the README starts with the quick start, and the ROM lists are sorted by model, year, transmission and market.
  The logging-patch and SUBUDS pages say which ROMs they cover (those marked "yes", plus the RH850 ROMs for
  SUBUDS) instead of "every ROM". The `_Checksum` RomRaider files work with RomRaider 1.1.1, and FastECU's current source lists the 2.5 MB read
  and corrects the 2.5 MB and RH850 checksums (not in a FastECU release yet).
- New: **395 more entries on 37 ROMs** (267 tables, 128 scalars), found by checking every ROM against the others that
  run exactly the same code: when all of them name a table or setting and a ROM's own file didn't, it's added there
  too. Most of them are on the 2019-2020 Ascent (about 40 each: after-start enrichment, catalyst heating, rail
  pressure fallbacks, drive-mode cruise tables), the Levorg 1.6 LF76 ROMs (13-15 each), the knock torque cap on
  LF9D010h / LF9D012h / LG7D501B, and per-cylinder timing trim and knock event settings on LF78002C / LF78002H /
  LF780Z2E / LF79200T. Where the Ascent or Legacy XT only carries an unused copy of WRX boost code, those boost names
  are left out.
- Fixed: on the Ascent and Legacy / Outback XT, **EGR Upstream Pressure Estimate** pointed at the Baro Adder table;
  both are now where the code reads them (the real estimate added on 8 of the 9 ROMs). On LF73100A the Idle Feedback
  Carry-Over Limit tables were swapped (Positive / Negative). On the 2019-2020 Ascent, Catalyst Heating Phase 2
  Injection Angle Base Spark Adder is labelled TGV Normal like on every other ROM with that code.
- Changed: on the RH850 ROMs (`FA24DIT_*`), the rail pressure axis of **Injector Flow Compensation (set 1)** is now
  titled **Rail Pressure (Plus RPM/Load Offset)**, like the other rail pressure axes. Same values; only the title
  changed.
- Changed: **RH850 logging (2022+ WRX, 2023+ Ascent and Legacy / Outback XT) moves to SUBUDS.** The mode-22 lists
  `logger/FA24DIT_LHBKC40M_DIDs.csv` and `_Torque.csv` are replaced by 97 parameters in `DIT_Logger_SUBUDS.xml`, under
  a new module **ECU-RH850** (CAN ID 0x7A2): the values the ECU publishes as data identifiers, read where it keeps
  them, with addresses from each of the 35 ROMs' own identifier tables (the CSVs held the 2023 ROM's only).
  Snapshot copies are left out. Needs the SUBUDS build subuds-22plus-update-2 or later; subuds-test-1 can't read the
  file any more. Not tested on a car yet.
- New: **knock torque cap** on the 2019+ ROMs (WRX, Levorg STI and Levorg 1.6) and on the Ascent and Legacy / Outback
  XT: six **Maximum Torque (Knock Cap, …)** curves by rpm, the ramp rate, the margin trigger's threshold, hysteresis,
  switch and coolant condition. This is code the 2015 WRX doesn't have, found by comparing a 2021 WRX against it, and
  it caps target torque on its own, next to Maximum Torque (Knock Event). The tuning guide (5.3) explains the three
  triggers. LF9D010h, LF9D012h and LG7D501B don't get it yet: their trigger code differs, so I couldn't place all of
  it.
- New: **7 more 2.0 ROMs**, the last FA20DIT ones I hold except one: LV9H000D (2015 USDM WRX 6MT, the calibration
  LF75404S replaced) and six whose model isn't confirmed (LF73100A, LF77000C, LF77000D, LF77000Q, LF79130P,
  LF9C400P). Each runs a build of its own, ported from the two closest supported builds and checked through RomRaider
  and EcuFlash like the others; tables I couldn't place from the code are left out (LV9H000D has about 50 fewer than
  the 2015 WRX, LF77000D / Q about 90 fewer than the LF780 ROMs). AV9D100E is held back: its trouble-code table
  differs from every supported ROM's, so it still needs its DTC switches placed by hand. No logging-patch spec for
  these yet.
- New: **11 RH850 ROMs for the 2023+ Ascent and Legacy / Outback XT** (`FA24DIT_*`, the same ECU and software line
  as the 2022+ WRX): LHBK240Y (2023 Ascent), LHBK240G (2023 Legacy / Outback XT), LHBKG01H / 00H / 01G (2024 Outback
  XT), LHBR200G / 300G (2025 Legacy / Outback XT) and, year unknown, LHBP201A, LHBK230H, LHBK240Z, LHBK231Z (model
  from the calibration; the last two unconfirmed). Each placed from its own code through the closest supported ROM
  and checked through RomRaider, EcuFlash and FastECU. The 2023 builds have no second surge damping phase factor
  set, so those tables are left out of them.
- New: **27 more ROMs**, most of them builds whose code differs from every supported ROM, each ported from the two
  closest supported builds and checked through RomRaider and EcuFlash like the others: 20 for the 2.0 (WRX, Legacy,
  Outback and ten whose model isn't confirmed), 6 for the Levorg 1.6 and LG7F300F (Legacy / Outback XT, FA24 Early).
  A few tables whose reading code changed in these builds are left out of them until I can place them from the code
  (some knock and cam limit tables on the LF76… Levorg 1.6 ROMs, the knock event group on LV9N300x / LV9N301K, the
  A/F sensor scaling on LV9N002I). LF76000C is a 2.0 calibration on Levorg 1.6 code. No logging-patch spec for these
  yet.
- Changed: the catalyst-heating spark retard tables and the phase 2 exit thresholds are scaled as the requested spark
  torque share (% torque from spark), replacing a raw "progress" axis; Catalyst Heating Spark Retard (Phase 2) and
  Torque Reduction Spark Retard are one table in the ROM, and both descriptions now say so.
- Changed: the table counts in the ROM lists are refreshed from the current files.
- New: **12 more 2022+ WRX ROMs** (`FA24DIT_*`): LHBH740C (2022 CVT) and, year unknown, LHBH720D, LHBH740A,
  LHBH800A, LHBHA00A, LHBHB00A, LHBP100e, LHBP100a, LHBT110a, LHBT120a, LHBT120g, LHBT130h (two 6MT, the rest CVT).
- Changed: LHBKC20P / 20R / 20L and LHBP300d are now listed with year unknown (they have no engine string; sharing
  code with a dated ROM doesn't date them, since the 2023 Ascent and Legacy/Outback share code too).
- Changed: **2022+ WRX**: Catalyst Heating Progress Maximum is now Catalyst Heating Spark Torque Share Maximum, shown in
  % torque from spark (256 = 100 %), like the two Catalyst Heating Phase 2 Exit Threshold tables. The value the
  ECU compares with these is the requested spark torque share, the same one as the FA20/FA24 axis of that name.
- Fixed: **2024 and 2026 WRX**: HPFP Solenoid Window End Limit and its Alternate were on each other's addresses.
- Fixed: **2024 and 2026 WRX** (LHBP400b, LHBP300d, LHBP301c, LHBT210V): the eight Target Torque Rise Stage 2 Torque
  and Start Torque tables of path B were on each other's addresses (stage 2 and start swapped, modes shifted). These
  ROMs keep the tables in a different order from the 2023 one; they are now placed by where the code stores each
  result. Stock values are all zero, so only edits made to them are affected.
- Changed: LHBT210V is listed as a 2026 (from the engine string in the ROM).
- New: **8 more 2022+ WRX ROMs** (`FA24DIT_*`): LHBHD00B (2022 6MT), LHBHC01C (2022–23 CVT), LHBKC30M (2023 6MT),
  LHBKC20P / LHBKC20R / LHBKC20L (2023 6MT / CVT / CVT, year not confirmed), LHBP300d (2024 6MT, year not confirmed)
  and LHBP301c (2024 CVT). Each is placed from its own code through the closest supported ROM; the first four ROMs'
  tables are unchanged.
- Fixed: **2022+ WRX mode-22 PIDs** (`logger/FA24DIT_LHBKC40M_Torque.csv`) used header 7E0, which this ECU only
  answers with OBD services; they now use 7DF.
- New: **44 more ROMs** that run exactly the same code as a supported ROM, with only the calibration different:
  38 for the 2.0 and 6 for the Levorg 1.6. None of them is in Subaru's update database, so model, year and market
  aren't confirmed; most are in a new "2.0, model not confirmed" list, and the transmission shown is read from each
  ROM's coding. Each ROM is filed under its own engine, read from its calibration (some run the other engine's code).
  No logging-patch spec for these yet.
- Fixed: **LF79101T and LF9F000Q** (Levorg 1.6) showed load in g/rev with the 2.0's factor, about 25 % too high; they
  now use the 1.6's (100 % = 1.034 g/rev).
- New: **49 more ROMs**, all earlier calibrations that a dealer update replaced (unstarred in the ROM lists): 45 for
  the 2.0 (WRX, Forester XT, Legacy, Levorg 2.0) and 4 for the Levorg 1.6 (LF9B002G, LF9D001e, LF79101T, LF9F000Q).
  Each runs exactly the same code as a ROM that was already supported, with only the calibration different, so its
  definition is that ROM's, at the same addresses; every table was checked through RomRaider and EcuFlash as for the
  others. LF75300G and LF75300T are among them: I now have complete reads of both. Two of the Levorg ROMs (LF79101T,
  LF9F000Q) run the 2.0's code but carry a 1.6 calibration, so they are in the FB16DIT files. No logging-patch spec
  for these yet.
- New: **RomRaider files that correct the checksum when you save** for the 2.0 and 1.6 ROMs:
  `FA20DIT_RomRaider_Checksum.xml` (Ascent / Legacy XT included) and `FB16DIT_RomRaider_Checksum.xml`, with the
  `FA20Sum16` module in `definitions/romraider/checksum/`. They need a RomRaider that loads checksum modules from the
  definition folder: my change for that (RomRaider pull request #248) is merged, so the next RomRaider release, or a
  build from the current source. The plain files are unchanged.
- Fixed: on the Ascent and Legacy / Outback XT, P0299 Underboost Error Threshold and Underboost Time sat in an
  "Unsorted" folder with code addresses in their descriptions; they are now with the other boost trouble-code
  settings, described in plain words.
- New: **2022+ WRX (FA24DIT files, RH850 ECU)**: LHBHB10B (2022 6MT), LHBKC40M (2023 6MT), LHBP400b (2024 6MT) and
  LHBT210V (CVT, 2025 or later). A new ECU generation with new software, placed from its own code; tables that do the
  same job as an Ascent table carry its name. 1,266–1,332 tables, values and switches per ROM, plus one switch per
  trouble code (254 / 312). RomRaider file in two versions (plain, and one that corrects the checksum on save with a
  RomRaider that loads checksum modules), and Imperial and Metric sets in EcuFlash format, made for FastECU
  (EcuFlash itself can only open a 3 MB copy of these ROMs). See "2022+ WRX: what's different" in the README.
- New: **`tools/checksum.py` and `checksum.ps1` handle 2022+ WRX ROMs** (4032 KB, little-endian sum, picked by file
  size). The 2 MB and 2.5 MB behaviour is unchanged.
- New: **`tools/ef_view.py` / `ef_view.ps1`**: the 3 MB copy of a 2022+ WRX ROM that EcuFlash can open, and merging
  the edited copy back with the checksum fixed.
- New: 2022+ WRX mode-22 logging list (`logger/FA24DIT_*.csv`, 88 ready-made PIDs for OBD apps) and a CAN DBC
  (`extras/can/FA24DIT_CAN.dbc`).
- Changed: **the `FA24DIT_*` files are now the 2022+ WRX's.** The Ascent and Legacy / Outback XT (FA24DIT engine on the
  older SH72544R ECU) are now the **FA24 Early** set, built on the FA20DIT files whose software they share: their
  RomRaider sections are in `FA20DIT_RomRaider.xml`, and in EcuFlash `FA24_Early_<calibration ID>_EcuFlash.xml` sits
  on a small `FA24_Early_BASE` that includes the FA20DIT base. Their logger and CAN files are now `FA24_Early_*`. Every Ascent table is unchanged: I loaded all eight ROMs with the old
  and new files in RomRaider and compared every value, address, user level, folder, unit and description, and checked
  the EcuFlash set table by table and in EcuFlash and FastECU. Delete any earlier `FA24DIT_RomRaider.xml` or
  `FA24DIT_*_EcuFlash.xml` you installed for the Ascent.
- Fixed: **SI-Drive names of the Requested Torque maps on the 2019 and 2020 Ascent** (LT8D700A, LT8D800A, LT8F200C,
  LT8F300C). The eight main maps had their drive modes in the wrong order: the map the ECU uses in Sport Sharp (the one
  that reaches full torque by half pedal) was named Intelligent, and so on. I ran each ROM's own torque code with the
  drive mode set to each position to confirm which map it uses. The 2021 Ascent, the Legacy / Outback XT, the monitor
  copies and the other drive-mode tables were already right. If you edited one of these maps on a 2019 or 2020
  Ascent, check that your change is on the map for the mode you meant.
- Fixed: **FastECU showed some EcuFlash scalings wrong** (load in g/rev, boost in psi, mph and a few others, on every
  engine): FastECU evaluates `x/256*0.015516` as `x/(256*0.015516)` and doesn't read exponent notation. Those
  scalings are now written as a single factor (`x*0.000060609375`), which FastECU, EcuFlash and RomRaider all read
  the same way. The values EcuFlash shows are unchanged.
- Fixed: **load in g/rev on the 1.6 (FB16DIT) and 2.4 (FA24DIT) definitions** used the 2.0 L factor, so g/rev read
  25 % high on the 1.6 and 17 % low on the 2.4. Each engine now uses its own (100 % = 1.034 g/rev on the 1.6, 1.552
  on the 2.4). Load in % was always right, and the 2.0 definitions are unchanged.
- New: **11 earlier calibrations** from the dealer update packages, each placed from the calibration that later
  replaced it: WRX LF75403G, LF75403T, LF79102N, LF9C002N, LF9D011g; Forester XT LF75403A, LF78106B, LF9C002B;
  Ascent LT8D700A, LT8F200C; Legacy / Outback XT LG7D430B. No logging patch for them yet.
- New: the ROM lists mark the newest calibration for each car with ★ (see the README).
- New: **2020 and 2021 Legacy / Outback XT** (LG7D501B, LG7F301F), in the FA24DIT files next to the Ascent. Same
  software as the Ascent, electric wastegate included; a few tables are not placed yet and there is no logging patch
  for them yet (see the README).
- New: **per-cylinder ignition timing trim** (four tables, one per cylinder, by rpm and load, plus the enable
  switch). Timing added to or taken from one cylinder only. The switch is already on in the 2017 Forester XT, every
  2018-2021 WRX ROM I have and most 1.6 ROMs, so on those you only need to fill in the tables (they are zero on the WRX;
  the 1.6, the 2018 Levorg and the Ascent use up to 2.5 degrees). On the 2014-2017 2.0 ROMs the switch is off.
- New: more tables that are flat on the 2015 WRX but calibrated on other ROMs:
  - manifold-pressure model transient thresholds and hysteresis (in gear and neutral) and its rising-transient gain;
  - the TGV-closed weight of the coolant timing compensation;
  - transient fuel film gains by coolant (normal, AT/CVT, manual) and the negative-film rpm multiplier and limit;
  - intake and exhaust AVCS enable delay after start (by engine-off time and oil temperature);
  - the DAM-weighted EGR timing term and its weight (single and multiple injection);
  - the AT/CVT start-spark torque adder pair.
- I also checked about 30 other code-read tables that turned out to be second pointers to data that is already
  defined. Editing the existing table already changes them, so they are not listed separately.

- New: **charge-control enable for 2017 and later ROMs** (including the 1.6 and the Ascent). These ROMs replaced
  the fixed delay after start with two tables: a delay by estimated state of charge at start and battery sensor
  value, and an amount of charge the battery must take back since the start. Charge control may begin when either
  is reached. Also found on the 2015 1.6 ROMs, where an older entry was sitting on one of these tables; that entry
  is removed.
- New: **knock-event detector on more ROMs and on the Ascent.** The 2016-2017 2.0 ROMs and the 2014 ROMs now have
  it too (their trip latches by itself, so they have no latch switch). On the Ascent the knocking-cylinder part is
  switched on in stock and a trip caps torque by rpm (122 to 207 ft-lb); both its tables are defined.
- Changed: **units audit.** I checked every table on every ROM (about 150,000 table entries): each one is in the
  RomRaider file and both EcuFlash sets, every axis has a unit, the Imperial set shows no metric unit (and the
  reverse) wherever both exist, and each table shows the same unit on every ROM. Fixed along the way:
  - two axes of the injection timing and rail pressure multipliers and one of the TGV torque threshold offset are
    oil temperature (they showed raw);
  - the cranking fuel tables now show milliseconds (raw still available in RomRaider; the unit is inferred);
  - TGV position axes show volts, the exhaust model's ratio axis shows a ratio, and the idle air request axes use
    the idle air unit;
  - gains, model units, CAN values and sensor values that have no physical unit now say what they are instead of
    "raw";
  - the adaptive charging settings show mV per A, counts and so on.
  About 25 tables still show raw, because the input they are indexed by is not identified yet.
- Changed: **1.6 re-read finished.** Every 1.6 "off in stock" entry whose switch differs from the 2.0 is now
  settled: about 22-62 per ROM are on in the 1.6 calibration and show at their normal level, the rest stay at Debug.
  The 1.6 ROMs from 2016 on use only the sea-level AVCS targets (the altitude set is zeroed and never blended in),
  and their drive-mode maps differ per mode as on the 2.0.

- New: **knock-event detector and its torque limit** (2017 Forester XT, 2018-2021 WRX and the 2017-2020 1.6 ROMs:
  21 ROMs; older ROMs either lack it or have a version I have not defined). These ROMs carry a
  detector beside DAM: one part counts cylinders knocking while knock correction is already deep, the other watches
  for ignition timing pulled down to a floor. When it trips (and, if the latch is on, until the learned values are
  reset) the new **Maximum Torque (Knock Event)** table caps torque by rpm and pedal. It is switched off on the 2.0
  WRX ROMs I have; on the 1.6 the knocking-cylinder part is on, and on several 1.6 ROMs the table is
  filled (0 to about 166 ft-lb). Switches, counts, thresholds and the timing floor tables are all defined, in
  Knock Control and Torque Limits.
- New: **DAM Initial Value, DAM Step and DAM Step-Up Knock-Free Events** on every ROM. The step is zeroed on every
  ROM I have, so DAM moves only through DAM Step Gain (FLKC Cell); the start value is 0.69 on the 2.0, 1.0 on many
  1.6 ROMs and 0.31 on the Ascent.
- New: **charging, part 3.** The adaptive-charging current loop on every 2.0 and 1.6 ROM: target battery current by
  state of charge, its gain and integral settings. On the 2015-2016 ROMs also the charge-control delay after start
  and the table that lengthens it after a low-battery start (2017 and later ROMs use a different rule, not defined
  yet). The two charge-efficiency tables now reach the 2017 and later ROMs too.
- Changed: **1.6 (FB16DIT) "off in stock" entries re-read.** About 20 to 35 entries per 1.6 ROM that the 2.0 leaves
  switched off are switched on in the 1.6 calibration (for example the EGR tip-out limit, the alternate DAM base
  timing blend, special-start cranking fuel, the tip-in extra pulse and the external torque limit factors). Those
  now show at their normal user level instead of Advanced; the ones I could confirm are still off stay at Debug.
- Fixed: two Ascent boost scalings were missing their metric (kPa / Nm) versions.

- New: **logging without the patch (SUBUDS).** `logger/DIT_Logger_SUBUDS.xml`, one file for every model,
  reads the stock and logging-patch parameters straight from RAM on a stock ROM, for a RomRaider build with the
  SUBUDS protocol (test builds on my RomRaider fork). Every address is checked in an emulator against the ECU's own
  SSM read, on all 103 ROMs. Not yet run on a car.
- Changed: the stock logger files' header comment no longer lists ROMs (it was out of date).
- New: **logging and CAN for every ROM.** The logging patch now has a spec for all 103 ROMs, and I checked the stock
  logger file against each ROM's own SSM table. The CAN dictionary covers all 100 2.0 and 1.6 ROMs.
- New: **Ascent logging** (`logger/FA24_Early_Logger*.xml`). The stock SSM parameters carry over, except wastegate duty
  (the Ascent's electric wastegate doesn't use it). The DTC tab lists 155 of the Ascent's codes. The logging patch
  adds the Ascent's boost target and pressure plus eight new parameters for the electric wastegate: motor duty,
  position, position command, feed-forward position, control mode, sensor voltage, boost error and the boost target
  before corrections (L25–L32).
- New: **Ascent CAN, first pass** (`extras/can/FA24_Early_CAN.*`). The Ascent runs a different CAN network from the WRX:
  15 received and 9 sent frame IDs, none shared with the FA20DIT. The sent frames are mapped field by field, with
  engine speed and other values named where they match a WRX signal. For the received frames only the first byte
  and a counter are mapped so far.

- New: **Ascent (FA24DIT)**, three ROMs: LT8D800A (2019), LT8F300C (2020) and LT8H300D (2021), all USDM CVT, in
  their own files at first (now the FA24 Early set, see the entry above), 103 ROMs in all. The
  Ascent runs a later build of the FA20DIT software, so most tables are carried over at its own addresses: about
  1,138 entries on each ROM (the same set on all three), placed from the 2020 WRX and from each other (wherever two sources place a table they
  agree), including the tip-in torque rise per drive mode, surge-damping timing and the rest of the torque model, plus the
  Park/Neutral rpm limit, the speed limiter and the charging system from each ROM's own code. Boost is new: the Ascent drives an electric
  wastegate, and its boost group covers the boost target and its IAT, baro and coolant corrections, the wastegate
  position feed-forward and compensations, the boost feedback (proportional, integral, limits), the feed-forward-only
  threshold, the fixed positions (low rpm, engine off, closed), the learned-seat limits, the actuator motor tables
  and limits (in % duty), and the P0234 (overboost), P0299 (underboost) and P0244 (position error) limits. The boost
  target table is by rpm and target torque, as on the WRX. The WRX boost tables still sit in the Ascent ROM, but nothing uses
  their results, so they are left out. Position is shown as % open (0 % = seated); that scale and the boost-pressure
  unit are inferred. First release: not yet checked against a read from a car.
- New: **charging system, part 2**, in every definition (folder 09.03), 17 to 19 entries per ROM:
  - how the ECU decides the battery is charged: a state-of-charge estimate from the battery sensor's current (battery
    capacity, charge efficiency, reset value) and, early in each charge cycle, a state-of-charge threshold (stock
    94-95 %) above which it switches to the low Battery Charged target. Raising Battery Charged SOC Threshold is a
    second way to make the charge cut rarer;
  - the cycle length, the check window and the limits of adaptive charging;
  - the charging-voltage feedback: proportional table, integral steps, limits and gain, deadbands, minimum rpm.
  The battery-capacity and charge-efficiency entries are not in every ROM: the 2014-2015 LV9N builds lack the first
  two, the 2017 and later builds the efficiency tables (their place is not confirmed yet).
- New: **charging system target voltages**, in every definition (folder 09.03): the target for each charging mode
  (normal 14.3 V, battery charged 12.2 V, accessory load 13.5 V), the adaptive mode's limits, the overall minimum and
  maximum, the start value and the temperature correction. Once the ECU counts the battery as charged it aims for
  the low "battery charged" target, so the alternator stops charging and the car runs on the battery down to about
  12.2 V; raising that target to the normal one keeps it charging. The logic that decides when the battery counts
  as charged is not defined yet. Thanks to reokov for the lead.
- New: **Park/Neutral RPM Limit (AT/CVT)** and its hysteresis, in every definition (folder 04.02). On an automatic/CVT
  car the ECU cuts cylinders above this speed while the selector is in P or N (4,000 rpm, released 500 rpm lower, in
  every stock calibration); it does nothing on a manual-coded ECU. Thanks to reokov, who found it in LF9F000R.
- New: **LV9N002E** (2015 WRX), 100 ROMs in all: a later build of the LV9N000C software (13 changed functions); every
  table placed by exact code match from LV9N000C and LV9N101C. Thanks for the read.
- New: **two more submitted Levorg 1.6 ROMs**, 99 in all: LF9D200d (2019 JDM) and LF9F200P (2020 JDM), both 2.5 MB
  ECUs. Each is a separate build, close to a supported one (8 and 3 changed functions against LF9D100e and LF9F100P);
  every table was placed from two supported ROMs that agree, and the few placed by layout were confirmed against the
  decompiled code. Thanks for the reads.
- docs/ROM_IDS.md corrected against the code of every complete ROM: LF791… has two builds (LF79110N is separate) and
  LF9D0… three (LF9D012h and LF9D030g are different WRX builds); 18 groups have more than one ROM, 13 of them a single
  build. The groups table now lists every group with a supported ROM (seven Levorg 1.6 groups were missing), the count
  of unread IDs in supported groups is fixed (119), and the page notes that no two groups share code so far.
- New: **two submitted Levorg 1.6 ROMs**, 97 in all: LF76402R (2016 JDM) and LF79200U (2017 JDM). Each runs the same
  code as a supported Levorg 1.6 (LF76401R, LF79201U), so its tables sit at the same addresses; LF76402R's calibration
  differs from LF76401R's mainly in the EGR Valve Flow Model. Thanks for the reads.
- New: **42 more ROMs**, 95 in all: 2015–2021 WRX, 2016–2018 Forester XT, 2015–2017 Legacy/Outback and a 2018
  Levorg 1.6, calibrations taken from Subaru's dealer reflash packages, including the 2019–2021 WRX (2.5 MB ECUs).
  26 run the same code as a ROM already supported; 16 are separate builds, ported and checked table by table against
  their source ROM and against the decompiled code. The logging patch and CAN dictionary don't cover the new ROMs yet.
- Dynamic Advance Multiplier tables show 0 to 1 with three decimals (they were raw numbers up to 16).
- README: the table counts per ROM include the nine pedal speed limiter entries added earlier.
- docs/ROM_IDS.md made more accurate: an ID's first five characters group related ROMs but are not a software version.
  The page now gives each group's engine (2.0 or 1.6) and how many code builds my ROMs of it contain, flags the
  three groups with more than one build, marks the IDs I have only partial reads of, and lists all 53 supported ROMs.
  README: the 2013–2015 Forester XT IDs (LF61…, AF5G… and others) are marked as an older ECU this repo doesn't cover.
- New: **the speed limiter that the stock calibrations actually use**, in every definition (folder 04.02). It limits
  the pedal request by vehicle speed (about 180 km/h on the JDM cars, 228–232 km/h on the USDM WRX): four
  Vehicle Speed Limit (Pedal) tables, their minimum rpm, an rpm-based fallback for when the speed signal is lost, and
  a Pedal Limits Disable switch. The fuel-cut Vehicle Speed Limit set, which is off in every stock ROM, is a separate
  limiter. Tuning guide chapter 9 updated.
- EcuFlash: the calibration switches (folder 11.02: EGR Enable, transmission coding and the rest) are on/off toggles
  instead of whole-byte numbers. Select the value and press Increment to flip one. In RomRaider they were already
  checkboxes; their descriptions no longer give the bit number.
- New: **2017 Australian Forester XT (LF78002H)**: RomRaider and EcuFlash definitions (1,202 entries, 227 DTCs),
  logging patch and CAN dictionary. It runs nearly the same code as the Forester tS (LF78001H) but is a separate build,
  so it has its own definition.
- New: **logging patch for the Levorg 1.6 ROMs**: a spec for each of the 19, checked against each ROM's own code. The
  existing `FA20DIT_Logger_LogPatch.xml` works with them unchanged (same slots).
- CAN dictionary: now 53 ROMs, all the Levorg 1.6 ROMs included. They behave exactly like the 2.0 ROMs of the same
  software.
- README: the entry counts per ROM include the four low-DAM boost cut values.
- Descriptions: below the Debug level every table now shows only a short plain-English description (no addresses or
  code references); Debug tables keep the full engineering detail.
- Tuning guide updated and renamed **Subaru DIT Tuning Guide**: it covers the Levorg 1.6 (new section 1.10), quotes
  stock values as the reference ROM's (LF75404S) and says "unused on the reference ROM" where a table is gated out
  there, uses the current table names, and adds the low-DAM boost cut (C14, A14), the 1.6-only tables, the logging
  and checksum updates, and fresh screenshots.
- README: shorter Known issues section (the details are in the definitions README, the EcuFlash README and the guide).
- README: PCMFlash is reported to read and write these ECUs and to correct the checksum when it flashes (not
  tested by me).
- New: **Low-DAM boost cut** (Boost Feedback & Compensations, Advanced level), all ROMs: four values for a latch that
  forces wastegate duty to 0 % when DAM drops below a threshold, armed by a pass over the fine-learning knock cells
  (Arming Count, Cell Threshold, DAM Threshold, DAM Release). Switched off in every stock calibration.
- New: **Levorg 1.6 (FB16DIT)**, 19 ROMs, 2014–2020: `FB16DIT_RomRaider.xml` and Imperial / Metric EcuFlash sets. The
  1.6's ECU runs the same software as the 2.0's, so the tables and descriptions are shared; the stock logger file works
  for it too. Thanks to reokov for the ROMs.
- Table names no longer carry "(Off in Stock)" or "(Unused)", and the descriptions no longer quote stock values: those
  were true for one calibration only (about 500 tables differ between the USDM and JDM ROMs). Whether a table is
  switched off now sets its user level per ROM: Debug where the ROM's own calibration switches it off, Advanced where
  it doesn't. "Transient Fuel Throttle-Rate Gain (Off in Stock)" is now "(MT Coding)".
- The RomRaider file is smaller (7.8 MB, was 24 MB): ROMs that share a layout list only what differs, and descriptions below the Debug level are short.
- README: the supported ROMs are listed per model; per-ROM notes and credits moved to `definitions/README.md`.
- New: eight more ROMs. 2014 Middle East WRX (LF75401P) and seven Levorg 2.0 ROMs, 2014–2017 (LV9N100A, LV9N301A,
  LV9N302A, LF75401D, LF79100K, LF79101K, LF79100S): RomRaider and EcuFlash definitions, logger, logging patch, CAN
  dictionary (now 37 ROMs). Thanks to reokov for the ROMs.
- DTCs reorganised: one folder (DTC Switches), in code order. RomRaider: one table per code with two cells, Enabled
  and Fail-Safe (needs RomRaider 1.0.0 or later). EcuFlash: the code's table and its `[Fail-Safe]` table side by side.
  The two "class" folders are gone: they only recorded what kind of code each one is.
- Fixed: on LV9N000C, Injector 2/4 Rail Pressure Offset and its axes were defined 4 bytes too high.
- Units: the EcuFlash definitions now come in two sets, `definitions/ecuflash/Imperial/` (psi, °F, ft-lb, mph) and
  `definitions/ecuflash/Metric/` (kPa / MPa, °C, Nm, km/h); install one. The RomRaider definition has an imperial and
  a metric scale on every table whose unit depends on the system (added: MAP sensor gain and offset in psi, throttle
  area in in², mph per 1000 rpm, mph per s, purge flow in CFM). EcuFlash axis titles no longer show the unit twice.
- Licensed under the GNU General Public License, version 3 (GPL-3.0); see LICENSE.
- Reading 2019+ ECUs: the README now covers FastECU's read-only 2.5 MB protocol (in FastECU's source since
  miikasyvanen/FastECU#159, not yet tested on a car) alongside PCMFlash.
- RomRaider definition covering 23 FA20DIT ROMs (2015–2018 WRX 6MT and CVT, WRX S4, 2016 Forester tS, the 2015 and
  2017 Forester XT, early-2015 "LV9N" calibrations), and an EcuFlash definition for each. Eleven of them share their
  code and table layout byte for byte with another supported ROM and use its table list.
- 1,123–1,212 tables, scalars and switches per ROM, plus about 900 DTC enable and fail-safe switches. Tables are
  grouped by purpose in tuning order, carry a plain-English summary, and are tiered by user level (Beginner to Debug).
- Default units for tuners: load in g/rev, torque in ft-lb, boost in psi, rail pressure in psi, temperatures in °F,
  with alternate scales.
- Logger definition for stock ROMs: 46 SSM parameters, 156 trouble codes for RomRaider's DTC tab, and 32 standard
  OBD-II parameters (including actual fuel rail pressure). A logging patch adds 24 more parameters (knock corrections,
  rail pressure target, target boost, combustion mode, target torque and more) on every supported ROM.
- Checksum tool and logging-patch tool.
- Tuning guide: workflows, how the logic works, appendices and a table reference.
- CAN dictionary for passive logging: every frame the ECU receives and sends, for 31 ROMs (2014–2018 WRX,
  WRX S4, Levorg, Forester XT/tS), with a DBC for all of them and each signal's RAM address per ROM. The ROMs fall
  into nine layout groups; the differences (the Foresters' alternate frames, 2017+ changes) are listed per group.

Since the first draft of this release:

- EcuFlash: every DTC now has its own table in each class (Enable, Circuit, Performance, Fail-Safe), as in RomRaider;
  press Increment to flip a code. The mask tables remain as an overview.
- EcuFlash: the definitions use EcuFlash's `subaruhitachi` checksum module, which corrects the checksum on save
  (byte-identical to the checksum tool in EcuFlash 1.44.4870).
- EcuFlash: one shared base file plus a small file per ROM (about 17 MB in total instead of 118 MB). Copy the base file
  along with your ROM's file.
- Axis names fixed: "Spark Air Compensation Limiter Baro Factor" on LF79100N/LF79100P (was labelled coolant), "A/F
  Sensor Exhaust Model Condensate at Start" (coolant × intake air temperature) and "Cruise Vehicle Speed Filter Weight"
  (speed error × speed).
- Names for P0140, P0401 and P0402.
- New: 2019 JDM Levorg STI 2.0 (LF9F000R), the first 2019+ (2.5 MB, SH72544R) ROM: RomRaider and EcuFlash
  definitions, 1,211 tables, scalars and switches plus 924 DTC switches, the logger (SSM, OBD, DTC tab), the logging
  patch and the CAN dictionary (now 32 ROMs). Thanks to reokov for the ROM. EcuFlash doesn't correct its checksum.
- Logger DTC tab: on LF9F000R four positions hold other codes (P226B, P24B9, P24BA, P24BB); those entries name both.
- New: 2018 Malaysian Forester XT CVT (LF9C000a, lowercase "a"): same code and layout as LF9C000C. RomRaider and
  EcuFlash definitions, logger, logging patch and CAN dictionary (now 33 ROMs). Thanks to Hafiez STi for the ROM.

Not yet validated on a running engine; see the README's known issues.
