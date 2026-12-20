# Current status

[Documentation](README.md) · [Downloads](../README.md#download)

[Mira 0.6.2](https://github.com/4marawan001/Mira/releases/tag/v0.6.2) is the current stable-channel release. It distributes the same binaries as the 0.6.2 preview. Published build numbers are **209** for TV, **203** for Mac, and **204** for mobile.

## Stable verification matrix

| Platform | Build | Checked | Still to verify |
| --- | ---: | --- | --- |
| Fire TV | 209 | Installed build read on Fire TV Stick, Home launch and directional taps | Held remote, standby recovery, sustained frame pacing |
| Android TV | 209 | Shared TV package | Upgrade, remote and playback on Android TV hardware |
| Android phone and tablet | 204 | Published APK inventory | Touch, rotation and playback on hardware |
| iPhone | 204 | Bundle ID and version in shared feed, simulator layout | Signing renewal, AirPlay and playback on hardware |
| iPad | 204 | Universal package and simulator layout | Hardware playback, external display and split view |
| Apple silicon Mac | 203 | Runtime and local clip | Upgrade, real provider playback and subtitles |
| Intel Mac | 203 | Intel package under Rosetta | Native Intel hardware |

## TV

[Preview 214](https://github.com/4marawan001/Mira/releases/tag/v0.6.2-tv.214) passed 152 focused tests across 26 suites. Three APKs passed package, build, architecture and signer checks against the build 209 identity. Offscreen Settings checks covered simulated arrows, Select and return to the category rail with five presets, Arabic and enlarged text. The packaging tool spread startup classes across two DEX files. The effect on launch time is unknown.

Physical testing is pending for 214. In the earlier 213 Stick test, a corrected *Mountain Wolves* S1E1 lookup showed the manual episode and series links without the unrelated pack. A single navigation trace recorded 19 janky frames out of 50 and a 150 ms 95th percentile. Different cache and compilation states prevent direct comparison with 209. [Reproduction steps](TESTING.md#check-settings-on-tv-build-214)

[Build 210](https://github.com/4marawan001/Mira/releases/tag/v0.6.2-tv.210) is a manual-install preview with a four-second update toast and update controls in Settings. The 15 targeted updater tests passed. Physical TV verification is pending.

Build 209 restores the earlier TV navigation after the build 208 experiment and keeps the updated source filenames and branding. Fast scrolling can still drop frames. HDR output and sustained frame pacing remain open hardware checks. [TV test results](https://github.com/4marawan001/Mira/releases/download/v0.6.2/VALIDATION.md)

## Mac

[Apple silicon preview 207](https://github.com/4marawan001/Mira/releases/tag/v0.6.3-preview.2) passed 105 focused tests. The UI checks exercised five Settings layouts, update and profile actions, and switching caption language without restarting. The mounted DMG passed verification for bundle ID, version, signature and architecture. The included player passed the [caption and seek check](TESTING.md#check-the-mac-player) in Arabic and English, including switching from SRT to WebVTT and clearing text between cues. The tests used synthetic media. A real upgrade and dialogue synchronization still need verification.

[Apple silicon preview 206](https://github.com/4marawan001/Mira/releases/tag/v0.6.3-preview.1) passed 94 focused tests and mounted DMG, ad-hoc signature and native playback engine checks. A local synthetic clip returned the expected Arabic and English cues at three positions and resumed after seeking backward. This test ran without picture or audio output. In-place upgrade and full-length provider playback remain open. One add-on returned a different series for *Mountain Wolves* S1E1 in a TV test. In Mac preview 206, choose **Episode 1 on YouTube** manually if the provider shows *Wadi El Zeaab* or *Kurtlar Vadisi*.

Build 203 passed native runtime checks on Apple silicon and under Rosetta for the Intel package. A local clip displayed moving video and seek controls. Physical Intel, provider playback, and dialogue subtitle checks remain open. The preview label can cause the updater to offer 0.6.2 again even when build 203 is installed. [Release limitations](https://github.com/4marawan001/Mira/releases/tag/v0.6.2#known-limitations)

## Mobile

[Android handheld preview 210](https://github.com/4marawan001/Mira/releases/tag/v0.6.2-android.210) passed 81 host tests. All four release APKs match the published 204 signing certificate. Physical installation, touch, rotation, provider playback and subtitle rendering are pending.

The iOS 210 debug target compiled for the arm64 iPhone and iPad simulator. The build machine had no installed iOS simulator runtime, so the new UI has no iOS runtime verification. The shared IPA remains at 204.

Build 204 passed iPhone/iPad package checks and simulator layout checks. Physical installation, playback, and sustained performance remain open across the mobile packages. iPhone and iPad share one IPA with a minimum OS version of 16.1. [Mobile validation](https://github.com/4marawan001/Mira/releases/download/v0.6.2/VALIDATION.md)

## Subtitles and interfaces

Automatic subtitle timing depends on a usable reference timeline and a matching cut. English and Arabic timing across full playback still need hardware testing. The five interfaces share some specialist screens and controls. [Playback and subtitle details](FEATURES.md)

## Reporting a problem

Include the platform, device model, Mira build, steps, and exact error. For subtitles, include the provider and whether the captions are early, late, or drift over time. Redact passwords, tokens, private add-on URLs, and personal data.

[Earlier build reports](README.md)
