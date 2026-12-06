<p align="center">
  <img src="assets/logo.png" alt="Xenstride" width="240">
</p>

<h1 align="center">Xenstride Launcher</h1>

A Windows launcher for experimental community runtimes. Install supported packages, switch versions, launch sessions and access diagnostics from one place. Available in English and French.
Built with Rust, Tauri and TypeScript. This is the official public release and support repository.

<!-- RELEASES:START -->
**[Download Xenstride — Beta.6](https://github.com/mkr2tl/xenstride-launcher/releases/download/v1.0.0-beta.6/Xenstride-Launcher-Setup.exe)** · [Release notes](https://github.com/mkr2tl/xenstride-launcher/releases/tag/v1.0.0-beta.6) · [All releases](https://github.com/mkr2tl/xenstride-launcher/releases)

Windows 10 / 11 · x64 · Public beta

## Versions

| Version | Released | Status |
| --- | --- | --- |
| [1.0.0-beta.6](https://github.com/mkr2tl/xenstride-launcher/releases/tag/v1.0.0-beta.6) | Dec 6, 2026 | **Current beta** |
| [1.0.0-beta.5.2](https://github.com/mkr2tl/xenstride-launcher/releases/tag/v1.0.0-beta.5.2) | Dec 2, 2026 | Previous beta |
| [1.0.0-beta.5.1](https://github.com/mkr2tl/xenstride-launcher/releases/tag/v1.0.0-beta.5.1) | Dec 2, 2026 | Previous beta |
| [1.0.0-beta.5](https://github.com/mkr2tl/xenstride-launcher/releases/tag/v1.0.0-beta.5) | Dec 2, 2026 | Previous beta |
| [1.0.0-beta.4](https://github.com/mkr2tl/xenstride-launcher/releases/tag/v1.0.0-beta.4) | Dec 1, 2026 | Previous beta |
| [1.0.0-beta.3](https://github.com/mkr2tl/xenstride-launcher/releases/tag/v1.0.0-beta.3) | Nov 30, 2026 | Previous beta |
| [1.0.0-beta.2](https://github.com/mkr2tl/xenstride-launcher/releases/tag/v1.0.0-beta.2) | Nov 29, 2026 | Previous beta |
| [1.0.0-beta.1](https://github.com/mkr2tl/xenstride-launcher/releases/tag/v1.0.0-beta.1) | Nov 29, 2026 | Previous beta |

<!-- RELEASES:END -->

[Discord](https://discord.gg/V7Ss2GYFZ5) · [Report a problem](https://github.com/mkr2tl/xenstride-launcher/issues/new/choose) · [Changelog](CHANGELOG.md)

## Install

1. Download the Windows installer above. That link is regenerated from the most recent complete release, so it always names the current beta; every earlier version stays in [All releases](https://github.com/mkr2tl/xenstride-launcher/releases).
2. Run `Xenstride-Launcher-Setup.exe` and open Xenstride from the Start menu.
If WebView2 is missing, the Microsoft bootstrapper needs Internet access.
3. Complete the hardware check, then open **Runtimes** to choose a supported package. Select your own authorized game files when required.

No Git, Rust, Node.js or Visual Studio installation is required to use the launcher or install approved binaries.
Check each runtime's hardware requirements first.

## Launcher features and upgrades

The launcher plays the authorised Home cinematic inside the installed application, explains in Diagnostics why the background is not playing, and lists 19 catalogue entries: 11 installable packages, 3 source-only projects and 5 entries retired after legal takedowns. [Beta.5 release notes](https://github.com/mkr2tl/xenstride-launcher/releases/tag/v1.0.0-beta.5)

Upgrading from Beta.4 keeps the profile as it is: language, background mode, transparency, UI scale, folders, favourites, installed runtimes and their pinned versions, and the session history.

## Runtimes and sessions

The catalogue holds 19 entries: 11 installable Windows packages, 3 source-only projects documented with their build instructions, and 5 retired projects. Xenstride verifies approved downloads against pinned SHA-256 digests, can repair changed files and keeps earlier installed versions for rollback.
Session logs and diagnostic reports are available for troubleshooting.

Five projects answer HTTP 451 and are retired: VIctory, fxceless/victory-fork, VIctory-NVIDIA, ScarlettPort and VI-BR-PORT. They stay listed with the **Retired** status so an existing installation and its pinned version keep working, and they are never offered again. Nothing from a withdrawn repository is downloaded, mirrored or redistributed.

| Runtime library | Hardware diagnostics |
| --- | --- |
| [![Runtime catalogue](assets/runtimes-beta1.png)](assets/runtimes-beta1.png) | [![Hardware diagnostics](assets/diagnostics-beta1.png)](assets/diagnostics-beta1.png) |

[Downloads & Updates](assets/downloads-beta1.png) · Screenshots from Beta.1; the current interface may differ.

## Before installing

- This is experimental software. Installation, process startup, rendering and gameplay are separate results; compatibility depends on the runtime, hardware, driver and files supplied.
- The installer is not Authenticode-signed.
Windows may show an unknown-publisher warning. Compare the installer with the `SHA256SUMS.txt` attached to its release; a matching hash does not establish publisher identity or safety. Launcher updates use separate artifact signatures.
- Game files are not included or downloaded. Review diagnostic reports before sharing them.
- The benchmark measures DXGI presentations, not unique displayed frames.

See [download and signature verification](docs/VERIFY.md) for details.

## Credits

Xenstride is developed by MKR-2TL and Xenstride contributors. The runtime authors maintain their own projects and licenses. The catalogue credits the maintainers of the 14 active entries (11 installable and 3 source-only): `xenstride`, `ccs03`, `cool-fox`, `leonida-windows`, `lowvi`, `oldwolf-rx580`, `victory-amd-eikkapine`, `victory-hydra`, `victory-lite-didgori`, `victory-rdna4-hexnomad`, `victory-rtx3050`, `victory-unified-keel`, `viport` and `xsemu`.

The maintainers of VIctory, fxceless/victory-fork, VIctory-NVIDIA, ScarlettPort and VI-BR-PORT are credited without links: their repositories answered HTTP 451 and are retained only as retired catalogue entries. See the [Xenstride runtime release](https://github.com/mkr2tl/xenstride-public/releases/tag/runtime-v0.5.0) for its upstream credits and corresponding source. Launcher dependency notices are included with the installer.
This repository hosts launcher releases and support. For a security issue, follow the [security policy](SECURITY.md).

## Licence status

This repository distributes the launcher and does not publish its source code.
The launcher source is not publicly licensed here. Dependency notices accompany the installer.
