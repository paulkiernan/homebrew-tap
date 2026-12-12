# The Gibson for macOS

Install the [Gibson screen saver](https://github.com/paulkiernan/gibson-screensaver)
on macOS 14 or later with Homebrew.

```sh
brew install --cask paulkiernan/tap/gibson-screensaver
```

The full name [trusts just this cask](https://docs.brew.sh/Tap-Trust).
For an ad-hoc release such as 2.1.2, read the macOS instructions printed by
Homebrew before selecting **The Gibson** in System Settings → Wallpaper → Screen Saver.
Homebrew trust and Apple notarization are separate checks.

```sh
brew upgrade --cask paulkiernan/tap/gibson-screensaver
brew uninstall --cask paulkiernan/tap/gibson-screensaver
```

## Updating the cask

[Update Gibson](https://github.com/paulkiernan/homebrew-tap/actions/workflows/update.yml)
checks the latest stable release daily. Run it manually after a release for an
immediate update or to resume after GitHub disables an inactive schedule.
The job checks the download against the release checksums, verifies the bundle
and updates the cask with this repository's GitHub token. Once a notarized
release ships, it rejects a return to ad-hoc signing.

To preview changes on a Mac, run `python3 scripts/update.py` and inspect
`git diff`. The script itself never commits or pushes.
