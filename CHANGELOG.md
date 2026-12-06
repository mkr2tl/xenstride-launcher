# Launcher changelog

The complete notes for each version are available in [GitHub Releases](https://github.com/mkr2tl/xenstride-launcher/releases). See the [README](README.md) for the current download.

<!-- RELEASES:START -->
## Release notes by version

- [1.0.0-beta.6](https://github.com/mkr2tl/xenstride-launcher/releases/tag/v1.0.0-beta.6) — Dec 6, 2026
- [1.0.0-beta.5.2](https://github.com/mkr2tl/xenstride-launcher/releases/tag/v1.0.0-beta.5.2) — Dec 2, 2026
- [1.0.0-beta.5.1](https://github.com/mkr2tl/xenstride-launcher/releases/tag/v1.0.0-beta.5.1) — Dec 2, 2026
- [1.0.0-beta.5](https://github.com/mkr2tl/xenstride-launcher/releases/tag/v1.0.0-beta.5) — Dec 2, 2026
- [1.0.0-beta.4](https://github.com/mkr2tl/xenstride-launcher/releases/tag/v1.0.0-beta.4) — Dec 1, 2026
- [1.0.0-beta.3](https://github.com/mkr2tl/xenstride-launcher/releases/tag/v1.0.0-beta.3) — Nov 30, 2026
- [1.0.0-beta.2](https://github.com/mkr2tl/xenstride-launcher/releases/tag/v1.0.0-beta.2) — Nov 29, 2026
- [1.0.0-beta.1](https://github.com/mkr2tl/xenstride-launcher/releases/tag/v1.0.0-beta.1) — Nov 29, 2026

<!-- RELEASES:END -->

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
