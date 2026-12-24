# Intel S2600WF firmware upgrade path

Notes for owners of Intel Server Board S2600WF systems (S2600WFT, S2600WF0, S2600WFQ, R1000WF, R2000WF) that are stuck on very old firmware.

**The problem:** each Intel update package needs the one before it. Intel now offers only the last package (02.01.0017), and its server answers "403 Forbidden" for the older ones. MiTAC, which took over Intel's server products, offers the last two (02.01.0016 and 02.01.0017).

**What is here:** the full order of packages, what each one needs first, Intel's published checksums, and a script that fetches the copies saved by the Internet Archive and verifies them.

> **Status, 2026-12-24: research only. We have not flashed any of this yet.** Several packages are still missing (see below). Firmware updates can leave a board unable to start. You do this at your own risk.

## Upgrade order

**Is one-by-one really required?** Intel never says "install every version" in the readmes we read. Each readme says the installed versions "must meet" a minimum, and that otherwise you must first install an earlier package. For nearly every package that minimum is the release just before it, so together they make a chain. The exception we found is 00.01.0013, which accepts 00.01.0009, so 00.01.0012 can be skipped. Intel's later download pages say a direct jump "may fail". They do not say it always fails, and we have not tested one.

Requirements are "this version or later". All are UEFI shell packages from Intel download 18911.

| BIOS | ME | BMC | FRUSDR | Needs first (BIOS / ME / BMC / FRUSDR) | Intel ID | Saved copy |
|---|---|---|---|---|---|---|
| 00.01.0004 | 04.00.03.219? | 1.04? | 1.04? | unknown | unknown | **wanted** |
| 00.01.0009 | 04.00.04.288 | 1.29.7d703f59 | 1.29 | 00.01.0004 / 04.00.03.219 / 1.04 / 1.04 | 29017 | yes |
| 00.01.0012 (optional) | 04.00.04.294 | 1.43.33e8d6b4 | 1.43 | 00.01.0009 / 04.00.04.288 / 1.29 / 1.29 | 29016 | yes |
| 00.01.0013 | 04.00.04.294 | 1.43.91f76955 | 1.43 | 00.01.0009 / 04.00.04.288 / 1.29 / 1.29 | 29015 | yes |
| 00.01.0014 | 04.00.04.340 | 1.60.56383bef | 1.60 | 00.01.0013 / 04.00.04.294 / 1.43 / 1.43 | 28001 | yes |
| 00.01.0015 | 04.00.04.340 | 1.74.ee39402a | 1.74 | 00.01.0014 / 04.00.04.340 / 1.60.56383bef / 1.60 | 29014 | yes |
| 00.01.0016 | 04.00.04.393 | 1.90.0cf6e935 | 1.90 | 00.01.0015 / 04.00.04.340 / 1.74 / 1.74 | 28555 | yes |
| 02.01.0008 | 04.01.04.251 | 1.93.870cf4f0 | 1.93 | 00.01.0016 / 04.00.04.393 / 1.90 / 1.90 | 28695 | yes |
| 02.01.0009 | 04.01.04.323 | 2.22.59c3b83a | 1.96 | 02.01.0008 / 04.01.04.251 / 1.93 / 1.93 | 29105 | yes |
| 02.01.0010 | 04.01.04.339 | 2.37.1f190479 | 1.98 | 02.01.0009 / 04.01.04.323 / 2.22 / 1.96 | 29341 | **wanted** (archive index lists no usable zip) |
| 02.01.0011 | 04.01.04.339 | 2.42.d0b788a4 | 1.99 | 02.01.0010 / 04.01.04.339 / 2.37 / 1.98 | 29506 | **wanted** (archive index lists no zip) |
| 02.01.0012 | 04.01.04.381 | 2.48.89b32e0d | 2.00 | 02.01.0011 / 04.01.04.339 / 2.42 / 1.99 | 29753 | **wanted** (archive index lists no zip) |
| 02.01.0013 | 04.01.04.423 | 2.48.ce3e3bd2 | 2.01 | 02.01.0012 / 04.01.04.381 / 2.48 / 2.00 | 30174 | **wanted** (archive index lists no zip) |
| 02.01.0014 | 04.01.04.505 | 2.86.2da97d3f | 2.02 | 02.01.0013 / 04.01.04.423 / 2.48.ce3e3bd2 / 2.01 | 669830 | [yes](https://web.archive.org/web/20220317100153id_/https://downloadmirror.intel.com/669830/S2600WFR_EFI_BIOSR02010014_ME04.01.04.505_BMC_2.86.2da97d3f_FRUSDR_2.02_PMEM1.02.00.5446.zip), not in the script yet: we have not checked the file |
| 02.01.0015 | 04.01.04.601 | 2.88.6999d21a | 2.03 | 02.01.0014 / 04.01.04.505 / 2.86.2da97d3f / 2.02 | 728135 | **wanted** (archive index lists no usable zip) |
| 02.01.0016 | 04.01.04.804 | 2.88.71773d70 | 2.04 | 02.01.0015 / 04.01.04.601 / 2.88.6999d21a / 2.03 | 774924 | [MiTAC](https://www.mitaccomputing.com/support/download-center/1807?version_id=5061) |
| 02.01.0017 | 04.01.05.002 | 2.88.e172ff67 | 2.04 | 02.01.0016 / 04.01.04.804 / 2.88.71773d70 / 2.04 | 812650 | [MiTAC](https://www.mitaccomputing.com/support/download-center/1807), [Intel](https://www.intel.com/content/www/us/en/download/18911/intel-server-board-s2600wf-family-bios-and-firmware-update-package-for-uefi.html) |

`?` means the value comes from the next package's requirements. Archive results are from 2026-12-24.

## Get the files

    ./fetch.sh            # fetch and verify every known copy into ./files
    ./fetch.sh check      # only verify what is already in ./files

Needs bash, curl and sha1sum or shasum. `checksums.txt` also lists Intel's checksums for the packages still wanted, so you can test a copy from anywhere. **If the checksum does not match, do not use the file.**

We found no published checksum for 00.01.0013 or 00.01.0015. Their values in `sources.txt` are from the archived files themselves, so they only prove you got the same files we did. The BMC image inside each one does match the checksum packed with it.

## Before you flash

- **The update script may not stop you.** In package 00.01.0009, `Startup.nsh` shows your current versions but we found no check that refuses versions below the minimum, and it moves on to the next part without checking that the last one worked. Check the versions yourself.
- Read the readme inside each package. Those instructions win over these notes.
- Check your versions: `sudo dmidecode -s bios-version`, `sudo ipmitool mc info`, or the BMC web page.
- Use stable power, plus a local screen and keyboard. Replace a weak CR2032 battery first.
- Write down BMC network settings and users. Some BMC updates reset them.
- Save your boot settings (`efibootmgr -v`, `/etc/default/grub`).

## Flashing, in short

1. Unzip one package to the root of a FAT32 USB stick.
2. Boot the built-in UEFI shell and run `Startup.nsh`. Do not edit the scripts.
3. After a BIOS update, the first reboot can show a black screen for about 2 minutes while the backup BIOS is written. **Do not power off.** Several automatic reboots are normal.
4. Check all four versions before starting the next package.

## Known traps

- **Linux may stall at boot from 00.01.0009 on**, because the BMC PCIe bridge is disabled. Intel's fix: kernel 4.10 or newer, or `modprobe.blacklist=ast` on the kernel command line.
- **Some steps cannot be undone.** Security revisions block BIOS downgrades except through the recovery jumper, and the BMC cannot go below 1.43.660a4315.
- **From BMC 1.90, ipmitool over the network needs `-C 17`.**
- ME "Manufacturing error" and "Restore factory presets" events can appear in the BMC log after 00.01.0009. Intel says to ignore them.

## Help wanted

Please open an issue if you have a link to an official copy or page for 00.01.0004 or 02.01.0010 to 02.01.0013 or 02.01.0015, or if you have completed this upgrade. We also want to know how a board below 00.01.0009's minimum (for example BIOS 0X.01.0007, BMC 1.01, ME 04.00.03.202) can take its first step.

Please do not attach firmware files.

## Why the firmware is not in this repo

Intel's licence for these packages does not allow general redistribution. The script downloads from the Internet Archive's copy of Intel's own server, and Intel's licence applies to what you download.

## Sources

- Intel's download pages and readmes, as saved by the [Internet Archive](https://web.archive.org/)
- [MiTAC Download Center](https://www.mitaccomputing.com/support/download-center?keywords=S2600WF)
- [Intel community thread about old packages](https://community.intel.com/t/intel-server-system-r2312wftzs-update-to-current-bios/136709)

Not affiliated with Intel or MiTAC. Intel is a trademark of Intel Corporation.
