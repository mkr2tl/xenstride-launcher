# Download and signature verification — Beta.6.1

The [Beta.6.1 release](https://github.com/mkr2tl/xenstride-launcher/releases/tag/v1.0.0-beta.6.1) contains a single user download, `Xenstride-Launcher-Setup.exe`. Technical files are stored in the separate [beta update channel](https://github.com/mkr2tl/xenstride-launcher/releases/tag/beta):

- [Beta.6.1 SHA-256](https://github.com/mkr2tl/xenstride-launcher/releases/download/beta/SHA256SUMS-1.0.0-beta.6.1.txt)
- [Beta.6.1 updater signature](https://github.com/mkr2tl/xenstride-launcher/releases/download/beta/Xenstride-Launcher-Setup-1.0.0-beta.6.1.exe.sig)
- [Current updater manifest](https://github.com/mkr2tl/xenstride-launcher/releases/download/beta/latest.json)
- [Production updater public key](https://github.com/mkr2tl/xenstride-launcher/releases/download/beta/updater-production.pub)
- [Production catalogue public key](https://github.com/mkr2tl/xenstride-launcher/releases/download/beta/catalogue-production.pub)

## File integrity

Download the installer and the **version-specific** checksum, then run:

```powershell
Get-FileHash .\Xenstride-Launcher-Setup.exe -Algorithm SHA256
```

Compare the complete value with the Beta.6.1 checksum file. A matching checksum establishes file integrity, not publisher identity or absence of malware. GitHub also exposes the asset's SHA-256 digest through its release API.

## Updater signature

The launcher verifies the exact installer bytes against the updater public key already embedded in Beta.5.2. The signature also authenticates the advertised version. `latest.json` carries that signature; the JSON manifest is not signed as a whole.

The published `.pub` and `.sig` files use Tauri's outer Base64 encoding. Decode that outer encoding to recover the standard Minisign public-key and signature text before using an independent Minisign verifier. Verify the trusted version comment as well as the installer signature.

SHA-256 fingerprints of the **decoded 42-byte Minisign public-key records**:

- Updater: `8f72b00eb18fef2f454ced45456259ff29fcd643b52f1244ddb7b6ee8de33300`
- Catalogue: `007510329d875722ca39079b3e87a61767f2b3f2d3868c74bc490f56a3d6af85`

These are the existing production identities, not new signing keys. The catalogue key is distinct from the updater key. Catalogue verification uses the envelope's original UTF-8 `document` bytes, without JSON reserialization.

## Windows publisher signing

The installer is not Authenticode-signed. An unknown-publisher warning or application-control block can occur. Smart App Control was disabled on the validation PC; compatibility with that protection enabled was not established. Do not bypass an actual security block or disable Windows protections.

## Runtime catalogue

The launcher combines its embedded reviewed catalogue with verified signed decisions from the production catalogue channel. Availability, lifecycle status and installability are separate: an approved entry may currently have no downloadable version. Legal withdrawals remain blocked and are not redirected to mirrors.

Game files are not included. Installing or starting a runtime does not prove that a game renders or works correctly.
