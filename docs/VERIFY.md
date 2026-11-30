# Download and signature verification

The [beta.2 release](https://github.com/mkr2tl/xenstride-launcher/releases/tag/v1.0.0-beta.2) publishes an installer and SHA256SUMS.txt.
The installer's SHA-256, as listed in the release's `SHA256SUMS.txt` and
checked against a downloaded copy on 2026-11-30, is:

`85e56a70e75b4c108a37fcde53c4dc8a0aae915d49ec04b1b230be319f2b54ab`

Compare the downloaded file with the checksum in the release. This verifies
integrity, not publisher identity or absence of malware.

The Tauri update feed includes signatures for update artifacts; the feed itself
must not be described as signed in its entirety. The catalogue uses a separate
signed-document envelope. The two public verification keys and their fingerprints
are not published here yet.

<!-- OWNER INPUT REQUIRED: publish verified public keys only, key fingerprints,
exact encoding, signing-byte extraction procedure and rotation/revocation policy. -->

Independent Minisign verification requires the exact original signed bytes,
correctly decoded signature and trusted public key. Do not reserialize the
catalogue JSON or assume the signature encoding before verifying it against
the production format. No independent signature verification is claimed here.
See [Tauri updater documentation](https://v2.tauri.app/plugin/updater/).

## Runtime catalogue

The signed remote catalogue (`catalogue.json` on the `catalogue` release,
revision 2026113001) lists one runtime entry: Xenstride `runtime-v0.5.0`. The
other runtimes shown in the application do not come from that document.
<!-- OWNER INPUT REQUIRED: state where the other runtime entries come from (embedded catalogue?) and the exact refresh rules. -->

Known errors in revision 2026113001, to be corrected in the next signed revision:
the Xenstride entry cites "cool_fox release README" as the source of its
requirements, gives its licence as `GPL-3.0` instead of `GPL-3.0-or-later`, has
a mis-encoded French summary, and lists no tested hardware while its known
issues mention an internal RX 9060 XT session.

A beta.1 to beta.2 update and catalogue refresh were observed on the owner's
PC after a manual update check. Other machine results and automatic startup
checks are not independently validated.

<!-- OWNER INPUT REQUIRED: confirm the launcher licensing terms; no new licence is proposed. -->
