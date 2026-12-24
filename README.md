# Intel S2600WF firmware upgrade path

Notes for owners of Intel Server Board S2600WF systems (S2600WFT, S2600WF0, S2600WFQ, R1000WF, R2000WF) that are stuck on very old firmware.

**The problem:** each Intel update package needs the one before it. Intel now offers only the last package (02.01.0017), and its server answers "403 Forbidden" for the older ones. MiTAC, which took over Intel's server products, offers the last two (02.01.0016 and 02.01.0017).

**What is here:** the full order of packages, what each one needs first, Intel's published checksums and signatures, a script that verifies any copy you find, a script that fetches the copies saved by the Internet Archive and verifies them, and links to Softpedia for the ones the archive does not have.

> **Status, 2026-12-24: research only. We have not flashed any of this yet.** Every package listed here has been checked against a checksum Intel published. Firmware updates can leave a board unable to start. You do this at your own risk.

## Upgrade order

**Is one-by-one really required?** Intel never says "install every version" in the readmes we read. Each readme says the installed versions "must meet" a minimum, and that otherwise you must first install an earlier package. For nearly every package that minimum is the release just before it, so together they make a chain. The exception we found is 00.01.0013, which accepts 00.01.0009, so 00.01.0012 can be skipped. Intel's later download pages say a direct jump "may fail". They do not say it always fails, and we have not tested one.

Requirements are "this version or later". All are UEFI shell packages from Intel download 18911.

| BIOS | ME | BMC | FRUSDR | Needs first (BIOS / ME / BMC / FRUSDR) | Intel ID | Saved copy |
|---|---|---|---|---|---|---|
| [00.01.0004](https://web.archive.org/web/20190905113734/https://downloadcenter.intel.com/download/26977) | 04.00.03.219 | 1.04.f80688d0 | 1.04 | 00.01.0001 / 04.00.03.202 / 1.00 / 1.00 | 26977 | [Softpedia](https://drivers.softpedia.com/get/FIRMWARE/Intel/Intel-S2600WF0-Server-Board-BIOS-Firmware-00-01-0004.shtml) |
| [00.01.0009](https://web.archive.org/web/20191118211336/https://downloadcenter.intel.com/download/29017) | 04.00.04.288 | 1.29.7d703f59 | 1.29 | 00.01.0004 / 04.00.03.219 / 1.04 / 1.04 | 29017 | yes |
| [00.01.0012](https://web.archive.org/web/20191118211242/https://downloadcenter.intel.com/download/29016) (optional) | 04.00.04.294 | 1.43.33e8d6b4 | 1.43 | 00.01.0009 / 04.00.04.288 / 1.29 / 1.29 | 29016 | yes |
| [00.01.0013](https://web.archive.org/web/20210124024855/https://downloadcenter.intel.com/download/29015/Intel-Server-Board-S2600WF-Family-BIOS-and-Firmware-Update-Package-for-UEFI) | 04.00.04.294 | 1.43.91f76955 | 1.43 | 00.01.0009 / 04.00.04.288 / 1.29 / 1.29 | 29015 | yes |
| [00.01.0014](https://web.archive.org/web/20191118205420/https://downloadcenter.intel.com/download/28001) | 04.00.04.340 | 1.60.56383bef | 1.60 | 00.01.0013 / 04.00.04.294 / 1.43 / 1.43 | 28001 | yes |
| [00.01.0015](https://web.archive.org/web/20191118211047/https://downloadcenter.intel.com/download/29014) | 04.00.04.340 | 1.74.ee39402a | 1.74 | 00.01.0014 / 04.00.04.340 / 1.60.56383bef / 1.60 | 29014 | yes |
| [00.01.0016](https://web.archive.org/web/20191118210148/https://downloadcenter.intel.com/download/28555) | 04.00.04.393 | 1.90.0cf6e935 | 1.90 | 00.01.0015 / 04.00.04.340 / 1.74 / 1.74 | 28555 | yes |
| [02.01.0008](https://web.archive.org/web/20191118210439/https://downloadcenter.intel.com/download/28695) | 04.01.04.251 | 1.93.870cf4f0 | 1.93 | 00.01.0016 / 04.00.04.393 / 1.90 / 1.90 | 28695 | yes |
| [02.01.0009](https://web.archive.org/web/20191118211132/https://downloadcenter.intel.com/download/29105) | 04.01.04.323 | 2.22.59c3b83a | 1.96 | 02.01.0008 / 04.01.04.251 / 1.93 / 1.93 | 29105 | yes |
| [02.01.0010](https://web.archive.org/web/20210124010255/https://downloadcenter.intel.com/download/29341/Intel-Server-Board-S2600WF-Family-BIOS-and-Firmware-Update-Package-for-UEFI) | 04.01.04.339 | 2.37.1f190479 | 1.98 | 02.01.0009 / 04.01.04.323 / 2.22 / 1.96 | 29341 | [Softpedia](https://drivers.softpedia.com/get/FIRMWARE/Intel/Intel-S2600WFT-Server-Board-UEFI-BIOS-Firmware-02-01-0010.shtml) |
| [02.01.0011](https://web.archive.org/web/20210306122937/https://downloadcenter.intel.com/download/29506/Intel-Server-Board-S2600WF-Family-BIOS-and-Firmware-Update-Package-for-UEFI) | 04.01.04.339 | 2.42.d0b788a4 | 1.99 | 02.01.0010 / 04.01.04.339 / 2.37 / 1.98 | 29506 | [Softpedia](https://drivers.softpedia.com/get/FIRMWARE/Intel/Intel-S2600WFT-Server-Board-UEFI-BIOS-Firmware-02-01-0011.shtml) |
| [02.01.0012](https://web.archive.org/web/20210302145008/https://downloadcenter.intel.com/download/29753/Intel-Server-Board-S2600WF-Family-BIOS-and-Firmware-Update-Package-for-UEFI) | 04.01.04.381 | 2.48.89b32e0d | 2.00 | 02.01.0011 / 04.01.04.339 / 2.42 / 1.99 | 29753 | [Softpedia](https://drivers.softpedia.com/get/FIRMWARE/Intel/Intel-S2600WFT-Server-Board-UEFI-BIOS-Firmware-02-01-0012.shtml) |
| [02.01.0013](https://web.archive.org/web/20210125120506/https://downloadcenter.intel.com/download/30174?v=t) | 04.01.04.423 | 2.48.ce3e3bd2 | 2.01 | 02.01.0012 / 04.01.04.381 / 2.48 / 2.00 | 30174 | [Softpedia](https://drivers.softpedia.com/get/FIRMWARE/Intel/Intel-S2600WFT-Server-Board-UEFI-BIOS-Firmware-02-01-0013.shtml) (first release) |
| [02.01.0014](https://web.archive.org/web/20220330165015/https://www.intel.com/content/www/us/en/download/18911/intel-server-board-s2600wf-family-bios-and-firmware-update-package-for-uefi.html) | 04.01.04.505 | 2.86.2da97d3f | 2.02 | 02.01.0013 / 04.01.04.423 / 2.48.ce3e3bd2 / 2.01 | 669830 | yes |
| [02.01.0015](https://web.archive.org/web/20220927065826/https://www.intel.com/content/www/us/en/download/18911/intel-server-board-s2600wf-family-bios-and-firmware-update-package-for-uefi.html) | 04.01.04.601 | 2.88.6999d21a | 2.03 | 02.01.0014 / 04.01.04.505 / 2.86.2da97d3f / 2.02 | 728135 | [Softpedia](https://drivers.softpedia.com/get/FIRMWARE/Intel/Intel-S2600WF0-Server-Board-UEFI-BIOS-Firmware-02-01-0015.shtml) |
| [02.01.0016](https://web.archive.org/web/20230924194007/https://www.intel.com/content/www/us/en/download/18911/intel-server-board-s2600wf-family-bios-and-firmware-update-package-for-uefi.html) | 04.01.04.804 | 2.88.71773d70 | 2.04 | 02.01.0015 / 04.01.04.601 / 2.88.6999d21a / 2.03 | 774924 | [MiTAC](https://www.mitaccomputing.com/support/download-center/1807?version_id=5061) |
| [02.01.0017](https://web.archive.org/web/20240520181054/https://www.intel.com/content/www/us/en/download/18911/intel-server-board-s2600wf-family-bios-and-firmware-update-package-for-uefi.html) | 04.01.05.002 | 2.88.e172ff67 | 2.04 | 02.01.0016 / 04.01.04.804 / 2.88.71773d70 / 2.04 | 812650 | [MiTAC](https://www.mitaccomputing.com/support/download-center/1807), [Intel](https://www.intel.com/content/www/us/en/download/18911/intel-server-board-s2600wf-family-bios-and-firmware-update-package-for-uefi.html) |

Each version links to the archived Intel page that shows its checksum. "yes" means the Internet Archive has a copy that `fetch.sh` can download. All results are from 2026-12-24.

## Get the files

    ./fetch.sh            # fetch and verify every known copy into ./files
    ./fetch.sh check      # only verify what is already in ./files

Needs bash, curl and sha1sum or shasum.

Softpedia hosts the six packages the Internet Archive does not have. Use its "Softpedia Secure Download" link and ignore the browser extension ads.

## Verify any copy

    python3 verify.py FILE.zip

It works on a copy from anywhere, only reads the file, and needs nothing but Python 3. It checks:

1. **The zip**, against `checksums.tsv`. All 17 packages match a checksum shown on an archived Intel page, linked in that file.
2. **The BIOS, ME and flash descriptor capsules**, against Intel's signing key.
3. **The BMC image**, against the SHA1 file packed next to it.

**If it says DO NOT USE, do not flash the file.**

| File | What it holds |
|---|---|
| `checksums.tsv` | MD5, SHA1, SHA256, size and Intel page for each package |
| `signatures.tsv` | The signed SHA256 and the signature of all 51 capsules |
| `intel-capsule-key.txt` | The public key that verifies them |

The key comes from the packages themselves, since we found no copy published by Intel. It is the same in all 17, and each of those zips matches Intel's checksum. The signatures do not cover the scripts, FRU/SDR data or BMC image, so the zip checksum matters too.

**Two versions of 02.01.0013 exist.** Intel released it on January 13, 2021 and reissued it on February 24, 2021 with a different checksum. Softpedia has the first one. The only change we know of is one more fix in the BIOS release notes ("Using a Mix of Vendors' 2666 MHz DDR4 DIMMs May Cause Correctable Errors or a System Hang"). We have not seen the reissued zip, so we do not know if the BIOS itself changed.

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

- **Linux may stall at boot from 00.01.0004 on**, because the BMC PCIe bridge is disabled. Intel's fix: kernel 4.10 or newer, or `modprobe.blacklist=ast` on the kernel command line.
- **Some steps cannot be undone.** Security revisions block BIOS downgrades except through the recovery jumper, and the BMC cannot go below 1.43.660a4315.
- **From BMC 1.90, ipmitool over the network needs `-C 17`.**
- ME "Manufacturing error" and "Restore factory presets" events can appear in the BMC log after 00.01.0009. Intel says to ignore them.

## Help wanted

Please open an issue if you have completed this upgrade, or if you know:

- whether 00.01.0004 installs on a board with BIOS 0X.01.0007, BMC 1.01, ME 04.00.03.202 and FRUSDR 0.77. The readme asks for BIOS 00.01.0001 and FRUSDR 1.00. "0X" looks like an Intel test build: the release notes say X0005 became 00.01.0001 and X0014 became 00.01.0002, so X0007 should be new enough
- where to find the February 2021 reissue of 02.01.0013

Please do not attach firmware files.

## Why the firmware is not in this repo

Intel's licence for these packages does not allow general redistribution. The script downloads from the Internet Archive's copy of Intel's own server, and Intel's licence applies to what you download.

## Sources

- Intel's download pages and readmes, as saved by the [Internet Archive](https://web.archive.org/)
- [Softpedia drivers](https://drivers.softpedia.com/downloadTag/Intel%20S2600WFT%20Server%20Board%20UEFI%20BIOS)
- [MiTAC Download Center](https://www.mitaccomputing.com/support/download-center?keywords=S2600WF)
- [Intel community thread about old packages](https://community.intel.com/t/intel-server-system-r2312wftzs-update-to-current-bios/136709)

Not affiliated with Intel or MiTAC. Intel is a trademark of Intel Corporation.
