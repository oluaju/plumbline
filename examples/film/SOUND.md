# Sound map: What time's the bread?

**The song:** none yet. `draft_beat.py` makes a plain 120 bpm beat in code, only so the timing can be checked. This film is a draft until its owner picks and licenses a song.

| Sound | Source | Licence, what it covers, and where it is kept |
|---|---|---|
| Draft beat | `draft_beat.py` in this folder | Same as this repo. Not for a finished film. |

```json
{
  "start": 0,
  "muffle": [0, 2.75],
  "breath": [3, 4],
  "fade_out": [12, 14],
  "loudness": {"lufs": -14, "true_peak": -2},
  "reveal": 4,
  "events": [
    {"t": 3, "kind": "beat", "sound": "silence"},
    {"t": 4, "kind": "reveal", "sound": "the beat returns"},
    {"t": 8, "kind": "beat", "sound": "beat"},
    {"t": 8.5, "kind": "tap", "sound": "beat"},
    {"t": 10, "kind": "cut", "sound": "accented beat"}
  ]
}
```
