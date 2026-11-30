<img src="assets/logo.png" alt="" width="84" align="right">

# Xenstride Launcher

Pick a runtime, keep its files and versions in one place, and see what happened when a session stops. Xenstride is a Windows desktop launcher for experimental community runtimes. The interface is available in English and French.

**[Get the Windows x64 beta](https://github.com/mkr2tl/xenstride-launcher/releases/tag/v1.0.0-beta.2)** · [Discord](https://discord.gg/V7Ss2GYFZ5) · [Report a problem](https://github.com/mkr2tl/xenstride-launcher/issues/new/choose)

Beta.2 replaces beta.1 and corrects the signed runtime catalogue public-key format.

## Install

1. Download `Xenstride-Launcher-Setup.exe` from the beta release. The release includes the SHA-256 you can compare with `Get-FileHash .\Xenstride-Launcher-Setup.exe` in PowerShell.
2. Run the setup and open **Xenstride Launcher** from Start. The setup installs per user and offers a choice of folder. Windows 10 or 11 x64 is required. If WebView2 is missing, the bundled Microsoft bootstrapper needs Internet access.
3. Complete the hardware check. Use **Runtimes** to see which releases are available for your PC. Choose your own authorized game files if your runtime requires them.

You do not need Git, Rust, Node.js or Visual Studio to use the launcher or install an approved binary. Each runtime has its own hardware requirements. Check its details before downloading.

## Runtimes and sessions

The catalogue shows which projects have an approved Windows package, which are installed, and which are listed for reference. Xenstride verifies approved downloads, can repair changed package files, and keeps earlier installed versions available for rollback. Sessions record process exits and retain local logs. **Diagnostics** can export a report for support.

| Runtime library | Hardware diagnostics |
| --- | --- |
| [![Runtime catalogue and installed versions](assets/runtimes-beta1.png)](assets/runtimes-beta1.png) | [![Hardware and driver information](assets/diagnostics-beta1.png)](assets/diagnostics-beta1.png) |

[See Downloads & Updates](assets/downloads-beta1.png).

See [catalogue and verification notes](docs/VERIFY.md) for the current catalogue revision, update checks and known limitations.

## What to expect from this beta

- Installation and process startup are separate from rendering and gameplay. Runtime support depends on the exact version, driver, hardware and files you supply. The public Xenstride runtime may also require authorized BCPack tables for some workloads. See its release notes.
- The benchmark reads DXGI presentations from the target process. That number cannot establish how many unique frames reached the display.
- The installer is not signed with Windows Authenticode. Windows may show an unknown-publisher warning. The Tauri updater checks a signature on the downloaded update artifact; a SHA-256 identifies a file but does not prove its publisher or safety. See [verification notes](docs/VERIFY.md).
- Game files are never included or downloaded. Review diagnostic reports before attaching them to a public issue.

## Credits

Xenstride is developed by MKR-2TL and Xenstride contributors. The runtime authors maintain their own projects and licenses. Thanks to the [VIctory](https://github.com/Marvisak/VIctory), [fxceless/victory-fork](https://github.com/fxceless/victory-fork) (upstream of the Xenstride runtime), [VIctory-NVIDIA](https://github.com/trustno1-coder/VIctory-NVIDIA), [XSEmu](https://github.com/zortos293/XSEmu), [ScarlettPort](https://github.com/ZigZagBoi1/ScarlettPort), [cool_fox](https://github.com/DoubleGhosty/cool_fox) and [VI-BR-PORT](https://github.com/edsuuu/VI-BR-PORT) maintainers. See the [Xenstride runtime release](https://github.com/mkr2tl/xenstride-public/releases/tag/runtime-v0.5.0) for its upstream credits and corresponding source. Launcher dependency notices are included with the installer.

This repository hosts launcher releases and support. For a security issue, follow the [security policy](SECURITY.md).

## Licence status

This repository distributes the launcher and does not publish its source code.
The launcher source is not publicly licensed here. Dependency notices accompany the installer.
