# Reproduce a provider problem

Use a separate test profile with sync off. The fixture binds to this computer only. It makes no upstream requests, stores no account details, and needs Python 3.9 or newer.

1. Run `python3 tools/check-fixture.py` and `python3 tools/fixture-addon.py` from the repository root.
2. In a development client that accepts loopback HTTP, add `http://127.0.0.1:8765/ready/manifest.json`. On a connected Android development device, use `adb reverse tcp:8765 tcp:8765` first. Leave normal transport security enabled.
3. Add one more manifest by replacing `ready` with a profile below. Search for **Mira** or **ذئاب**. Open the result, compare both providers, and switch sources.
4. Stop the server with Control-C. Remove the fixture manifests and any reverse mapping with `adb reverse --remove tcp:8765`.

| Profile | Expected response |
| --- | --- |
| ready | One source, English and Egyptian Arabic WebVTT tracks |
| empty | Empty arrays for streams and subtitles |
| malformed | Valid tracks and a source mixed with invalid field types |
| slow | Wait 18 seconds before returning rows |
| offline | HTTP 503 for streams and subtitles |
| notice | External setup page with no direct media |

The default media URL deliberately returns 404 to test player recovery. Pass `--media` with a public MP4 you control to test successful playback. The two tiny captions check rendering only. Test synchronization with known dialogue at the start, middle and end of a matching release.

## Record a run

Record build, model, OS, cold or warm launch, time to first usable source, final provider completion, first video frame and whether Back restores the episode and focus. Test short taps and held remote input separately. Record failures as well as successful runs. Use the same title, connection and display settings for comparisons.

For a release, run `python3 tools/check-docs.py`, `python3 tools/check-fixture.py` and `python3 tools/check-release-channel.py`. The last check needs GitHub CLI access. See the [release checklist](../MIRA-RELEASE-GUIDE.md).
