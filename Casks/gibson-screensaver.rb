cask "gibson-screensaver" do
  version "2.1.2"
  sha256 "c83281ca6b43cca4b009626eaa3b7b8d37427a84baa8a572232ad6b1314dfebc"

  url "https://github.com/paulkiernan/gibson-screensaver/releases/download/#{version}/Gibson.saver.zip",
      verified: "github.com/paulkiernan/gibson-screensaver/"
  name "The Gibson"
  desc "Screen saver that flies through the Gibson tower city from Hackers"
  homepage "https://paulkiernan.github.io/gibson-screensaver/"

  depends_on macos: :sonoma

  screen_saver "Gibson.saver"

  zap trash: [
    "~/Library/Application Support/gibson-screensaver",
    "~/Library/Preferences/org.hackthegibson.TheGibson.plist",
  ]

  caveats <<~EOS
    This release is ad-hoc signed. macOS may silently block the screen saver.
    If you trust this build, clear quarantine for this bundle only:

      xattr -dr com.apple.quarantine "$HOME/Library/Screen Savers/Gibson.saver"

    Select "The Gibson" in System Settings > Wallpaper > Screen Saver.
  EOS
end
