cask "gibson-screensaver" do
  version "3.0.1"
  sha256 "428c29751dc5b45ec4ca0bfc4934d71ce38a664d9d39a74137b460ea048a5a71"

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
