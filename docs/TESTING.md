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

## Check the Mac player

Run `python3 tools/check-mac-captions.py /Applications/Mira.app` with a trusted Mac build and a matching Python architecture. The check creates a temporary local video, loads the bundled player, compares Arabic and English captions at 1, 4 and 7 seconds, seeks backward and resumes. The player runs without visible output. Check font shaping, audio and real dialogue sync separately on the device.

## Check a personal list

Run `python3 tools/check-personal-list.py mira-personal-imdb.json` locally before importing a TV list. The checker reports counts and row numbers. It does not connect to any provider or print your titles. Keep the file out of code reviews and public issue reports.

## Measure remote navigation

Use the same device, refresh rate, Home layout and artwork cache for each run. Record the first launch after installation separately. For warm runs, let the Home rows load and focus Search. With just the intended test device connected to ADB, run the following commands.

```sh
adb shell dumpsys gfxinfo app.mira.tv reset >/dev/null
adb shell input keyevent 20 20 20 20 20 20 20 20 20
sleep 1
adb shell input keyevent 19 19 19 19 19 19 19 19 19
sleep 1
adb shell dumpsys gfxinfo app.mira.tv > run1.txt
python3 tools/check-tv-frames.py run1.txt
```

Repeat with separate filenames. Pass all files in run order to the checker. Share the resulting table and describe where focus landed. Keep raw captures local. The table describes rendering only. Use the physical remote separately to check held input, accidental repeats and the delay before focus moves. A short run cannot establish sustained frame rate.
