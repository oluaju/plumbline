# The sound bar for a product film

The owner hears and picks the song before anything is built. Then the picture is cut to it.

## The parts
| Part | Rule |
|---|---|
| Song | One licensed track, one unbroken stretch, in its own time. No loops, no joins you can hear. |
| Opening | It may start muffled, as if through a phone, and open up as the tension builds (`"muffle"` in the map). |
| Breath | At least 0.4 s of silence before the reveal. The original film held 2 seconds. |
| Reveal | The song returns at full strength on its own downbeat. It is among the 3 loudest moments. |
| Changes | Every cut and tap falls on a beat, or has its own recorded sound. |
| Ending | The music's own end, or a fade that lets it ring. Never a hard stop (`video/sound.md` section 4). |

## Levels and sources
The levels (-14 LUFS, true peak at or below -2 dBTP, on the final encoded file), the rules for sources and licences, and the ending are shared with every cut and stated once in `video/sound.md` section 4. `tools/film/master.py` sets the levels and `tools/film/gate.py` checks them. For a product film, the sources are written in `SOUND.md`.
