<p align="center">
  <img src="assets/logo.png" alt="Xenstride" width="240">
</p>

<h1 align="center">Xenstride Launcher</h1>

A Windows launcher for experimental community runtimes. Install supported packages, switch versions, launch sessions and access diagnostics from one place. Available in English and French.

Built with Rust, Tauri and TypeScript. This is the official public release and support repository.

<!-- RELEASES:START -->
**[Download Xenstride — Beta.5](https://github.com/mkr2tl/xenstride-launcher/releases/download/v1.0.0-beta.5/Xenstride-Launcher-Setup.exe)** · [Release notes](https://github.com/mkr2tl/xenstride-launcher/releases/tag/v1.0.0-beta.5) · [All releases](https://github.com/mkr2tl/xenstride-launcher/releases)

Windows 10 / 11 · x64 · Public beta

## Versions

| Version | Released | Status |
| --- | --- | --- |
| [1.0.0-beta.5](https://github.com/mkr2tl/xenstride-launcher/releases/tag/v1.0.0-beta.5) | Dec 2, 2026 | **Current beta** |
| [1.0.0-beta.4](https://github.com/mkr2tl/xenstride-launcher/releases/tag/v1.0.0-beta.4) | Dec 1, 2026 | Previous beta |
| [1.0.0-beta.3](https://github.com/mkr2tl/xenstride-launcher/releases/tag/v1.0.0-beta.3) | Nov 30, 2026 | Previous beta |
| [1.0.0-beta.2](https://github.com/mkr2tl/xenstride-launcher/releases/tag/v1.0.0-beta.2) | Nov 29, 2026 | Previous beta |
| [1.0.0-beta.1](https://github.com/mkr2tl/xenstride-launcher/releases/tag/v1.0.0-beta.1) | Nov 29, 2026 | Previous beta |

<!-- RELEASES:END -->

[Discord](https://discord.gg/V7Ss2GYFZ5) · [Report a problem](https://github.com/mkr2tl/xenstride-launcher/issues/new/choose) · [Changelog](CHANGELOG.md)

## Install

1. Download the Windows installer above (or choose a version from the table).
2. Run `Xenstride-Launcher-Setup.exe` and open Xenstride from the Start menu. If WebView2 is missing, the Microsoft bootstrapper needs Internet access.
3. Complete the hardware check, then open **Runtimes** to choose a supported package. Select your own authorized game files when required.

No Git, Rust, Node.js or Visual Studio installation is required to use the launcher or install approved binaries. Check each runtime's hardware requirements first.

## Runtimes and sessions

The catalogue lists approved Windows packages, installed versions and reference projects. Xenstride verifies approved downloads, can repair changed files and keeps earlier installed versions for rollback. Session logs and diagnostic reports are available for troubleshooting.

| Runtime library | Hardware diagnostics |
| --- | --- |
| [![Runtime catalogue](assets/runtimes-beta1.png)](assets/runtimes-beta1.png) | [![Hardware diagnostics](assets/diagnostics-beta1.png)](assets/diagnostics-beta1.png) |

[Downloads & Updates](assets/downloads-beta1.png) · Screenshots from Beta.1; the current interface may differ.

## Before installing

- This is experimental software. Installation, process startup, rendering and gameplay are separate results; compatibility depends on the runtime, hardware, driver and files supplied.
- The installer is not Authenticode-signed. Windows may show an unknown-publisher warning. Compare the installer with the SHA-256 file attached to its release; a matching hash does not establish publisher identity or safety. Launcher updates use separate artifact signatures.
- Game files are not included or downloaded. Review diagnostic reports before sharing them.
- The benchmark measures DXGI presentations, not unique displayed frames.

See [download and signature verification](docs/VERIFY.md) for details.

## Credits

Xenstride is developed by MKR-2TL and Xenstride contributors. The runtime authors maintain their own projects and licenses. Thanks to the [VIctory](https://github.com/Marvisak/VIctory), [fxceless/victory-fork](https://github.com/fxceless/victory-fork) (upstream of the Xenstride runtime), [VIctory-NVIDIA](https://github.com/trustno1-coder/VIctory-NVIDIA), [XSEmu](https://github.com/zortos293/XSEmu), [ScarlettPort](https://github.com/ZigZagBoi1/ScarlettPort), [cool_fox](https://github.com/DoubleGhosty/cool_fox) and [VI-BR-PORT](https://github.com/edsuuu/VI-BR-PORT) maintainers. See the [Xenstride runtime release](https://github.com/mkr2tl/xenstride-public/releases/tag/runtime-v0.5.0) for its upstream credits and corresponding source. Launcher dependency notices are included with the installer.

This repository hosts launcher releases and support. For a security issue, follow the [security policy](SECURITY.md).

## Licence status

This repository distributes the launcher and does not publish its source code.
The launcher source is not publicly licensed here. Dependency notices accompany the installer.
