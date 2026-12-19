<p align="center"><img src="assets/logo.png" alt="Xenstride" width="220"></p>

# Xenstride Launcher

Xenstride is a Windows launcher for community runtimes. Install from the catalogue or import a local build, switch versions, and check diagnostics when a launch fails. Available in English, French and German.

**[Official website: xenstride.com](https://xenstride.com/)**

> [!IMPORTANT]
> **Beta 8.0.2 is a maintenance build.** You can’t launch games from it right now. If you already have 8.0.2, you won’t need to reinstall when maintenance ends.

<!-- RELEASES:START -->
**[Download Xenstride — Beta.9](https://github.com/mkr2tl/xenstride-launcher/releases/download/v1.0.0-beta.9/Xenstride-Launcher-Setup.exe)** · [Release notes](https://github.com/mkr2tl/xenstride-launcher/releases/tag/v1.0.0-beta.9) · [All releases](https://github.com/mkr2tl/xenstride-launcher/releases)

Windows 10 / 11 · x64 · Public beta

## Versions

| Version | Released | Status |
| --- | --- | --- |
| [1.0.0-beta.9](https://github.com/mkr2tl/xenstride-launcher/releases/tag/v1.0.0-beta.9) | Dec 18, 2026 | **Current beta** |
| [1.0.0-beta.8.0.2](https://github.com/mkr2tl/xenstride-launcher/releases/tag/v1.0.0-beta.8.0.2) | Dec 16, 2026 | Previous beta |
| [1.0.0-beta.8.0.1](https://github.com/mkr2tl/xenstride-launcher/releases/tag/v1.0.0-beta.8.0.1) | Dec 16, 2026 | Previous beta |
| [1.0.0-beta.8.0](https://github.com/mkr2tl/xenstride-launcher/releases/tag/v1.0.0-beta.8.0) | Dec 15, 2026 | Previous beta |
| [1.0.0-beta.7.1.2](https://github.com/mkr2tl/xenstride-launcher/releases/tag/v1.0.0-beta.7.1.2) | Dec 14, 2026 | Previous beta |
| [1.0.0-beta.7.1.1](https://github.com/mkr2tl/xenstride-launcher/releases/tag/v1.0.0-beta.7.1.1) | Dec 13, 2026 | Previous beta |
| [1.0.0-beta.7.1](https://github.com/mkr2tl/xenstride-launcher/releases/tag/v1.0.0-beta.7.1) | Dec 13, 2026 | Previous beta |
| [1.0.0-beta.7.0.2](https://github.com/mkr2tl/xenstride-launcher/releases/tag/v1.0.0-beta.7.0.2) | Dec 11, 2026 | Previous beta |
| [1.0.0-beta.7.0.1](https://github.com/mkr2tl/xenstride-launcher/releases/tag/v1.0.0-beta.7.0.1) | Dec 9, 2026 | Previous beta |
| [1.0.0-beta.7](https://github.com/mkr2tl/xenstride-launcher/releases/tag/v1.0.0-beta.7) | Dec 8, 2026 | Previous beta |
| [1.0.0-beta.6.1](https://github.com/mkr2tl/xenstride-launcher/releases/tag/v1.0.0-beta.6.1) | Dec 6, 2026 | Previous beta |
| [1.0.0-beta.6](https://github.com/mkr2tl/xenstride-launcher/releases/tag/v1.0.0-beta.6) | Dec 6, 2026 | Previous beta |
| [1.0.0-beta.5.2](https://github.com/mkr2tl/xenstride-launcher/releases/tag/v1.0.0-beta.5.2) | Dec 2, 2026 | Previous beta |
| [1.0.0-beta.5.1](https://github.com/mkr2tl/xenstride-launcher/releases/tag/v1.0.0-beta.5.1) | Dec 2, 2026 | Previous beta |
| [1.0.0-beta.5](https://github.com/mkr2tl/xenstride-launcher/releases/tag/v1.0.0-beta.5) | Dec 2, 2026 | Previous beta |
| [1.0.0-beta.4](https://github.com/mkr2tl/xenstride-launcher/releases/tag/v1.0.0-beta.4) | Dec 1, 2026 | Previous beta |
| [1.0.0-beta.3](https://github.com/mkr2tl/xenstride-launcher/releases/tag/v1.0.0-beta.3) | Nov 30, 2026 | Previous beta |
| [1.0.0-beta.2](https://github.com/mkr2tl/xenstride-launcher/releases/tag/v1.0.0-beta.2) | Nov 29, 2026 | Previous beta |
| [1.0.0-beta.1](https://github.com/mkr2tl/xenstride-launcher/releases/tag/v1.0.0-beta.1) | Nov 29, 2026 | Previous beta |

<!-- RELEASES:END -->

[Discord](https://discord.gg/V7Ss2GYFZ5) · [Report a problem](https://github.com/mkr2tl/xenstride-launcher/issues/new/choose) · [Verification](docs/VERIFY.md)

## Install or update

1. Download **Xenstride-Launcher-Setup.exe** using the link above.
2. Close running runtime sessions, run the installer, and open Xenstride from the Start menu. If you’re on Beta.6.1, you can get the current beta from **Settings → Updates** instead. The unpublished Beta.6.2 requires the installer above.
3. Follow the setup assistant, select your existing authorized game folder when required, and choose a runtime and an available version from **Library**.

No Git, Rust, Node.js or Visual Studio installation is required to use Xenstride. Microsoft **WebView2** is required; the included Microsoft bootstrapper needs Internet access if WebView2 is missing. Internet access is also needed to refresh metadata and download approved packages.

Updates preserve your launcher preferences, managed runtime files, pinned versions and session history. Signed updates from Beta.5.2 and Beta.6 to Beta.6.1 were tested with isolated profiles, seven verified runtime packages and an inert local fixture. No gameplay validation is implied. Keep your own backups of important files.

## Beta.7 highlights

The Beta.7.0.1 hotfix simplifies Home and prevents NVIDIA-only runtimes from being selected by default on AMD hardware. See the [hotfix notes](https://github.com/mkr2tl/xenstride-launcher/releases/tag/v1.0.0-beta.7.0.1) for details.

- **Optional Discord sign-in.** You can keep using Xenstride without an account.
- **LarpCity in Library:** Windows NVIDIA v1.2.4 and the upstream AMD test build v1.2.4-amd. LarpCity manages its shaders on first launch.
- **Automatic runtime updates are opt-in** and limited to compatible versions approved in the signed catalogue.
- **Designer:** Beta 8 improves theme and preset management and preserves existing local themes.

## Features introduced by Beta.6.1

- **Launch setup:** actionable missing-file and component messages, including verified Hydra stage16.1 setup.
- **Restored cinematic interface:** the previously validated video and artwork, with playback paused during runtime activity.
- **Runtime library:** approved catalogue entries, availability information, version selection and installed-version management.
- **Local imports:** import a Windows EXE, ZIP or folder and select its entry point. Imported software remains your responsibility and requires explicit trust before launch.
- **Verified downloads:** approved SHA-256 digests, resumable transfers and clear errors for unavailable sources.
- **File preservation:** removal and repair distinguish managed package files from modified or user-created files.
- **Sessions and diagnostics:** local history, hardware checks, runtime requirements and support reports that are redacted before export.
- **Benchmarks:** contextual CPU, memory and GPU information, plus DXGI Present measurements when available.
- **Lower background activity:** video stops during sessions, benchmarks and minimisation; static and performance modes are available.

## Interface reference (Beta.6.1)

| Home | Runtime library |
| --- | --- |
| [![Beta.6.1 Home](assets/beta61-home.png)](assets/beta61-home.png) | [![Beta.6.1 Library](assets/beta61-library.png)](assets/beta61-library.png) |

[Hardware and diagnostics](assets/beta61-system.png). Captured from the signed Beta.6.1 launcher on an isolated test profile; these images do not establish game compatibility.

## Requirements and compatibility

- **Windows 10 or Windows 11, x64.** Release validation was performed on Windows 11. See the [Beta.7 release notes](https://github.com/mkr2tl/xenstride-launcher/releases/tag/v1.0.0-beta.7) for test coverage and limitations.
- Hardware, graphics API, driver and storage requirements vary by runtime. Read its requirements and the launcher's assessment before installation.
- Game files are **not included, downloaded or mirrored**. Supply only files you are authorized to use.
- An installed package, a running process, observed rendering and confirmed gameplay are different results. Installation and launch preflight do not certify gameplay across community runtimes.

Upstream availability can change. Some catalogue entries are unavailable or legally withdrawn. Unavailable downloads are reported, and legal withdrawals remain blocked without mirror workarounds. The catalogue is a reviewed list, not a promise that every upstream package remains downloadable.

## Downloads, signatures and Windows security

The current release exposes one user download: **Xenstride-Launcher-Setup.exe**. GitHub lists this SHA-256 for the Beta.8.0.2 installer:

```text
bc3ab76ef574c706a847ebffb362f7be0823ac71242ed598a2f1d46bdc3131bd
```

The updater signature for the current beta is in the [beta update manifest](https://github.com/mkr2tl/xenstride-launcher/releases/download/beta/latest.json). The [verification guide](docs/VERIFY.md) uses Beta.6.1 as an example; always verify the exact version you downloaded.

Launcher updates verify the installer with the **existing production updater key** before installation. This is separate from Windows publisher signing. The installer is **not Authenticode-signed**: Windows can show an unknown-publisher warning, and an active application-control policy may block it. Smart App Control was off on the validation PC; compatibility with it enabled has **not** been established. Do not disable Windows protections to install Xenstride.

Review exported diagnostics before sharing them. Redaction reduces personal information; hardware details and timestamps can still identify a machine. Benchmarks report DXGI Present events when available, rather than guaranteed unique displayed frames.

## Support and credits

For a problem, include the launcher version, runtime and version, graphics driver, reproduction steps and a reviewed diagnostic report in a [GitHub issue](https://github.com/mkr2tl/xenstride-launcher/issues/new/choose). Follow the [security policy](SECURITY.md) for security reports.

Xenstride is developed by MKR-2TL and Xenstride contributors. Community runtime authors maintain their own software and licences. Dependency notices and the licence for the XSEmu project mark accompany the distribution. This repository hosts official downloads, documentation and support; it does not publish the launcher source code or game files.
