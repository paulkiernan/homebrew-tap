"""Update only the version, digest and signing instructions in our cask."""
import hashlib
import json
import os
from pathlib import Path
import plistlib
import re
import subprocess
import tempfile

REPO = "paulkiernan/gibson-screensaver"
CASK = Path(__file__).resolve().parents[1] / "Casks/gibson-screensaver.rb"
ASSET = "Gibson.saver.zip"
UNSIGNED = "    This release is ad-hoc signed."


def download(url):
    # Hosted runners share unauthenticated API quotas. Use the job token
    # for GitHub metadata only, never for the redirected asset downloads.
    if url.startswith("https://api.github.com/") and os.environ.get("GH_TOKEN"):
        return subprocess.check_output(["gh", "api", url], timeout=90)
    return subprocess.check_output(
        ["curl", "--proto", "=https", "-fsSL", "--retry", "3", "--max-time", "90", url]
    )


def version(tag):
    part = r"(?:0|[1-9][0-9]*)"
    meta = r"(?:\+[0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*)?"
    if not re.fullmatch(rf"{part}\.{part}\.{part}{meta}", tag):
        raise ValueError(f"Expected a stable release, got {tag!r}")
    return tuple(map(int, tag.split("+")[0].split(".")))


def verify_bundle(archive, tag):
    with tempfile.TemporaryDirectory() as temp:
        path = Path(temp) / ASSET
        path.write_bytes(archive)
        subprocess.run(["ditto", "-x", "-k", path, temp], check=True)
        bundle = Path(temp) / "Gibson.saver"
        info = plistlib.loads((bundle / "Contents/Info.plist").read_bytes())
        if (info["CFBundleIdentifier"] != "org.hackthegibson.TheGibson"
                or info["CFBundleShortVersionString"] != tag
                or info["LSMinimumSystemVersion"] != "14.0"):
            raise ValueError("Unexpected bundle identity, version or minimum macOS")
        subprocess.run(["lipo", bundle / "Contents/MacOS/Gibson",
                        "-verify_arch", "arm64", "x86_64"], check=True)
        subprocess.run(["codesign", "--verify", "--strict", "--all-architectures", bundle], check=True)
        signature = subprocess.check_output(["codesign", "-dv", bundle], stderr=subprocess.STDOUT)
        if b"Signature=adhoc" in signature.splitlines():
            return False
        subprocess.run(["xcrun", "stapler", "validate", bundle], check=True)
        return True


def update(cask, tag, digest, notarized):
    if not notarized and UNSIGNED not in cask:
        raise ValueError("Refusing to downgrade from notarized to ad-hoc")
    if notarized and UNSIGNED in cask:
        start = cask.index(UNSIGNED)
        cask = cask[:start] + cask[cask.index('    Select "The Gibson"', start):]
    for key, value in (("version", tag), ("sha256", digest)):
        cask, count = re.subn(rf'^  {key} "[^"]+"$', f'  {key} "{value}"', cask, flags=re.M)
        if count != 1:
            raise ValueError(f"Expected exactly one {key}")
    return cask


def main():
    api = f"https://api.github.com/repos/{REPO}"
    release = json.loads(download(f"{api}/releases/latest"))
    tag = release["tag_name"]
    cask = CASK.read_text()
    current = re.search(r'^  version "([^"]+)"$', cask, re.M)[1]
    if release["draft"] or release["prerelease"] or version(tag) < version(current):
        raise ValueError(f"Refusing release {tag}")
    base = f"https://github.com/{REPO}/releases/download/{tag}"
    archive = download(f"{base}/{ASSET}")
    digest = hashlib.sha256(archive).hexdigest()
    sums = download(f"{base}/SHA256SUMS").decode().splitlines()
    if [line for line in sums if line.endswith(f"  {ASSET}")] != [f"{digest}  {ASSET}"]:
        raise ValueError("Missing or mismatched release checksum")
    if current == tag and f'  sha256 "{digest}"' not in cask:
        raise ValueError("The published bytes changed for an existing version")
    notarized = verify_bundle(archive, tag)
    updated = update(cask, tag, digest, notarized)
    if updated != cask:
        CASK.write_text(updated)
    print(f"Verified {tag} ({digest}), notarized={notarized}")

    if summary := os.environ.get("GITHUB_STEP_SUMMARY"):
        repo = json.loads(download(api))
        stars, forks, watchers = repo["stargazers_count"], repo["forks_count"], repo["subscribers_count"]
        ready = notarized and (stars >= 225 or forks >= 90 or watchers >= 90)
        with open(summary, "a") as out:
            print(f"Verified {tag} · notarized={notarized} · {stars} stars · {forks} forks · "
                  f"watchers: {watchers}", file=out)
            if ready:
                print("::notice::Ready for homebrew/cask submission checks")
                print(f"\n[Run the official cask checks](https://github.com/{REPO}/tree/main/packaging/homebrew)", file=out)


if __name__ == "__main__":
    main()
