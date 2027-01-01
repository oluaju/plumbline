# Sound: dialogue, music, effects and the mix

People forgive a soft picture; they leave over bad sound. Read it at `roles/cut.md` step 7, after picture lock, and run its checklist (section 5) before rendering. The rules every film shares (levels, sources, the ending, listening, muted) are in section 4.

## 1. Tracks, kept apart

Keep these on their own tracks from the start, so each can be fixed and measured alone:

| Track | What is on it |
|---|---|
| Dialogue | Every voice, one track per speaker where you can |
| Room tone | 10 to 30 s of the room with nobody talking, from the same shoot |
| Effects | Sounds on cuts and actions (a door, a pour, a click) |
| Music | The bed, and any sting |

A version for another language or a caption-only version then needs only the dialogue swapped or muted.

## 2. Dialogue first

1. **Clean, in this order:** cut out bumps and mouth clicks, then remove hum (a narrow cut at 50 or 60 Hz and its harmonics), then a high-pass around 80 Hz for most voices, then noise reduction only as far as it stays natural. Too much noise reduction sounds like a phone call underwater; stop before that.
2. **Even it out:** gain each clip so the speaker sits at one level, then light compression (a ratio near 2:1 to 3:1, 3 to 6 dB of reduction on peaks). The listener should never reach for the volume.
3. **Edits in speech** get a crossfade of 2 to 4 frames so they do not click, and room tone under the join so the background does not drop out.
4. **Every gap** in dialogue is filled with room tone. Silence that is really silent sounds like a fault.
5. **No cloned or generated voice** in finished work, and no voice changed to say words the person did not say.

## 3. Music and effects

- **The music serves the voice.** Under speech, the bed sits roughly 18 to 25 dB below the dialogue as a starting point; set it by ear on a phone speaker, where music masks speech most. Duck it under speech and let it rise in the gaps, with ramps of about 0.3 to 0.5 s so the pumping is not heard.
- **Cut music on its phrases.** An edit in a track lands on a downbeat, ideally at a phrase start, with the cut hidden under a hit or a change. Time the film's biggest picture moments to the music's changes.
- **End on purpose:** section 4.
- **Sound on the cuts that should be felt:** an effect on the moment, landing on its picture or one frame after (`MOTION.md` section 4), never before.
- **Sources:** section 4.

## 4. Levels, sources and the ending, for every film

This section is the one statement of these rules for every video in the playbook: a cut (`/cut`) and a product film (`/launch film`). Other pages point here. `tools/video-check.py` and `tools/film/gate.py` check the same online numbers.

- **Online target:** -14 LUFS integrated, within 1 LU, and true peak at or below -2 dBTP. Platforms turn loud files down, so mixing louder only costs dynamics.
- **Measure on the final encoded file.** Encoding to AAC raises the true peak, so a mix that was fine in the timeline can fail after export. A number measured before the final encode does not count.
- **A written spec from the owner wins** (a broadcaster's EBU R 128 at -23 LUFS and -1 dBTP, a cinema, an event screen), named in the brief or paper edit and passed to the checker (`--lufs`, `--tp`, or `--target broadcast` for `tools/video-check.py`). `tools/film/gate.py` checks only the online target: for a product film made to another spec, set it in `SOUND.md` for `master.py`, measure with `video-check.py --lufs --tp`, and list the gate's loudness line as declined with the spec named. A quieter mix for a film that is mostly speech is a spec change too: ask, write it down, then pass it. Never guess a spec.
- **Short-term loudness stays steady:** no spot more than about 6 LU louder than the dialogue for no reason (an ad that shouts at its end is a fault).
- **Stereo unless the spec says otherwise,** 48 kHz. Check it in mono once: nothing should vanish.
- **Sources:** every track, effect and stock sound is ours or licensed. Its source, licence and the date it was licensed are written down (the paper edit for a cut, `SOUND.md` for a product film). The licence covers every platform the film goes to, and paid ads if it will run as one. A library's "free" track still has terms; read them. Nothing from another company's films.
- **Sound made in code is a draft,** replaced with recorded or licensed sound before delivery.
- **The ending is chosen:** the music's own end, or a fade that lets it ring. Never a hard stop in the middle of a bar.
- **Listened to, not only measured.** An agent cannot hear. A person listens to the whole film once on headphones and once on a phone speaker, and a listening tool is used where one is installed (`OPTIONAL-SKILLS.md`).
- **It works muted:** the idea and the ask come across with the sound off.

## 5. Sound checklist

1. Is the dialogue clear over the music on a phone speaker, all the way through?
2. Does every edit in speech have a crossfade of at least 2 frames, with no click and no drop in background?
3. Is every gap filled with room tone, with no dead digital silence?
4. Is noise reduction light enough that voices still sound like the people?
5. Do music edits land on phrases, and does the music end where it was meant to?
6. Does every felt cut have a sound on it or one frame after, never before?
7. Is every track and effect ours or licensed, with source and licence written down?
8. On the final encoded file, are integrated loudness and true peak on target (`tools/video-check.py`)?
9. Does it hold up in mono?
10. Has someone listened to the whole thing on headphones and on a phone speaker?

## Sources

Read on 9 Dec 2026 and summarised here in our own words.
- EBU R 128 and its supplements, loudness and dialogue: https://tech.ebu.ch/docs/r/r128s4.pdf
- Netflix sound mix specifications and best practices: https://backlothelp.netflix.com/hc/en-us/articles/360001794307
- Frame.io, broadcast audio specs every editor must understand: https://blog.frame.io/2017/08/09/audio-spec-sheet/
- Adobe, automatic audio ducking: https://helpx.adobe.com/premiere-pro/how-to/automatic-audio-ducking.html
- Epidemic Sound, getting the volume right in videos: https://epidemicsound.com/blog/how-to-get-the-volume-right-in-your-videos
- The music-under-dialogue range and compression settings are common starting points from editing guides, not a standard. Set them by ear.
