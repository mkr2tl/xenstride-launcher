"""Synchronize the public download links with published launcher releases."""
import base64
import datetime as dt
import json
import os
import re
import sys
import urllib.request

START = "<!-- RELEASES:START -->"
END = "<!-- RELEASES:END -->"
SETUP = "Xenstride-Launcher-Setup.exe"
SUMS = "SHA256SUMS.txt"
TAG = re.compile(r"v(\d+)\.(\d+)\.(\d+)(?:-(alpha|beta|rc)\.(\d+(?:\.\d+)*))?")

def select(releases, repo):
    items = []
    for release in releases:
        match = TAG.fullmatch(release.get("tag_name", ""))
        if not match or release.get("draft") or not release.get("published_at"):
            continue
        tag = match.group()
        base = f"https://github.com/{repo}/releases"
        assets = {a["name"]: a for a in release.get("assets", []) if a.get("state") == "uploaded" and a.get("size", 0) > 0}
        if SETUP not in assets or not re.fullmatch(r"sha256:[a-f0-9]{64}", assets[SETUP].get("digest", "")):
            continue
        download = f"{base}/download/{tag}/{SETUP}"
        if assets[SETUP].get("browser_download_url") != download:
            continue
        date = dt.date.fromisoformat(release["published_at"][:10])
        major, minor, patch, stage, number = match.groups()
        key = (int(major), int(minor), int(patch), {"alpha": 0, "beta": 1, "rc": 2, None: 3}[stage], tuple(map(int, number.split("."))) if number else ())
        items.append((key, tag[1:], date, f"{base}/tag/{tag}", download, stage, release.get("prerelease", False)))
    return sorted(items, reverse=True)

def date_label(date):
    return f"{date:%b} {date.day}, {date.year}"

def blocks(items, repo):
    if not items:
        raise RuntimeError("No complete public launcher release found; refusing to overwrite links")
    _, version, _, notes, download, stage, pre = items[0]
    label = f"Beta.{version.split('-beta.', 1)[1]}" if version.startswith("1.0.0-beta.") else version
    channel = "Public beta" if stage == "beta" else ("Pre-release" if pre or stage else "Public release")
    rows = []
    links = []
    for i, (_, ver, date, url, _, kind, preview) in enumerate(items):
        status = ("Current" if i == 0 else "Previous") + (" beta" if kind == "beta" else (" pre-release" if preview or kind else " release"))
        if i == 0:
            status = f"**{status}**"
        rows.append(f"| [{ver}]({url}) | {date_label(date)} | {status} |")
        links.append(f"- [{ver}]({url}) — {date_label(date)}")
    readme = "\n".join([
        START,
        f"**[Download Xenstride — {label}]({download})** · [Release notes]({notes}) · [All releases](https://github.com/{repo}/releases)",
        "", f"Windows 10 / 11 · x64 · {channel}", "", "## Versions", "",
        "| Version | Released | Status |", "| --- | --- | --- |", *rows, "", END,
    ])
    changelog = "\n".join([START, "## Release notes by version", "", *links, "", END])
    return {"README.md": readme, "CHANGELOG.md": changelog}

def replace_block(text, block):
    if text.count(START) != 1 or text.count(END) != 1 or text.index(START) >= text.index(END):
        raise RuntimeError("Missing or duplicate release markers; refusing to overwrite document")
    return text[:text.index(START)] + block + text[text.index(END) + len(END):]

def api(path, payload=None, *, method=None):
    req = urllib.request.Request(
        "https://api.github.com" + path,
        data=None if payload is None else json.dumps(payload).encode(),
        headers={"Authorization": "Bearer " + os.environ["GH_TOKEN"],
                 "Accept": "application/vnd.github+json",
                 "X-GitHub-Api-Version": "2022-11-28",
                 "Content-Type": "application/json",
                 "User-Agent": "xenstride-release-docs"},
        method=method or ("GET" if payload is None else "PUT"),
    )
    with urllib.request.urlopen(req, timeout=30) as response:
        return json.load(response)

def sync_beta_channel(repo, releases):
    # This release carries the updater manifest; only repair the known stale
    # documentation link. Leave custom descriptions and all assets untouched.
    channel = next((r for r in releases if r.get("tag_name") == "beta"
                    and r.get("prerelease") and not r.get("draft")), None)
    if not channel:
        return
    path = f"/repos/{repo}/releases/{int(channel['id'])}"
    live = api(path)
    if live.get("tag_name") != "beta" or not live.get("prerelease") or live.get("draft"):
        return
    body = live.get("body") or ""
    old = f"[Xenstride Launcher 1.0.0-beta.3 release](https://github.com/{repo}/releases/tag/v1.0.0-beta.3)"
    new = f"[current Xenstride download in the README](https://github.com/{repo}#xenstride-launcher)"
    revised = body.replace(old, new) if body.count(old) == 1 else body
    # Match the generated technical copy, leaving any custom prose intact.
    version = r"v1\.0\.0-beta\.\d+(?:\.\d+)*"
    manual = (r"^For the application download, use \*\*\[Xenstride Launcher Beta\.\d+(?:\.\d+)*\]"
              + r"\(https://github\.com/" + re.escape(repo) + r"/releases/tag/" + version + r"\)\*\*\.$")
    revised = re.sub(manual, f"For the application download, use the [download link in the README](https://github.com/{repo}#install-or-update).",
                     revised, flags=re.MULTILINE)
    manifest = r"^The manifest points to the immutable installer on `" + version + r"`\."
    revised = re.sub(manifest, "The manifest points to the immutable installer for the current beta.", revised, flags=re.MULTILINE)
    if revised != body:
        api(path, {"body": revised}, method="PATCH")
        print("Updated the manual download link in the beta channel")


def main():
    repo = os.environ["GITHUB_REPOSITORY"]
    releases = []
    page = 1
    while True:
        batch = api(f"/repos/{repo}/releases?per_page=100&page={page}")
        releases.extend(batch)
        if len(batch) < 100:
            break
        page += 1
    updates = blocks(select(releases, repo), repo)
    branch = api(f"/repos/{repo}")["default_branch"]
    pending = []
    for path, block in updates.items():
        current = api(f"/repos/{repo}/contents/{path}?ref={branch}")
        old = base64.b64decode(current["content"]).decode("utf-8")
        new = replace_block(old, block)
        if old != new:
            pending.append((path, current["sha"], new))
    for path, sha, new in pending:
        api(f"/repos/{repo}/contents/{path}", {
            "message": f"docs: sync public releases in {path}",
            "content": base64.b64encode(new.encode()).decode(),
            "sha": sha, "branch": branch,
        })
        print(f"Updated {path}")
    if not pending:
        print("Release links already up to date")
    sync_beta_channel(repo, releases)

def self_test():
    repo = "example/launcher"
    def rel(tag, draft=False, complete=True):
        return {"tag_name": tag, "draft": draft, "prerelease": True,
                "published_at": "2026-12-01T10:00:00Z",
                "assets": [{"name": n, "state": "uploaded", "size": 1, "digest": "sha256:" + "a" * 64,
                            "browser_download_url": f"https://github.com/{repo}/releases/download/{tag}/{n}"}
                           for n in ([SETUP] if complete else [])]}
    items = select([rel("v1.0.0-beta.4"), rel("v1.0.0-beta.10"), rel("v1.0.0-beta.11", draft=True),
                    rel("v1.0.0-beta.12", complete=False), rel("catalogue"), rel("beta")], repo)
    assert [i[1] for i in items] == ["1.0.0-beta.10", "1.0.0-beta.4"]
    docs = blocks(items, repo)
    assert "Download Xenstride — Beta.10" in docs["README.md"]
    assert "beta.11" not in docs["CHANGELOG.md"]
    original = "intro\n" + START + "\nold\n" + END + "\nfooter\n"
    new = replace_block(original, docs["README.md"])
    assert new.startswith("intro\n") and new.endswith("\nfooter\n")
    assert replace_block(new, docs["README.md"]) == new
    assert select([rel("v1.0.0-beta.1"), rel("v1.0.0")], repo)[0][1] == "1.0.0"
    hotfixes = select([rel("v1.0.0-beta.5.2"), rel("v1.0.0-beta.5.10"),
                       rel("v1.0.0-beta.6"), rel("v1.0.0-beta.5"),
                       rel("v1.0.0-beta.5.1"), rel("v1.0.0-beta.5.11", complete=False)], repo)
    assert [i[1] for i in hotfixes] == ["1.0.0-beta.6", "1.0.0-beta.5.10", "1.0.0-beta.5.2",
                                        "1.0.0-beta.5.1", "1.0.0-beta.5"]
    assert "Download Xenstride — Beta.5.1" in blocks(hotfixes[3:], repo)["README.md"]
    assert hotfixes[3][4].endswith("/v1.0.0-beta.5.1/" + SETUP)
    for action in (lambda: blocks([], repo), lambda: replace_block("no markers", "x")):
        try:
            action()
        except RuntimeError:
            pass
        else:
            raise AssertionError("Expected refusal")
    print("Release sync self-tests passed")

if __name__ == "__main__":
    self_test()
    if "--test" not in sys.argv:
        main()
