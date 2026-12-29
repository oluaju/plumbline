# Treatment: What time's the bread?

A practice film. Corner Bakery is made up, and only what its own page says is used.

**The idea, in one sentence:** the bakery tells you when the bread is ready.
**Who it is for, and where they will see it:** neighbours, on a phone, in a vertical feed.
**The one thing it should make them do:** pre-order.
**The tension it opens on:** you never know when to turn up.
**Colours, type and logo:** the bakery's own: Flour, Crust, Ember and Oat, with Georgia. No changes.
**Screens:** `examples/showcase/design/index.html`, captured with `tools/film/capture.mjs`.

| # | Time (s) | Picture | Camera | Words on screen (4 at most) | Sound |
|---|---|---|---|---|---|
| 1 | 0 to 3 | The question, a word a beat, on Crust | slow drift up | What time's the bread? | muffled, opening up |
| 2 | 3 to 4 | The answer, filling the frame, on Ember | slight push | At 7. | silence |
| 3 | 4 to 8 | The whole phone with the real page | slow push | none | the beat returns: the reveal |
| 4 | 8 to 10 | Close on Pre-order. A tap at 8.5, then down to the line it leads to | slight push, then track down | none | beat |
| 5 | 10 to 14 | Name and the ask, held to be read | still | Corner Bakery, Pre-order | beat, fading from 12 |

```json
{
  "length": 14,
  "fps": 30,
  "bpm": 120,
  "shots": [
    {"n": 1, "t0": 0, "t1": 3, "words": "What time's the bread?"},
    {"n": 2, "t0": 3, "t1": 4, "words": "At 7."},
    {"n": 3, "t0": 4, "t1": 8, "words": ""},
    {"n": 4, "t0": 8, "t1": 10, "words": ""},
    {"n": 5, "t0": 10, "t1": 14, "words": "Corner Bakery Pre-order"}
  ]
}
```
