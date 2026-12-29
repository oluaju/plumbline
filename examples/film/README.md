# Practice film: What time's the bread?

Fourteen seconds, vertical, for the made-up Corner Bakery. The screen in it is the real example page in `examples/showcase/design/`. The sound is a draft beat made in code, not a finished soundtrack.

![One frame from each shot](shots.jpg)

From this folder, with Node 18 or later, Python 3, NumPy, `ffmpeg` and Chrome:

```bash
npm install
node ../../tools/film/capture.mjs . ../showcase/design/index.html home .preorder "#saturday"
node ../../tools/film/render.mjs . silent.mp4
python3 draft_beat.py draft-beat.wav
python3 ../../tools/film/master.py silent.mp4 draft-beat.wav film-draft.mp4 --map SOUND.md
python3 ../../tools/film/gate.py film-draft.mp4 --format 9:16 --length 14 --map SOUND.md --treatment TREATMENT.md --report gate.md
```

To start your own, copy `film.html`, then change the tables at the top of its script. The full method is in `playbook/film/GUIDE.md`.
