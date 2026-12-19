# Mira GitHub and release guide

Use this guide to publish the newest verified Mira release to [GitHub Releases](https://github.com/4marawan001/Mira/releases). The [README](README.md) is the public download and product page. The [190-step roadmap](MIRA-IMPROVEMENT-ROADMAP.md) tracks development, design, and verification. The [existing repository release guide](https://github.com/4marawan001/Mira/blob/main/docs/RELEASING.md) describes the current feed contract and tools. Read its live version before changing the update channel.

## Improve the repository first

1. Compare the live README, release list, install guide, compatibility page, and documentation index. Record the current stable tag, per-platform build numbers, package names, and any preview channels before editing.
2. Put downloads and supported devices above screenshots and technical details. Use the new README as the landing page and link it to the existing, maintained documentation. Copy both linked documents and adjust their relative links if they will live under a different directory.
3. Maintain a single version history through GitHub Releases. Keep a short changelog or index when it helps users find old versions. Link fixes to their release rather than duplicating whole notes in the README.
4. Keep one install path per device. Show the relevant package, architecture, settings, signing or renewal steps when applicable, and how to verify the installed build.
5. Replace outdated screenshots with actual captures from the builds they describe. Use a small set covering a TV Home or Watch Options screen, Mac layout, iPhone, and iPad. Add device and build captions and concise image descriptions. Capture current screens when ready and use neutral sample titles for public screenshots.
6. Improve GitHub Issues with a short form for each common failing flow. Use labels by platform and area, and turn repeatable issues into roadmap items or regression tests.
7. Update the docs and existing release checks in the same change. Review Markdown links, assets, exact paths and case, captions, version labels, and test status. Enable automation using the authorized repository setup when available, and keep the manual checks documented.

The live public repository keeps docs, release tooling, updates, and the iPhone and iPad helper together. App code is maintained in separate platform checkouts. Record the exact source revision of each package and publish the release-linked archives or patches with the required notices. Keep temporary build trees, local project settings, caches, and private account configuration outside the published material.

## Prepare an update

1. Pick the intended audience and release type. A preview is for an explicit test group or public early review. Stable is for builds that passed the applicable upgrade and playback checks.
2. Start with the previous stable release in the repo and compare the planned revisions. Review the working changes in the affected checkouts. Preserve user edits and stage only changes intended for the release.
3. Decide which packages change. Assign a new internal build number to each rebuilt app, then verify the tag, package version, and updater comparison agree. Preserve bundle IDs and the existing signing identities used by current installations.
4. Build the changed installers for their supported architectures. Inspect the final package to confirm its version, build, identifiers, supported architectures, and signature. Record the SHA-256 and byte count of each final asset.
5. Verify changed flows on their normal entry points. Reuse the test and physical-device matrix below, then add a reproduction for the issue that motivated the update.
6. Draft concrete release notes using the template below. Include every changed platform, explain how to install, and label any package carried forward from a previous release.
7. Update GitHub documentation and release metadata. Keep install instructions, verified Downloader destinations, compatibility, and latest version references consistent. Close linked issues after their fix is verified and published.

## Verify each package

| Package | Minimum verification for an affected platform |
| --- | --- |
| Fire TV and Android TV APK | Check package identity and signer, install over the prior stable build, navigate rapidly with a physical remote, launch a source, change subtitles, resume after standby, and test Settings → Updates where available. Verify the new Downloader destination against the matching asset. |
| Android mobile APK | Check architecture and signer, install or update on a supported device, and verify touch navigation, source selection, playback, subtitles, and Back. |
| iPhone and iPad IPA | Inspect the IPA for bundle ID, architecture, supported device families, and internal build. Preview affected screens, then verify sideload installation and signing refresh on the relevant physical devices. Check add-on catalog and search behavior where involved. |
| Mac DMG | Check architecture and signature, verify the mounted installer, and test updating an existing installation. Verify Search, source selection, playback, and fullscreen controls on the architecture being released. Keep Apple Silicon and Intel results separate. |

In the release notes, distinguish package inspection, automated checks, simulator or emulator runs, and physical-device tests. Name the device and build. Report anything pending. For performance claims, record the device, test scenario, previous and new measurements, and any repeatable steps. For subtitle timing, check the beginning, middle, and end of the same release.

## Publish without breaking in-app updates

1. Read the live Latest release and its shared manifest immediately before editing. Record the current TV APK and each platform and architecture entry. Save the previous working release references for recovery.
2. Stage a GitHub draft with the approved binary packages, checksums, release notes, source references or archives, and cleaned screenshots where needed. Use a different tag and filename for changed binary bytes.
3. Compare the staged inventory and public documentation. Verify changed assets against the expected download URLs, digests, byte counts, and in-app versions. Confirm any Downloader code resolves to the exact APK referenced in the release.
4. A stable release taking over **Latest** must still fulfill the old update contract. The public release guide documents older Fire TV clients that look for an APK on Latest, and helpers that use the shared manifest on that release. Verify coverage for every platform and architecture in the live feed, including entries that did not change.
5. For a Mac-only or iPhone-only release, keep the TV-compatible release designated **Latest** where required by older clients. Publish the platform’s new assets and update the shared manifest with only the intended platform changes. Recheck affected and unaffected asset entries after publication. Keep previews discoverable from All Releases.
6. Publish after the draft review and release gates pass. Verify the live user-facing path for downloading each changed installer. Test one actual updater flow per affected installation method when available, including update detection and upgrade over the previous build.
7. Run the existing repository checks from the public repo checkout. The release-channel check verifies public assets and feed integrity. The docs check validates the documentation. Record results in the release evidence.

```sh
python3 tools/check-release-channel.py
python3 tools/check-docs.py
```

8. If verification fails, restore a known working channel where applicable and add a visible release note explaining the problem. Preserve prior verified installers. When a client blocks downgrades, use a corrected build with a higher internal number for recovery.

## Release notes template

Copy this into the GitHub draft. Replace every placeholder before publication and omit headings that have no relevant changes.

```markdown
# Mira <version> · <stable or preview>

<One sentence describing who should install this build and what they gain.>

## Downloads

| Device | Build | Package | Install guide |
| --- | --- | --- | --- |
| <platform or architecture> | <internal build number> | [<asset name>](<asset URL>) | [<guide>](<guide URL>) |

## Added

- **<Platform or all affected platforms>** — <New user-visible feature and where to find it>.

## Improved

- **<Platform>** — <Behavior that became faster or easier. Include measured evidence if claiming a gain>.

## Fixed

- **<Platform>** — <Symptom users experienced and what works now>.

## Install and update

1. <Choose the matching device package>.
2. <Install or update using the supported path>.
3. <Verify the installed build in the app>.
4. <If applicable, include the verified TV Downloader code or signing renewal step>.

## Verified on

| Device and OS | Build | Method | What passed |
| --- | --- | --- | --- |
| <device> | <build> | <physical, simulator, or package inspection> | <precise checks> |

## Known issues

- <Affected platform, visible symptom, and any verified workaround>.

## Source and verification

- [Source revision, patch, or archive](<URL>)
- [Checksums](<URL>)
- [Testing status](<URL>)
```

## What to report after each release

Share the GitHub tag and whether it is stable or preview. List the new build for every updated device, explain what changed in plain language, and give the download and install link. Include the TV Downloader code only after checking its destination. State which checks passed on physical devices, which ran in a simulator, and which remain open. Update the roadmap with the completed steps and the next highest-priority fixes.
