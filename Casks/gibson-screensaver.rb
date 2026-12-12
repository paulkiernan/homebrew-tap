cask "gibson-screensaver" do
  version "2.1.3"
  sha256 "3724d155cbc27f9ef80a2fa31c50cd8e5608953a17dd5f1c1102d9987494e535"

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
