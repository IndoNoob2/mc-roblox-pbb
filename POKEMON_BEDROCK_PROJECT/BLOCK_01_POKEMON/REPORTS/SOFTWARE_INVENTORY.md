# Software Inventory — BLOCK 01 Pokémon Asset System

**Audit Timestamp**: 2026-12-14T20:12:00+08:00  
**Machine-Readable Mirror**: `PROJECT_CONFIG/software_inventory.json`

## Installed Tools Summary

| Application | Requirement | Status | Verified Version | Verified Executable Path | On `PATH` | Launch Policy |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Antigravity** | Mandatory | Installed | Active session | — | Yes | Active |
| **Python** | Mandatory | Installed | `3.12.10` (64-bit) *(3.15.0 also installed)* | `C:\Users\acer nitro 5\AppData\Local\Programs\Python\Python312\python.exe` | Yes | Automated scripts |
| **Blender** | Mandatory | Installed | `5.3.0` | `D:\Code\Blender\blender.exe` | No | **Ask user first** |
| **GIMP** | Recommended | Installed | `3.2.8` | `D:\Program Files\GIMP 3\bin\gimp-3.2.exe` *(CLI: `gimp-console-3.2.exe`)* | No | **Ask user first** |
| **Blockbench** | Recommended | Installed | `5.2.4` | `D:\Program Files\BlockBench\Blockbench.exe` | No | **Ask user first** |
| **Git** | Recommended | Installed | `2.56.1.windows.1` | `C:\Program Files\Git\cmd\git.exe` | Yes | Standard VCS |
| **FFmpeg** | Optional | Installed | `N-129166-gae9f4540cb-20261121` | `C:\ffmpeg\ffmpeg-master-latest-win64-gpl-shared\ffmpeg-master-latest-win64-gpl-shared\bin\ffmpeg.exe` | Yes | Video/preview encoding |
| **Visual Studio Code** | Optional | Installed | `1.150.0` | `D:\Code\Microsoft VS Code\bin\code.cmd` | Yes | **Ask user first** |

## Pre-Installed Python Packages (Verified via `python -m pip list`)
| Package | Version | Pipeline Use |
| :--- | :--- | :--- |
| `requests` | `2.34.2` | PokéAPI HTTP client & reference downloader |
| `httpx` | `0.29.0` | Optional async/HTTP2 requests |
| `aiohttp` | `3.14.5` | Concurrent cached API/asset requests |
| `pillow` | `13.0.0` | Image dimension, format, and texture inspection |
| `jsonschema` | `4.26.0` | Database and Bedrock JSON schema validation |
| `PyYAML` | `6.0.4` | Config and report support |
| `pydantic` | `2.14.4` | Structured schema models |
| `tqdm` | `4.70.1` | Batch progress indicators |

## Missing Software
- **None.** All mandatory, recommended, and optional applications are verified installed.
