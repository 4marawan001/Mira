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

The default media URL deliberately returns 404 to test player recovery. Pass `--media` with a public MP4 you control to test successful playback. The English and Arabic sample tracks show three cues around 1, 4 and 7 seconds. Seek back to 1 second and confirm the first caption returns.

For episode identity, search **تجربة** in the series catalog. Open **First light**, then **Last light**. The source label changes from S01E01 to S01E02. The subtitle file and all three captions identify the selected episode. Returning to **First light** should restore episode 1. Both episodes use the same test video when you supply one. The labels let you check selection and cache behavior independently of the video.

Test synchronization with known dialogue at the start, middle and end of a matching release.

## Record a run

Record build, model, OS, cold or warm launch, time to first usable source, final provider completion, first video frame and whether Back restores the episode and focus. Test short taps and held remote input separately. Record failures as well as successful runs. Use the same title, connection and display settings for comparisons.

For a release, run `python3 tools/check-docs.py`, `python3 tools/check-fixture.py` and `python3 tools/check-release-channel.py`. The last check needs GitHub CLI access. See the [release checklist](../MIRA-RELEASE-GUIDE.md).

## Check the Mac player

Run `python3 tools/check-mac-captions.py /Applications/Mira.app` with a trusted Mac build and a matching Python architecture. The check creates a temporary local video, loads the bundled player, compares Arabic and English captions at 1, 4 and 7 seconds, seeks backward and resumes. It then switches to the other language in WebVTT, changes episode and checks the gap between cues for stale text. The player runs without visible output. Check font shaping, audio and real dialogue sync separately on the device.

## Check a personal list

Run `python3 tools/check-personal-list.py mira-personal-imdb.json` locally before importing a TV list. The checker reports counts and row numbers. It does not connect to any provider or print your titles. Keep the file out of code reviews and public issue reports.

## Measure remote navigation

For a guarded warm run, open Mira Home on an authorized test device and focus Search. Run `python3 tools/record-tv-taps.py --serial DEVICE --build 214` with the connected ADB serial. This command checks the build, resets the Mira graphics counters, sends nine Down and nine Up taps, and prints only aggregate measurements. It checks the foreground app before each group. It cannot tell which screen is open within Mira. Verify the start and end focus yourself. Run `python3 tools/check-tv-taps.py` to test the script offline without touching a TV.

Repeat three times per build under matching conditions. Compare jank percentages and high-percentile frame times. Use the physical remote separately for held input. The automated taps cannot measure end-to-end remote latency.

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

## Check Settings on TV build 214

1. Open Settings. Move through Watch, Subtitles and Personalize with Up and Down. Confirm a tap moves once and a held button stops at the end.
2. Enter Subtitles with Select or the arrow toward the panel. Open Primary language, cancel, then check that focus returns to that row and the value remains unchanged.
3. Select Arabic and English as primary and backup, then change the size. Compare the preview with a real subtitle. Automatic sync needs a matching reference. Verify manual offset and reset independently.
4. Press Back once to return to the category and once more to exit. Reopen Settings and check that preferences survived.
5. Repeat with the Arabic app language. The category rail moves to the right and Left enters the panel. Check larger text, external player mode and every layout. Restore your test preferences when done.
