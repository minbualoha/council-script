---
name: council-script
description: >-
  Download verbatim Honolulu City Council meeting scripts (cleaned YouTube
  auto-captions only) for titles containing regular, planning, or zoning in the
  past-month lookback. Use when the user asks for council script, verbatim
  script, council transcripts, or this skill by name. Do not write meeting notes.
---

# Council Script

This step only. Find matching meetings and save verbatim scripts. Do not write notes, speaker summaries, testimony recaps, or vote write-ups.

## Defaults

- Channel: `https://www.youtube.com/@HonoluluCityCouncil`
- Archive: `https://hnldoc.ehawaii.gov/hnldoc/videos` (year = current year)
- Lookback: from the day the user asked, back one calendar month. Example: asked August 13 → include meetings on or after July 13. Meeting date or upload/availability date counts.
- Title match (case-insensitive; treat punctuation/spacing variants as matches): `regular`, `planning`, or `zoning`. Examples: `Regular Council`, `REG COUNCIL`, `Zoning & Planning`, `2026-07-16 Zoning & Planning`.
- Skip honorary-certificate videos and other committees unless the title itself matches.
- Save folder (override if the user names another path):
  `C:\Users\minbu\Documents\Documents\Cursor\work related\council notes 2`
- Filename: `transcript-YYYY-MM-DD-short-meeting-title.txt`
- Tools: `py -3` and `yt-dlp` (`py -3 -m pip install yt-dlp` if missing)

## Workflow

```
Council Script:
- [ ] 1. Discover candidates (HNLDOC + YouTube; do not trust /videos alone)
- [ ] 2. Keep matches in the lookback window
- [ ] 3. Download English auto-captions
- [ ] 4. Clean VTT → verbatim script
- [ ] 5. Save transcript-*.txt only; tell the user the paths
```

### 1. Discover

Search all of these. Recent live archives often appear on HNLDOC and in search/playlists before the channel `/videos` tab.

1. HNLDOC videos table. Capture meeting name, date, materials URL (`/hnldoc/agenda/####`), and Video href (often `https://youtube.com/live/<id>`).
2. YouTube search and playlists, not only `/videos`:

```bash
py -3 -m yt_dlp --flat-playlist --playlist-end 20 --print "%(id)s | %(title)s | %(webpage_url)s" "https://www.youtube.com/@HonoluluCityCouncil/search?query=2026%20Zoning"
py -3 -m yt_dlp --flat-playlist --playlist-end 20 --print "%(id)s | %(title)s | %(webpage_url)s" "https://www.youtube.com/@HonoluluCityCouncil/search?query=2026%20Regular"
```

Useful playlists: Zoning & Planning `PLydkOQEYbkeMH37nYfSWBp-LcVLH2t4MM`; Full Council `PLydkOQEYbkeNDEIBll6_taOTUARNIq_mB`.

If no matches in the window, say so. Do not add older meetings unless the user asks.

### 2. Download captions

YouTube UI may say captions are unavailable while automatic captions still exist. Prefer `en-orig`, then `en`.

```bash
py -3 -m yt_dlp --list-subs --skip-download "https://www.youtube.com/watch?v=VIDEO_ID"
py -3 -m yt_dlp --write-auto-sub --sub-langs "en,en-orig" --skip-download -o "outputs/council-transcripts/YYYY-MM-DD-short.%(ext)s" "https://www.youtube.com/watch?v=VIDEO_ID"
```

If no captions exist, say so and skip that meeting. Do not invent a script.

### 3. Clean to a verbatim script

Run [scripts/clean_vtt.py](scripts/clean_vtt.py) on the `en-orig` (or `en`) VTT. It strips timestamps, cue tags, and duplicate consecutive lines, then joins fragments into readable paragraphs. Decode `&gt;` / `&amp;` entities.

Header to include at the top of each script:

```
<Title>
Source video: <YouTube URL>
Transcript source: YouTube automatic English (original) captions, cleaned of timestamps and duplicate cue lines.
Limitation: automatic speech recognition; Hawaiian names/places and vote tallies may be garbled.
```

Then a `VERBATIM SCRIPT` section. Keep spoken words. Do not summarize.

### 4. Save and report

Write only `transcript-YYYY-MM-DD-short-meeting-title.txt` into the save folder. Optional raw VTT may stay under `outputs/council-transcripts/`.

In the reply, list each match (title, URL, meeting date) and the saved script path. No notes files.
