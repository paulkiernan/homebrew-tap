# paulkiernan/homebrew-tap

Homebrew tap for [gibson-screensaver](https://github.com/paulkiernan/gibson-screensaver),
a flythrough of the Gibson tower city from the 1995 film `Hackers`.

```sh
brew tap paulkiernan/tap
brew install --cask gibson-screensaver
```

Then pick **The Gibson** in System Settings > Wallpaper > Screen Saver.

## Why a tap and not homebrew/cask

`homebrew/cask` requires a cask to pass Gatekeeper, which means Apple
notarization, and the screen saver is ad-hoc signed because the project has no
Apple Developer identity. A self-submission also has to clear Homebrew's
notability thresholds (225 stars, or 90 forks, or 90 watchers).

This tap is not bound by that policy, so the cask can state the one-time
quarantine step honestly instead of pretending it is unnecessary.
