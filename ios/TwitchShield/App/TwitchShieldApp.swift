import SwiftUI

@main
struct TwitchShieldApp: App {
    var body: some Scene {
        WindowGroup {
            ContentView()
        }
    }
}

struct ContentView: View {
    var body: some View {
        NavigationStack {
            ScrollView {
                VStack(alignment: .leading, spacing: 22) {
                    header
                    enableBox
                    features
                    twitchBox
                    limitsBox
                    privacyBox
                }
                .padding()
            }
            .navigationTitle("TwitchShield")
            .navigationBarTitleDisplayMode(.inline)
        }
    }

    private var header: some View {
        VStack(alignment: .leading, spacing: 10) {
            Image(systemName: "shield.lefthalf.filled")
                .font(.system(size: 48))
                .foregroundStyle(.purple)
            Text("TwitchShield")
                .font(.largeTitle.bold())
            Text("Safari ad & tracker blocking with Twitch focus")
                .font(.headline)
                .foregroundStyle(.secondary)
        }
    }

    private var enableBox: some View {
        GroupBox {
            VStack(alignment: .leading, spacing: 8) {
                Label("Enable in Safari", systemImage: "gear")
                    .font(.headline)
                Text("Settings → Apps → Safari → Extensions")
                    .font(.subheadline)
                Text("1. Turn on TwitchShield (Web Extension)\n2. Turn on TwitchShield Blocker (Content Blocker)\n3. Allow website access (All Websites recommended)")
                    .font(.footnote)
                    .foregroundStyle(.secondary)
            }
            .frame(maxWidth: .infinity, alignment: .leading)
        }
    }

    private var features: some View {
        VStack(alignment: .leading, spacing: 12) {
            Text("Layers")
                .font(.title2.bold())
            step("1", "Content Blocker — Safari-compiled network & cosmetic rules")
            step("2", "Declarative Net Request — ad/tracker host blocking in the web extension")
            step("3", "Twitch content script — SPA-aware cosmetic cleanup on twitch.tv")
            step("4", "Allow rules for essential Twitch CDN / GQL / usher endpoints")
        }
    }

    private var twitchBox: some View {
        GroupBox {
            VStack(alignment: .leading, spacing: 8) {
                Label("Twitch", systemImage: "play.tv")
                    .font(.headline)
                Text("Protection prioritizes live streams, VODs, clips, chat, login, fullscreen, and picture-in-picture. Aggressive rules that break playback are avoided.")
                Text("In-stream or server-stitched ads may still appear. Twitch can change delivery at any time.")
                    .font(.footnote)
                    .foregroundStyle(.secondary)
            }
            .frame(maxWidth: .infinity, alignment: .leading)
        }
    }

    private var limitsBox: some View {
        GroupBox {
            VStack(alignment: .leading, spacing: 8) {
                Label("Safari limits", systemImage: "exclamationmark.triangle")
                    .font(.headline)
                Text("Safari does not expose full desktop uBlock APIs. Content blockers do not report per-request block counts to the app. Dynamic webRequest-style interception is unavailable on iOS.")
                    .font(.footnote)
                    .foregroundStyle(.secondary)
            }
            .frame(maxWidth: .infinity, alignment: .leading)
        }
    }

    private var privacyBox: some View {
        VStack(alignment: .leading, spacing: 6) {
            Label("Privacy", systemImage: "lock.shield")
                .font(.headline)
            Text("Filtering runs in Safari’s content-blocker and extension processes. TwitchShield does not collect browsing history or send page contents to external servers.")
                .font(.footnote)
                .foregroundStyle(.secondary)
        }
    }

    private func step(_ n: String, _ text: String) -> some View {
        HStack(alignment: .top, spacing: 12) {
            Text(n)
                .font(.headline.monospacedDigit())
                .frame(width: 28, height: 28)
                .background(Color.purple.opacity(0.15), in: Circle())
            Text(text)
                .font(.body)
        }
    }
}
