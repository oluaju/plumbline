# Treatment: <film name>

**The idea, in one sentence:**
**Who it is for, and where they will see it:**
**The one thing it should make them do:**
**The tension it opens on:**
**Colours, type and logo:** from `studio/brand/look.md`. Changes to them: none, or each one, waiting for the owner.
**Screens:** which build, which date, what is sample data.
**Owner's yes to this table:** not yet.

| # | Time (s) | Picture | Camera | Words on screen (4 at most) | Sound |
|---|---|---|---|---|---|
| 1 | 0 to 3 | | | | |

The block below is what `tools/film/gate.py` reads. One entry per hard cut. `words` is what is on screen near the end of that shot.

```json
{
  "length": 28,
  "fps": 30,
  "bpm": 120,
  "shots": [
    {"n": 1, "t0": 0, "t1": 6, "words": ""},
    {"n": 2, "t0": 6, "t1": 8, "words": ""},
    {"n": 3, "t0": 8, "t1": 28, "words": ""}
  ]
}
```
