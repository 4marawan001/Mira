<p align="center"><img src="docs/assets/icon.png" width="96" alt="Mira app icon" /></p>
<h1 align="center">Mira</h1>
<p align="center">A media app for Fire TV, Android TV, iPhone, iPad, Mac, and Android phones and tablets.</p>
<p align="center"><a href="#download">Download</a> · <a href="docs/INSTALL.md">Installation</a> · <a href="docs/STATUS.md">Testing status</a> · <a href="#settings">Settings design</a> · <a href="#roadmap">Roadmap</a> · <a href="docs/README.md">Documentation</a></p>

## Download

The table below lists the stable downloads. TV build 209 uses Downloader code [`8262801`](https://aftv.news/8262801).

| Device | Build | Installer |
| --- | ---: | --- |
| Fire TV / Android TV | 209 | [Universal APK](https://github.com/4marawan001/Mira/releases/download/v0.6.2/Mira-FireTV-209-universal.apk) · [ARMv7](https://github.com/4marawan001/Mira/releases/download/v0.6.2/Mira-FireTV-209-armeabi-v7a.apk) · [ARM64](https://github.com/4marawan001/Mira/releases/download/v0.6.2/Mira-FireTV-209-arm64-v8a.apk) |
| iPhone / iPad | 204 | [Universal IPA](https://github.com/4marawan001/Mira/releases/download/v0.6.2/Mira-iOS-iPadOS-204.ipa) |
| Mac | 203 | [Apple silicon DMG](https://github.com/4marawan001/Mira/releases/download/v0.6.2/Mira-macOS-arm64.dmg) · [Intel DMG](https://github.com/4marawan001/Mira/releases/download/v0.6.2/Mira-macOS-x86_64.dmg) |
| Android phone / tablet | 204 | [ARM64](https://github.com/4marawan001/Mira/releases/download/v0.6.2/Mira-Android-204-arm64-v8a.apk) · [ARMv7](https://github.com/4marawan001/Mira/releases/download/v0.6.2/Mira-Android-204-armeabi-v7a.apk) · [x86](https://github.com/4marawan001/Mira/releases/download/v0.6.2/Mira-Android-204-x86.apk) · [x86_64](https://github.com/4marawan001/Mira/releases/download/v0.6.2/Mira-Android-204-x86_64.apk) |

The IPA requires sideload signing. The Mac DMGs are ad-hoc signed and require macOS 12 or newer. Some apps still show an embedded preview label. If your installed build matches the table, keep it.

[Release notes and assets](https://github.com/4marawan001/Mira/releases/tag/v0.6.2) · [SHA-256 checksums](https://github.com/4marawan001/Mira/releases/download/v0.6.2/SHA256SUMS.txt) · [Update manifest](https://github.com/4marawan001/Mira/releases/latest/download/mira-updates.json)

## Preview releases

**Mac · Apple silicon · [Preview 207](https://github.com/4marawan001/Mira/releases/tag/v0.6.3-preview.2)** · Glass Settings, live subtitle styling and a fix for a mismatched series. [Download DMG](https://github.com/4marawan001/Mira/releases/download/v0.6.3-preview.2/Mira-macOS-207-arm64.dmg)

**TV · [Preview 214](https://github.com/4marawan001/Mira/releases/tag/v0.6.2-tv.214)** · New Settings, English and Arabic caption previews, and a fix for a wrong-series link in Continue Watching. [Download universal APK](https://github.com/4marawan001/Mira/releases/download/v0.6.2-tv.214/Mira-FireTV-214-universal.apk)

**Android phone and tablet · [Preview 210](https://github.com/4marawan001/Mira/releases/tag/v0.6.2-android.210)** · Subtitle styling preview, glass Settings and source retries. [Download ARM64 APK](https://github.com/4marawan001/Mira/releases/download/v0.6.2-android.210/Mira-Android-210-arm64-v8a.apk) · Other architectures on the release page.

**Earlier TV preview, build 210** · Open **Downloader by AFTVnews**, enter **`6346914`**, and select **Go**. [Downloader link](https://aftv.news/6346914) · [Build 210 release notes and APK](https://github.com/4marawan001/Mira/releases/tag/v0.6.2-tv.210) · [TV installation and compatibility](docs/INSTALL.md#fire-tv-and-android-tv)

[Browse all releases](https://github.com/4marawan001/Mira/releases) · Check the build number before installing. Each Downloader code points to one specific APK.

## Using Mira today

Connect your add-ons, search a catalog, open a title and choose a source. Availability depends on the provider and region. Mira can display an episode link, an external series page or a provider notice. Check which one you are selecting before you press Play.

| If you want to… | Start here |
| --- | --- |
| Find a title | Use **Search**. Results depend on which installed catalogs support search. Try the original title and year when a remake has the same name. |
| Choose a different release | Open **Watch Options**. On TV, hold Select on an episode and choose **Play manually**. Check episode, language and filename before playing. |
| Change quality | Start with **Balanced**. Try **Highest** for larger compatible files or **Low Data** on a limited connection. A 4K label alone cannot confirm what your display receives. |
| Fix a subtitle | Pick the matching cut and language. For a constant delay, adjust the offset. For growing drift, try a better match or automatic timing where supported. |
| Report a problem | Include device, build, steps and the result you expected. Remove private links, account details and tokens. [Open a report](https://github.com/4marawan001/Mira/issues/new/choose) |

[Feature guide](docs/FEATURES.md) · [What has been tested](docs/STATUS.md) · [Installation and recovery](docs/INSTALL.md)

## Redesign plan

**The following screens and controls are design targets.** Some features already exist on individual platforms. The [test matrix](docs/STATUS.md) and release notes describe what shipped. The first priority is getting the right episode playing with readable, synchronized subtitles, even when another provider fails.

### Settings

[Compare the five Mac layouts and both TV reading directions](docs/SETTINGS.md)

![Mira TV with the Subtitles panel open and focus on Primary language](docs/assets/settings-tv-214.png)

**TV build 214 preview** · Press Select to open a section. Back returns to its category. The sample uses the saved caption style and a local scene. [See the right-to-left layout](docs/assets/settings-tv-214-ar.png).

*Rendered offscreen from the Settings code with example values. Physical remote and playback checks are pending.*

Open Settings from one predictable place on every layout. Keep profile management here so Home can open without an avatar blocking the first shelf. Show the current value beside each control. Let the user search for a familiar term, change one thing, preview the result and go Back without losing their position.

| Section | First things to show | More options |
| --- | --- | --- |
| **Appearance** | Five layout previews, density and text size | Poster shape, corner radius, accent, transparency, shelf spacing, motion and reset this layout |
| **Sources** | Enabled add-ons, last result and a one-provider retry | Add, configure, reorder, test, disable and restore. Show browse, search, stream and subtitle support separately |
| **Playback** | Quality, audio language, autoplay and preferred player | Compatibility, frame rate, HDR, alternate audio and per-device overrides |
| **Subtitles** | Primary and backup languages, example caption and automatic timing | Font, outline, position, background, forced or SDH tracks, file import, offset and Reset |
| **Accounts** | Active profile, switch profile and last successful sync | PIN controls, connected services, sync conflicts, export and sign out |
| **Accessibility** | High contrast, larger text, Reduced Motion and stronger focus | Screen-reader labels, caption readability and reduced transparency |
| **Updates** | Installed build, stable or preview channel, Check now and release notes | Progress, cancel, retry, integrity check and platform-specific installation steps |
| **Help & diagnostics** | Connection test, player error and storage use | Preview a redacted report, clear artwork cache, inspect playback statistics and open Developer Options where supported |

**How it should feel**

- **TV** uses a category rail and a detail panel. Right enters a group, Left returns to the category, and Back closes one level. The selected row stays visible as text grows. Holding a direction accelerates through long lists and stops on release.
- **iPhone and Android phones** use a searchable list with a short summary for each category. Tap a row to open one focused screen. Preview captions above the controls and keep Save and Cancel reachable above the keyboard.
- **iPad and Android tablets** use two panes in landscape and collapse to one when space is tight. Keep the same selection and unfinished edits through rotation and multitasking.
- **Mac** uses a resizable sidebar, keyboard navigation, visible focus and a live preview. Command-comma opens Settings, Command-F searches, and Escape closes the current sheet.
- **Changes should be reversible.** Offer Undo after an appearance change. Say whether a preference applies to this device, this profile or only this video. Confirm before replacing a personal list, removing an account or clearing saved data. A cache cleanup must preserve history and sign-ins.

### Five layouts from Home through playback

Keep **Original Mira** as the default. Each preset gets its own navigation, hierarchy and controls across Home, Search, Saved, details, Watch Options, playback and Settings. Switching presets should retain the same library, providers, caption preferences and resume points.

| Layout | Browse and details | Watch Options and player | Settings |
| --- | --- | --- | --- |
| **Original Mira** | Familiar header, rounded poster shelves, genres and clear Play and Details actions | Readable source rows and a compact bottom bar | Simple category list with inline values |
| **Glass** | Spacious landscape shelves, continuous corners and subtle depth on focus | Floating source sheet with a high-contrast playback strip | Translucent sidebar and a large preview. Use solid surfaces when blur hurts motion or readability |
| **Featured** | One featured title, quick Play and compact rows of related titles | Episode drawer and a direct path to audio and subtitles | Short groups of common actions with full-screen detail pages |
| **Cinema** | Wide artwork, editions, runtime and technical details | Compare cuts, bitrate, HDR and audio. Keep controls out of the caption area | Picture, audio and subtitle previews beside their controls |
| **Library** | Dense sortable grids, saved collections and compact metadata | List view with language, size and format columns | Compact rows, keyboard shortcuts and visible defaults |

### Screen-by-screen work

| Screen | Change | A passing check |
| --- | --- | --- |
| Launch | Draw a lightweight shell immediately. Load profiles, local data and the first usable row before dismissing it. Let slow services fill in later. | A failed provider leaves a retry action. No fixed delay, indefinite spinner or blank page. |
| Home | Restore the last row, cap artwork work and pause hero rotation during rapid movement. Let users hide or reorder shelves. | Nine Down taps followed by nine Up taps return to the starting control. Holding and releasing causes no extra jump. |
| Search | Merge results progressively with provider names, year, type and language. Normalize Arabic spelling for matching and display the original spelling. | An Arabic title and its English alias find the correct series. Back restores the query, filters and scroll position. |
| Catalogs | Keep official IMDb Top 250 separate from personal rankings of up to 2,500 films and 2,500 shows. Load large lists in pages. | Reject invalid imports without losing the previous list. A search-only add-on and a browse-only add-on each appear where supported. |
| Details | Make Play, Resume, episode choice and manual selection obvious. Keep specials and remakes distinct. | Moving from S1E1 to S1E2 cancels old lookups. A late result cannot open the previous episode. |
| Watch Options | Show usable results immediately. Separate notices, provider errors and external pages. Keep focus when new results arrive. | Retry one failed provider while successful rows stay selectable. No setup notice enters autoplay. |
| Player | Keep a compact seek bar and direct audio, caption and source controls. Offer Retry and Choose another source on failure. | Pause, seek, change audio, resume, switch to a matching cut and return to the same row without restarting. |
| Saved and history | Separate profiles, preserve progress offline and resolve sync conflicts visibly. | Switching profiles never mixes queues. A failed sync cannot erase newer progress. |
| Live TV later | Keep the section optional until the user adds an authorized playlist. Plan M3U, XMLTV, favorites, country groups, Now and Next, and sports times. | Test large playlists, missing guides and reconnects. No provider or playlist is bundled. |

### Playback and Arabic subtitles

1. **Check identity before ranking.** Compare series ID, season, episode, release name and runtime when available. Keep distinct editions separate. In the *Mountain Wolves* S1E1 test, reject a pack identified as *Kurtlar Vadisi*. Label a series page separately from a direct episode.
2. **Match the device.** Rank compatible sources using runtime, size, available throughput and supported codecs. Allow suitable 4K in Balanced. Check actual output, HDR and audio on hardware before making quality claims.
3. **Keep useful tracks.** Group `ar`, `ara`, `ar-EG` and العربية together while preserving release labels. Keep valid rows when another entry is malformed. Prefer the right file, episode and cut. Distinguish dialogue, forced captions, SDH and translations.
4. **Verify timing.** Compare the start, middle and end against a trusted timeline. Apply a correction only when the match is strong. Allow a manual adjustment and Reset for that specific track and release. Test after seeking, changing sources and resuming.
5. **Check real text.** Test Arabic joining, punctuation, mixed English and Arabic, numerals, two-line cues and large captions. Check an older English-language film on the physical device. A synthetic test alone cannot verify spoken dialogue.

### Platform checks before stable

- **Fire TV and Android TV** — Record first usable screen, provider completion, first video frame, slow frames and memory after repeated trips through the player. Test taps separately from a physical hold. Compare at least three equivalent runs per device. Aim for smooth 60 Hz motion where supported and document slower results.
- **iPhone** — Keep Home, Search and Saved. Give optional Video Mode a single-column feed with light glass controls. Test a small screen, large text, VoiceOver, interruptions and returning from an external app. Review the simulator build before packaging an IPA.
- **iPad** — Keep the same features as iPhone with landscape details, keyboard and pointer support. Test Split View, rotation, AirPlay and playback on an M1 iPad Air.
- **Android phones and tablets** — Verify each APK architecture, in-place update, touch targets, system Back, audio routing and background resume on hardware.
- **Mac** — Test Apple silicon and Intel separately. Verify typing, fullscreen, keyboard shortcuts, audio, subtitles, updates and recovery after a failed download.
- **Every device** — Test offline startup, slow add-ons, expired links, long English and Arabic text, reduced motion, high contrast and existing profiles. Preserve provider configuration through upgrades.

## Roadmap

The [190-step implementation plan](MIRA-IMPROVEMENT-ROADMAP.md) is the full backlog. Use the following order for small, testable releases.

| Steps | Deliverable |
| --- | --- |
| 1–40 | Repeatable provider tests, correct episode selection, player recovery and Arabic subtitle alignment |
| 41–60 | TV startup, remote responsiveness, artwork memory, standby and display behavior |
| 61–90 | Search, catalogs, discovery, the five layouts and redesigned Settings |
| 91–120 | Phone, tablet and desktop refinements, accessibility, profiles and sync |
| 121–140 | Installers, update recovery and optional Live TV |
| 141–160 | Device testing, performance evidence and design review for each layout |
| 161–190 | Repository maintenance, source delivery, release notes and verified public downloads |

[Testing guide](docs/TESTING.md) · [Device results and known issues](docs/STATUS.md) · [Release checklist](MIRA-RELEASE-GUIDE.md)

## Updates and support

Mac and Fire TV can check for updates in the app. On supported TV builds, the update notice disappears after four seconds. Open **Settings → System → Updates** when ready. Each Downloader code points to a specific APK.

On iPhone and iPad, the optional Mac helper downloads the verified IPA. Install it with the same signing setup on each device. Check that the signing tool renews the new IPA. [Step-by-step instructions](docs/INSTALL.md)

For every release, record the exact build for each platform, what changed, which devices passed, known issues, installation steps and recovery options. Verify the installer signatures, checksums, public links and shared update feed. Keep previews separate until the applicable upgrade and playback checks pass.

## Source

Mira is a personal fork of [NuvioMobile](https://github.com/NuvioMedia/NuvioMobile), [NuvioDesktop](https://github.com/NuvioMedia/NuvioDesktop) and [NuvioTV](https://github.com/NuvioMedia/NuvioTV). This repository contains documentation, release checks and the iPhone/iPad helper. See each release for source archives or patches against a named base, licenses and notices. [Source and release process](docs/RELEASING.md)
