# Tools

| Tool | What it does |
|---|---|
| `checksum.py` | Verify or fix the ROM checksum, for 1.5 MB (2013–2015 Forester XT), 2 MB (2015–2018), 2.5 MB (2019–2021) and 4032 KB (RH850: 2022+ WRX, 2023+ Ascent and Legacy / Outback XT) ROMs. Python 3, no extra packages. |
| `checksum.ps1` | The same in PowerShell, for Windows without Python (Windows PowerShell 5.1 or later). |

## Checksum

The ECU requires the 16-bit sum of all big-endian words from 0x6000 to the end of flash to equal 0x5AA5; the last word
(0x1FFFFE on 2 MB ROMs, 0x27FFFE on 2.5 MB ROMs) is the correction word. `fix` rewrites only that word; `verify` also checks the validity markers.

```
python3 checksum.py fix  edited.bin  edited_fixed.bin
python3 checksum.py verify  edited_fixed.bin
```

```
powershell -ExecutionPolicy Bypass -File checksum.ps1 fix  edited.bin  edited_fixed.bin
powershell -ExecutionPolicy Bypass -File checksum.ps1 verify  edited_fixed.bin
```

Without an output file, `fix` overwrites the input. Every line of `verify` must say OK before you flash.

**2013–2015 Forester XT (SH7059).** The tool picks this rule by the file size (1,572,864 bytes): the 16-bit sum of
all big-endian words from 0x8000 to the end of flash must be 0x5AA5, and `fix` rewrites the last word (0x17FFFE).
`verify` also checks the two validity markers (0x8000 and 0x17FFF2). The rule holds on every stock ROM I have; that
it is the ECU's own check is inferred.

**RH850 (2022+ WRX, 2023+ Ascent and Legacy / Outback XT).** The tool picks this rule by the file size (4,128,768 bytes): the 16-bit sum of all
little-endian words of the whole file must be 0x5AA5, and `fix` rewrites the word at file offset 0x3EFF7E (address
0x3FFF7E). That word is the one that differs between otherwise identical builds; that it is the one the ECU expects
to change is inferred. A 4 MB file (boot block in front) is refused: remove its first 65,536 bytes.
