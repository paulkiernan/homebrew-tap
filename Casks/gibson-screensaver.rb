cask "gibson-screensaver" do
  version "3.0.0"
  sha256 "b598cba3b22ea3d473dd0b73b6312967bcbc04fd3d480145c8fcb8f6a2551fe7"

  url "https://github.com/paulkiernan/gibson-screensaver/releases/download/#{version}/Gibson.saver.zip"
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
    Select "The Gibson" in System Settings > Wallpaper > Screen Saver.
  EOS
end
