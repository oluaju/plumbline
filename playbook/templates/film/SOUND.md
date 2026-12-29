# Sound map: <film name>

**The song:** title, artist, tempo, and the stretch used.
**Chosen by the owner on:**

| Sound | Source | Licence, what it covers, and where it is kept |
|---|---|---|
| | | |

The block below is what `tools/film/master.py` and `tools/film/gate.py` read. Times are film seconds, except `start`, which is where in the song the film begins. Leave out `muffle` if the song opens clean. List an event for every cut, tap and beat that a picture change lands on. Kinds: `beat`, `cut`, `tap`, `reveal`.

```json
{
  "start": 0,
  "muffle": [0, 5.5],
  "breath": [6, 8],
  "fade_out": [25.6, 28],
  "loudness": {"lufs": -14, "true_peak": -2},
  "reveal": 8,
  "events": [
    {"t": 6, "kind": "beat", "sound": "silence"},
    {"t": 8, "kind": "reveal", "sound": "song returns"}
  ]
}
```
