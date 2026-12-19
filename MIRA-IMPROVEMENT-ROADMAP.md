# Mira improvement roadmap

This is a 190-step implementation plan for Mira on Fire TV, Android TV, Android phones and tablets, macOS, iPhone, and iPad. Each step describes behavior to verify or improve. Some of it already exists in one or more versions, so check the current implementation before rewriting it.

Start with **steps 1–40**. They cover missing watch options, unreliable playback, and Arabic subtitles on English-language films. Release small batches once they pass the relevant device checks. Keep the rest queued in order, with the performance sections moving forward whenever a reproducible slowdown blocks playback or navigation.

| Batch | Steps | What should improve first |
| --- | --- | --- |
| 1 | 1–40 | Finding a working source and picking the right subtitle |
| 2 | 41–60 | Remote responsiveness, scrolling, startup, memory, and TV playback recovery |
| 3 | 61–90 | Search, catalogs, title pages, and the five interfaces |
| 4 | 91–120 | Device-specific behavior, accessibility, and language support |
| 5 | 121–140 | Sync, updates, installation, and optional Live TV |
| 6 | 141–150 | Repeatable tests and release approval |
| Design review | 151–160 | Apply during steps 81–110 for every layout and platform |
| Each release | 161–190 | GitHub, release notes, packaging, publication, and verification |

## 1. Establish a reliable baseline

1. Record the installed version, build number, operating system, and hardware model for each device. Separate physical-device results from simulator results.
2. Trace the path from Home or Search through Watch Options, playback, subtitles, and Back. Record where each platform stalls, loses focus, or drops state.
3. Capture a baseline on the actual Fire TV Stick for cold launch, first playable source, time to first frame, and held-button scrolling. Repeat on representative Android TV hardware when available.
4. Pick a repeatable test set. Include an older English-language film with sparse Arabic subtitles, an Egyptian series such as *Mountain Wolves*, a newer show, a long film, and test media with known audio and subtitle timing.
5. Add a test add-on with predictable catalog, search, stream, and subtitle responses, including delayed and malformed examples. Use it to reproduce failures independently of live providers.
6. Write down which features belong on every client and which depend on the platform. Cover add-ons, browse, search, manual source selection, sync, subtitles, quality controls, and updates.
7. Preserve existing profiles, watch history, saved titles, add-ons, signing identities, and local work when testing upgrades. Keep a rollback for any migration that touches real profile data.
8. Record first usable results and final completion separately. A provider can keep running after Mira has enough information for the user to act.
9. Add a diagnostic view with build details, provider timings, and playback errors. Redact configured manifest URLs, media URLs, account tokens, and personal history from export.
10. Set performance and reliability targets once the baseline is measured. Give fixes priority when they shorten common viewing tasks or remove a reproducible failure.

## 2. Make Watch Options honest and fast

11. Show selectable sources as they arrive. Keep a small loading indicator while slower add-ons continue.
12. Keep the focused row stable when new sources appear, especially while someone is navigating with a TV remote.
13. Give each provider a bounded wait. Allow retrying the provider that failed without restarting successful lookups.
14. Show separate states for a provider still loading, returning zero links, timing out, or returning a setup message. Keep notices out of the playable source count.
15. Display the title, season, and episode being requested. Verify that release names and provider IDs match before reusing a link or advancing to the next episode.
16. Group likely duplicates using trusted file or provider identifiers. Keep distinct cuts and playable fallbacks available inside the group.
17. Show resolution, source type, file size, language, and HDR when reported. Label unknown values clearly and verify output separately from the filename.
18. Offer manual filters for source, resolution, audio language, and confirmed cache status. Show how many results remain and give the user a visible reset.
19. Add vetted broadcaster and licensed-service links when available. Match episode links by series ID and episode, and label series-level links and subscription requirements clearly.
20. Test *Mountain Wolves* S1E1 end to end. Confirm the actual episode opens from the verified Maspero Drama link and the app describes the other provider results accurately.

## 3. Improve playback and quality

21. Measure time to first frame with fixed samples and several runs. Separate source lookup, network start, player initialization, and decode time.
22. Define Balanced, Highest Quality, and Low Data profiles. Use runtime, bitrate, device capability, and sustained throughput when ranking compatible sources.
23. Let compatible 4K sources compete in Balanced on capable devices. Validate selected resolution and actual display output, especially on iPad screens and external displays.
24. Prefer hardware decoding for common codecs when the device supports it. Label expensive software-decoding paths and test their battery and heat impact.
25. Improve fallbacks for unsupported audio formats and containers. Keep dialogue audible and offer another compatible source when the selected one cannot open.
26. Verify SDR, HDR10, and Dolby Vision behavior on applicable device and display combinations. Check actual output, washed-out colors, and black-screen failures.
27. Retry temporary connection errors with a bounded backoff. Explain permanent failures and avoid repeatedly retrying the same unavailable URL.
28. Keep resume and seek positions when reopening the same cut or episode. Check runtime before carrying a position across a different release.
29. Verify playback controls for start, pause, seek, resume, source changes, audio track changes, episode transitions, and return to the picker.
30. Make the player show a clear recovery action when startup fails. Offer retry, another source, or the provider explanation while retaining the episode and position.

## 4. Build a dependable subtitle workflow

31. Expose separate primary and secondary subtitle preferences. Make Arabic and English easy to pin without hiding other languages by default.
32. Normalize Arabic labels such as ar, ara, ar-EG, and العربية into one language group while retaining useful track labels.
33. Preserve valid tracks when one add-on entry has broken metadata. Skip malformed records and continue parsing the rest of the response.
34. Rank embedded and external tracks using exact file or release matches, episode, runtime, language, cue coverage, and available fingerprints.
35. Identify full dialogue, forced, signs-only, hearing-impaired, and translated tracks when the provider supplies evidence or the track can be classified reliably.
36. Collapse duplicate subtitle downloads where content identity is known. Expose alternate files behind the first choices so users can recover from a bad match.
37. Check valid cue timing and readable text. Support Arabic Windows-1256 where applicable alongside UTF-8, and test line breaks, Arabic shaping, and mixed Arabic-English text.
38. Try automatic alignment when there is a usable reference. Check for start offset, drift across the film, and mismatched cuts before accepting the result.
39. Add manual offset controls with visible increments and Reset. Store the offset against the specific subtitle and release so a change does not shift other films.
40. Verify Arabic dialogue timing at the beginning, middle, and end on real playback. Cover an older English-language film, mixed dialogue, an episode, and an unsupported synchronization case.

## 5. Make Fire TV and Android TV responsive

41. Measure repeated taps and held D-pad navigation separately. Compare input-to-focus latency, missed inputs, and slow frames against the baseline.
42. Prefetch posters near the focused row and cap in-flight image work. Cancel requests for rows the user has left behind.
43. Decode posters close to their displayed size and bound memory and disk caches. Use sharper artwork selectively on larger screens.
44. Freeze hero rotation and expensive transitions during fast scrolling. Resume motion after deliberate navigation settles, subject to Reduced Motion.
45. Build long rows lazily with stable item identifiers. Keep a consistent focus target when a poster, catalog response, or image arrives late.
46. Restore the exact row, tile, and scroll offset when pressing Back from details or the player. Choose the nearest available tile if the original disappeared.
47. Keep the app responsive during catalog, artwork, or metadata refresh. Move parsing and costly sorting away from input-sensitive rendering.
48. Reduce GPU work behind scrolling text and artwork. Use restrained transparency and blur on devices where testing shows frame drops.
49. Test a long viewing session with source switching, browsing, and repeated playback. Track memory after each return to Home and after closing the player.
50. Verify fast remote navigation on the actual Fire TV Stick. Measure toward smooth 60 Hz navigation on capable hardware and document the refresh modes and results observed.

## 6. Improve TV startup, playback recovery, and display settings

51. Define when Home is ready. Require visible navigation and an actionable focus target, then continue fetching optional rows in the background.
52. Show a branded loading screen with the actual startup stage. Allow cached content or a retry when connectivity delays the startup request.
53. Load a small cached Home snapshot on cold startup. Refresh stale rows after the user can navigate.
54. Open Home before checking optional add-ons, updates, or services that are unrelated to the first visible rows.
55. Handle Android TV process reclamation during standby or after switching apps. Restore the title, episode, and playback position on return, and fetch a fresh link if the prior one expired.
56. Recover gracefully when Wi-Fi drops during playback. Keep the position and subtitle selection, allow the user to cancel reconnecting, and offer another source if retries run out.
57. Measure sustained throughput and buffer health when large 4K files stall. Show the user a compatible lower-bitrate alternative and resume at the same position when the releases match.
58. Add a match-content frame rate option on supported Fire TV and Android TV devices. Verify 24 fps playback, handle display-mode switches, and restore the system mode after leaving the player.
59. Test audio across TV speakers, soundbars, and Bluetooth. Expose supported passthrough and stereo options, and check that audio returns after changing outputs.
60. Show a lightweight playback diagnostics panel with the selected resolution, detected output mode when available, dropped frames, buffer health, and audio format. Make it easy to open and close with the remote.

## 7. Make search faster and more precise

61. Add an All Add-ons view and a per-provider filter. Include each installed add-on that advertises a searchable catalog.
62. Display which provider found a title. Preserve source-specific identifiers when merging the same verified title across catalogs.
63. Match duplicates with stable IDs before using title, year, and type. Keep remakes, different cuts, and equally named shows separate.
64. Add Arabic search normalization for diacritics, common letter variants, spacing, and Arabic and Western digits. Render the original title in results.
65. Index alternate titles and transliterations when reliable metadata provides them. Include listings like ذئاب الجبل and *Mountain Wolves* in search tests.
66. Debounce typing, cancel outdated requests, and keep the current query visible. Prevent a slow response from replacing newer results.
67. Sort exact and close matches ahead of broad results. Use the year, season, content type, and original-language title to resolve ambiguity.
68. Add compact type, language, and year filters. Keep both watched and unwatched results findable.
69. Distinguish zero results from providers that failed or support browse only. Show the add-ons searched and provide a direct retry for transient failures.
70. Verify Search on iPhone and iPad with the installable IPA, including per-provider result attribution, Arabic queries, keyboard dismissal, rotation, and opening a result.

## 8. Improve catalogs and discovery

71. Make Home rows individually pinnable, reorderable, and hideable. Keep the first screen small enough to navigate quickly.
72. Separate Arabic originals, Egyptian classics, Arabic dubs, and Arabic subtitles in labels and filters. A catalog entry should communicate which coverage is present.
73. Curate a small set of dependable Arabic and general catalogs. Test empty, slow, and paginated feeds before recommending them.
74. Give each add-on a manifest status and explain whether it provides search, catalogs, streams, or subtitles.
75. Show a legal watch link or a clear availability state on titles discovered through catalog-only add-ons when an associated source can be verified.
76. Keep official IMDb Top 250 charts identifiable. Maintain the personal Mira IMDb-rated lists with up to 2,500 movies and 2,500 series using a documented ranking and vote threshold.
77. Restore the chosen category and scroll position after opening a chart item. Keep chart loading incremental on TV.
78. Expand pagination using the provider’s supported options. Stop repeated empty or duplicate pages and let the user retry genuine errors.
79. Improve title artwork fallback and image cropping. Avoid filling shelves with blank cards when a provider omits posters or logos.
80. Offer useful, explainable shelves such as new episodes of saved shows, recent Arabic additions, and classic Egyptian films. Give every shelf a hide option.

## 9. Make the five interfaces feel complete

81. Preserve Original Mira as the familiar default. Keep the current profile access, Home, Search, and Saved navigation easy to reach.
82. Build Apple TV-inspired glass, rounded surfaces, and spacious shelves using Mira’s own identity and artwork.
83. Give the Netflix-inspired preset a distinct layout centered on a large featured title, compact rows, and fast access to playback.
84. Develop Cinema around readable technical detail, widescreen art, and clear editions. Develop Library around compact grids, sorting, and saved collections.
85. Carry each preset through Home, Search, title details, Watch Options, Settings, and playback controls. Make the changes visible in navigation and layout as well as colors.
86. Keep provider setup, subtitle controls, and profile management reachable in all five presets. Document entry points that move between layouts.
87. Offer user settings for corner radius, transparency, density, artwork size, motion, accent color, and shelf spacing with a reset per preset.
88. Redesign Settings into clear groups for Sources, Playback, Appearance, Accounts, and Updates. Make advanced controls discoverable and keep routine tasks near the top.
89. Use content-aware loading, empty, and offline states that match each preset. Keep actions consistent across themes.
90. Verify all five layouts with long Arabic and English titles, narrow and wide screens, D-pad focus, and Reduced Motion enabled.

## 10. Finish iPhone, iPad, and Android handheld behavior

91. Make iPhone Video Mode a fast single-column Mira layout with responsive poster loading, quiet Liquid Glass styling, and a compact playback overlay.
92. Keep Video Mode accessible through its existing settings entry point. Treat an optional Developer Options PIN as a local access preference and allow changing it.
93. Verify that Settings, subtitles, and Watch Options remain reachable in Video Mode with VoiceOver, large text, and one-handed navigation.
94. Support iPad landscape, portrait, Split View, keyboard, and pointer controls. Use additional width for side-by-side details or results where useful.
95. Keep the iPhone and iPad feature set aligned across add-ons, videos, subtitles, profiles, and Saved. Choose layouts suited to each screen size.
96. Verify playback behavior across backgrounding, incoming interruption, audio route changes, rotation, and returning from another app.
97. Measure energy, heat, memory, and responsiveness on the real iPhone and M1 iPad Air during scrolling and longer playback.
98. Verify file import, subtitle import, and supported downloads with user-visible progress, errors, cancellation, and storage limits.
99. Align Android touch layouts with the main Mira flows. Check system Back, notifications, background playback settings, and Android’s media controls.
100. Verify a clean install and an in-place upgrade on supported handheld devices. Confirm add-ons, profiles, and watch history after signing or update renewal.

## 11. Finish macOS and accessibility across clients

101. Keep the Mac app responsive while searching and playing video. Measure main-thread stalls and dropped frames during poster-heavy browsing.
102. Refine macOS windowing, fullscreen, trackpad scrolling, and title-bar behavior. Preserve the selected position when resizing or changing display.
103. Test the Mac build on Apple Silicon and Intel when distributing both. Verify launch and representative playback on each architecture.
104. Add discoverable keyboard shortcuts for Search, Play/Pause, seek, subtitles, and Back. Check focus movement without a mouse.
105. Ensure visible focus and readable text contrast on all glass and dark surfaces. Test TV controls from typical couch distance.
106. Label poster buttons, progress, source actions, and subtitle state for VoiceOver and platform screen readers. Avoid repeated announcements during loading.
107. Honor system text size, contrast, and Reduced Motion settings where supported. Keep core actions usable when fonts and controls are enlarged.
108. Verify complete right-to-left layouts where supported. Decide which controls mirror and which keep media or numeric ordering.
109. Localize recurring app copy in Arabic and English, including provider errors, subtitles, updates, and onboarding. Use a consistent translation for each term.
110. Verify keyboard, remote, screen reader, and touch journeys with Add-ons, Search, Watch Options, and the player on their respective platforms.

## 12. Make profiles, add-ons, and progress sync safely

111. Fetch the active profile’s add-ons on launch and profile switch. Show a last-synced time and a simple Sync Now action.
112. Define how concurrent edits resolve. Keep additions, removals, order, and enabled state consistent when devices reconnect at different times.
113. Distinguish cloud state from locally loaded manifests. Show when settings synced successfully but a provider has yet to load.
114. Verify that changing one provider’s settings preserves every other provider, profile, PIN, history item, and Saved list.
115. Keep private provider configuration in protected local storage and the user’s authenticated sync. Redact it in shared exports and diagnostic copies.
116. Make add-on removal reversible for a short period or via a private export. Verify recovery without replacing newer unrelated changes.
117. Add a preview when importing an add-on list. Identify existing entries, new entries, disabled entries, and configuration requirements.
118. Save watch progress offline and sync it when connected. Prevent an older timestamp from overwriting a newer viewing position.
119. Verify profile separation across watch history, catalog order, subtitle preferences, and device settings. Test switching while requests are still running.
120. Test the known stale-list case on two devices. Change a provider setting on one, refresh the other, and verify the live app sees the latest configuration.

## 13. Improve installers and updates

121. Publish device-specific install instructions with verified artifact names, minimum OS versions, and release version or build numbers.
122. Keep stable and preview releases clearly labeled. Make release notes list user-visible changes, tested devices, and known issues.
123. Use a compact four-second update notice on TV and keep a persistent entry under Settings. Avoid blocking playback while an update is available.
124. Check that the update manifest, release tag, build number, and package match. Use version ordering tests to catch repeat offers and unintended downgrades.
125. Verify that Android and Fire TV retain the signing identity across updates. Test installation over the current stable build and confirm app data stays present.
126. Document iPhone and iPad signing renewal with the current IPA. Verify an old refresh entry cannot reinstall an earlier build and explain where the signer manages renewals.
127. Make Mac updates retryable when a release changes during download. Refresh release metadata and show intelligible progress or recovery steps.
128. Match Installer and Downloader links to a fixed version. Verify the Fire TV code lands on the intended APK before documenting it.
129. Test Interrupted download, inadequate storage, invalid files, offline retry, and failed installation. Keep the installed version available until replacement succeeds.
130. Verify update detection and installation on at least one physical device per supported distribution method. Retain the previous verified installer for rollback.

## 14. Design Live TV for later use

131. Keep Live TV optional and easy to hide until a playlist is added. Provide a simple empty state that explains where to configure it.
132. Support user-supplied authorized M3U playlists and optional XMLTV guide data. Test with synthetic samples before testing a real subscription.
133. Preview channel count, country groups, and invalid entries during import. Protect playlist credentials and offer a direct removal action.
134. Keep playlist parsing off the main thread. Check cancellation, memory use, duplicates, and response time with tens of thousands of entries.
135. Let users pin favorites, hide groups, and filter by language or country. Make Egyptian and US channels easy to find when a playlist contains them.
136. Add a compact guide for Now and Next with correct time zones, channel names, and missing-data states.
137. Surface sports and events from available guide data. Display channel, kickoff time, region, and guide source where supplied.
138. Measure tune time, video startup, buffering, and return from a failed channel on the Fire TV Stick. Keep remote navigation responsive during reconnects.
139. Add last-channel recall and a recent-channel list. Make live position and any supported catch-up behavior clear.
140. Verify playlist refresh, expiration, removal, and guide outages. Preserve favorites when matching reliable channel identifiers after a refresh.

## 15. Make releases prove they are ready

141. Automate fixture-based tests for catalog pagination, Arabic search, source failures, subtitle parsing and ranking, profile sync, and update ordering.
142. Use device-appropriate smoke tests for Home, Search, Details, Watch Options, playback, subtitle controls, Settings, and updates.
143. Monitor first usable screen, first playable source, time to first frame, slow-frame rate, and memory after repeated navigation. Compare each build against the device baseline.
144. Test weak Wi-Fi, slow DNS, loss of connection, expired source URLs, missing posters, and partially failing provider sets. Confirm the UI offers recovery.
145. Use test media with known dialogue timestamps to check automatic subtitle alignment, manual offset, and drift. Verify the entire known sample and spot-check real releases.
146. Test upgrade and rollback with copies of representative older settings, saved states, and profile data. Check first launch after migration as well as a second launch.
147. Keep build jobs low priority and limited on the MacBook Air. Reuse caches, stop idle simulators, and verify storage before creating large artifacts.
148. Keep a release matrix with passed, blocked, or pending status per device and feature. Record the exact build tested and the evidence needed for remaining checks.
149. Roll improvements out as previews when the device matrix is incomplete. Promote a stable build after its agreed playback, remote, subtitle, data, and update checks pass.
150. After release, turn real reports into repeatable regression cases. Use the findings to choose the next improvements and verify that measured regressions stay fixed.

## First milestone

The first batch is ready when *Mountain Wolves* S1E1 presents an accurate, actionable Watch Options list, an older English-language movie offers verified readable Arabic subtitle choices, and a failed source leaves the user on a usable screen with a recovery action. Verify those journeys on the Mac and the Fire TV Stick, then repeat the applicable checks on iPhone and iPad. Record source availability and caption timing separately because they depend on the specific provider and release.


## 16. Specify the visual design before building screens

151. Create a review sheet with one TV, phone, tablet, and Mac example per preset. Use standard content fixtures so differences in layout, type, imagery, focus, and motion stand out.
152. Set shared tokens for foreground and background contrast, rounded corners, standard spacing, and icon sizes. Keep theme-specific choices in each preset’s tokens so updates remain consistent.
153. Give each preset its own navigation placement, shelf structure, featured title treatment, details layout, Settings hierarchy, source card, and player overlay. Review all seven surfaces side by side.
154. Review TV at couch distance. Keep selected and unselected states clear on bright artwork, give motion a small range, and make sure the focus ring remains visible around edge tiles.
155. Design artwork slots for posters, backdrops, and Arabic title treatments. Keep fallback cards readable and prevent image replacement from shifting text or focus.
156. Define player controls by action frequency. Keep Play/Pause, Seek, Subtitles, Audio, and Back within easy reach. Put release technical details behind the information action.
157. Use transparency where it helps show context. Specify lighter effects for TVs with measured rendering cost and solid surfaces for accessibility settings that reduce transparency.
158. Make loading indicate the part that is actually waiting. Use stable skeleton sizes, a compact source lookup indicator, and an actionable offline state.
159. Keep app branding coherent across splash screens, icons, Settings, and GitHub. Use original artwork and retain attributions for project assets and screenshots.
160. Verify each preset with Arabic and English, a small and a large display, accessibility preferences, and the real input method. Save a representative screenshot for release documentation when the screen changes.

## 17. Improve the public GitHub repository

161. Put the stable download, install guide, and device compatibility near the top of the README. Use the exact platform and build names from the release.
162. Keep preview downloads in a clearly labeled section or release page. Show a fixed Downloader code only alongside the exact build it installs.
163. Put the roadmap beside the README. Link to it from the docs index so prospective users can distinguish planned features from shipped features.
164. Update the install guide with a numbered walkthrough per device. Cover choosing the package, installing over the existing app where supported, first launch, and update discovery.
165. Keep the status page current with one row per platform, build, and verification method. Include outstanding physical tests and any known platform limitations.
166. Keep versioned screenshots for updated app screens, with platform and build captions. Replace old hero imagery when the public release no longer looks like the example.
167. Keep platform-specific work in its existing checkout or repository. Publish release-linked source revisions or archives with the required notices and provide a clear map of where the app code lives.
168. Tidy repo navigation. Maintain the About description, add a short documentation index, and point older release instructions at the supported download flow.
169. Add issue forms for playback, subtitles, device performance, add-ons, and installation. Collect version and reproduction steps, and remind reporters to redact private provider URLs.
170. Run existing docs checks and add targeted checks for download links, version consistency, changelog references, and feed entries where coverage is missing. Report whether these run manually or through GitHub Actions.

## 18. Package and document every update

171. Decide the target platforms and release channel before packaging. Write the issue or user-visible outcome for each change.
172. Review all affected checkouts, preserve unrelated work, and commit the release changes in the appropriate source repositories. Record exact source revisions for each package.
173. Choose a newer internal build number for each changed app. Align the release tag, in-app version, installer names, and updater comparison rules.
174. Build optimized distribution packages from the selected revisions. Reuse previously verified installers on platforms that stayed at their existing builds.
175. Inspect each packaged app’s identity, version, architectures, and signing. Verify an in-place upgrade on applicable devices before promoting it as stable.
176. Generate SHA-256 checksums and a size inventory from the final packages. Carry those exact values into the update feed and verification records.
177. Write per-platform release notes for each update. Include Added, Improved, Fixed, Install and update, Verified on, and Known issues when those sections apply.
178. Describe user-visible behavior and the affected platforms for every important fix. Use measured timings with the device and test conditions when reporting performance gains.
179. Update the README downloads, install guide, status page, roadmap progress, and changelog together. Link to the release notes for the full version history.
180. Stage a draft release with an explicit public asset list. Inspect source archives, packages, screenshots, and logs for private configuration, signing keys, tokens, or personal data before upload.

## 19. Publish, verify, and maintain releases

181. Read the live update feed immediately before publication. Confirm which release currently serves Latest and which platforms depend on it.
182. Check older updater behavior before changing Latest. Ensure a new Latest release contains the TV APK and the shared update manifest needed by existing clients.
183. For a platform-only release, keep the relevant TV release as Latest where older clients require it. Preserve unaffected architecture entries when updating the shared feed.
184. Assign a new version-specific asset and verify that any new Downloader code resolves to it. Update the release page and install guide using the verified destination.
185. Publish as a preview when device testing is incomplete. Promote a stable release once its scope passes the agreed upgrade, playback, subtitle, and remote checks.
186. Open the public release and click through each changed installer link. Check the tag, filename, file size, hash, internal build, and feed destination against the staged inventory.
187. Run the repository’s update-channel checker and docs checker. On at least one representative device per changed installation method, verify the update is offered and installs in place.
188. Keep the last verified release and document recovery for each update path. If a regression ships, restore a working feed where possible and build a corrected package with a higher internal number when required.
189. Update the public status page with the observed results after publication. Log unresolved issues with the affected version and one clear way to reproduce each issue.
190. Report every published release with the tag, build matrix, download links, user-visible changes, test results, and remaining limitations. Link to the checked-in roadmap and release guide.
