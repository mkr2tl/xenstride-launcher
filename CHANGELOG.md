# Launcher changelog

Development of Xenstride Launcher has ended. Beta 8.0.1 is the final Legacy release. We are now working on Xenstride Next, a separate project in experimental development. We are not announcing features or a release date.

The complete notes for each version are available in [GitHub Releases](https://github.com/mkr2tl/xenstride-launcher/releases). See the [README](README.md) for the current download.

<!-- RELEASES:START -->
## Release notes by version

- [1.0.0-beta.9](#legacy-beta9-history) — Dec 18, 2026
- [1.0.0-beta.8.0.2](#legacy-beta802-history) — Dec 16, 2026
- [1.0.0-beta.8.0.1](https://github.com/mkr2tl/xenstride-launcher/releases/tag/v1.0.0-beta.8.0.1) — Dec 16, 2026
- [1.0.0-beta.8.0](https://github.com/mkr2tl/xenstride-launcher/releases/tag/v1.0.0-beta.8.0) — Dec 15, 2026
- [1.0.0-beta.7.1.2](https://github.com/mkr2tl/xenstride-launcher/releases/tag/v1.0.0-beta.7.1.2) — Dec 14, 2026
- [1.0.0-beta.7.1.1](https://github.com/mkr2tl/xenstride-launcher/releases/tag/v1.0.0-beta.7.1.1) — Dec 13, 2026
- [1.0.0-beta.7.1](https://github.com/mkr2tl/xenstride-launcher/releases/tag/v1.0.0-beta.7.1) — Dec 13, 2026
- [1.0.0-beta.7.0.2](https://github.com/mkr2tl/xenstride-launcher/releases/tag/v1.0.0-beta.7.0.2) — Dec 11, 2026
- [1.0.0-beta.7.0.1](https://github.com/mkr2tl/xenstride-launcher/releases/tag/v1.0.0-beta.7.0.1) — Dec 9, 2026
- [1.0.0-beta.7](https://github.com/mkr2tl/xenstride-launcher/releases/tag/v1.0.0-beta.7) — Dec 8, 2026
- [1.0.0-beta.6.1](https://github.com/mkr2tl/xenstride-launcher/releases/tag/v1.0.0-beta.6.1) — Dec 6, 2026
- [1.0.0-beta.6](https://github.com/mkr2tl/xenstride-launcher/releases/tag/v1.0.0-beta.6) — Dec 6, 2026
- [1.0.0-beta.5.2](https://github.com/mkr2tl/xenstride-launcher/releases/tag/v1.0.0-beta.5.2) — Dec 2, 2026
- [1.0.0-beta.5.1](https://github.com/mkr2tl/xenstride-launcher/releases/tag/v1.0.0-beta.5.1) — Dec 2, 2026
- [1.0.0-beta.5](https://github.com/mkr2tl/xenstride-launcher/releases/tag/v1.0.0-beta.5) — Dec 2, 2026
- [1.0.0-beta.4](https://github.com/mkr2tl/xenstride-launcher/releases/tag/v1.0.0-beta.4) — Dec 1, 2026
- [1.0.0-beta.3](https://github.com/mkr2tl/xenstride-launcher/releases/tag/v1.0.0-beta.3) — Nov 30, 2026
- [1.0.0-beta.2](https://github.com/mkr2tl/xenstride-launcher/releases/tag/v1.0.0-beta.2) — Nov 29, 2026
- [1.0.0-beta.1](https://github.com/mkr2tl/xenstride-launcher/releases/tag/v1.0.0-beta.1) — Nov 29, 2026

<!-- RELEASES:END -->

## [1.0.0-beta.6](https://github.com/mkr2tl/xenstride-launcher/releases/tag/v1.0.0-beta.6) — 2026-12-06

Xenstride Beta.6 improves runtime management, protects existing installations, and introduces a clearer launcher interface in English and French.

### Highlights

- Manage approved runtime versions and local EXE, ZIP or folder imports from the library.
- Preserve existing preferences, installed runtimes, pinned versions and session history when upgrading from Beta.5.2.
- Resume interrupted downloads and verify approved packages against their recorded SHA-256 digests.
- Keep user-created and modified files when removing or repairing managed runtime installations.
- Review hardware requirements, session history, local diagnostics and benchmark results with clearer evidence labels.
- Reduce background activity during sessions, benchmarks and window minimisation.

### Install or update

Download **Xenstride-Launcher-Setup.exe** below, or use the launcher's update check. Close running sessions before updating. The installer targets the current Windows user; development tools are not required. Microsoft WebView2 is required and its bootstrapper may need Internet access.

Approved launcher updates are verified with the existing production updater key. [Checksums and verification details](https://github.com/mkr2tl/xenstride-launcher/blob/main/docs/VERIFY.md) are kept separately from the user download.

### Compatibility and known limitations

Windows 10/11 x64 is the supported target; this release was exercised on Windows 11. Individual runtime requirements and results depend on the hardware, graphics driver and user-supplied files. Game files are not included or downloaded.

Some upstream runtime links are unavailable. Withdrawn projects remain blocked; they are not replaced with mirrors. An installed package or a started process does not establish gameplay compatibility.

Benchmarks measure DXGI Present events when available, rather than guaranteed displayed frames. Missing frame measurements are reported explicitly. Review exported diagnostics before sharing them.

The installer is not Authenticode-signed. Windows may show an unknown-publisher warning or block it under an active application-control policy. Compatibility with Smart App Control enabled has not been established; do not disable Windows protections to install it.


## Historical notes (Beta.1–Beta.5)

### [1.0.0-beta.5](https://github.com/mkr2tl/xenstride-launcher/releases/tag/v1.0.0-beta.5) — 2026-12-02

- Home plays the authorised cinematic shipped with the installer; Diagnostics names the reason when it is not playing.
- The catalogue lists 19 entries: 11 installable, 3 source-only and 5 retired after legal takedowns. Eight runtimes were added.
- Natural version ordering for non-SemVer tags, with approved-update notices shown once per session.
- Failed launcher update signatures are discarded; network interruptions are reported as retryable.

### [1.0.0-beta.4](https://github.com/mkr2tl/xenstride-launcher/releases/tag/v1.0.0-beta.4) — 2026-12-01

- Selected runtime versions and manual pins are preserved; the version menu supports scrolling and keyboard navigation.
- Duplicate install requests share one queue entry; interrupted downloads can be resumed.
- Custom runtime import from folders or ZIP archives, with confirmation before first unverified launch.
- Catalogue refresh fallback, runtime suggestions and cinematic resource handling.

### [1.0.0-beta.3](https://github.com/mkr2tl/xenstride-launcher/releases/tag/v1.0.0-beta.3) — 2026-11-30

- Automatic startup checks for launcher updates, explicit Latest available runtime mode and cinematic recovery.
- Anonymized diagnostics, local logs and Discord Rich Presence improvements.
- Release notes document a known VIctory-NVIDIA installation detection issue and validation limits.

### 1.0.0-beta.2 — 2026-11-29

- Corrected the format of the embedded public key used for signed runtime catalogue verification.
- The owner reported a successful in-app upgrade from beta.1 after a manual check.
- Full post-mortem and regression evidence are pending review of the private source.

### 1.0.0-beta.1 — 2026-11-29

- Initial public experimental beta.


<a id="legacy-beta802-history"></a>

## Archived release record: v1.0.0-beta.8.0.2

Historical notes, retained as originally published. This version is not the Legacy download.

## Temporary maintenance



Beta 8.0.2 opens to a maintenance screen. Your saves, installed runtimes and settings are left as they are. You can install the next update from that screen.




<a id="legacy-beta9-history"></a>

## Archived release record: v1.0.0-beta.9

Historical notes, retained as originally published. This version is not the Legacy download.

# Xenstride Launcher Beta 9



Approved for publication.



Version: `1.0.0-beta.9`



## What's new



Xenstride Launcher is back in full. Beta 9 replaces the temporary Beta 8.0.2 maintenance screen with the complete app: Home, Library, Downloads, Settings, Designer, Account and Winter Vault.



The built-in install assistant is back too. It installs the game from the included torrent and copies the companion executable into the folder you choose. If you already have the game, the "I already have the game" option is still there.



## Improvements and fixes



- The installer blocks unsafe folders, like a whole drive, and checks free space and write access before it starts.

- Download progress now shows 1% as soon as data arrives instead of staying at 0%.

- File verification messages are clearer.

- New Designer libraries no longer show a repair warning before you save a theme.

- Uninstalling keeps files you changed or added yourself.



## Notes



- Beta 9 is for Windows x64 only. Linux, macOS and Steam Deck are not supported.

- The official installer comes with a Minisign updater signature and a SHA-256 checksum. It does not have a Windows Authenticode signature. Check the official package before running it.
