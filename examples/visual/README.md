# Screen, tool, reel

Three pieces so a reader can see what the commands are for. The words are from the Plumbline README. The colours and type are this folder's look, not a client's brand.

| Piece | File | What it shows |
|---|---|---|
| Screen | `screen/index.html` | One page: the line, the three commands, one Install button |
| Tool | `tool/index.html` | A contrast check. `node test_contrast.js` from `tool/` |
| Reel | `reel/index.html` | A 360 by 640 frame that plays once, then holds. No sound |

The reel clock, at 60 fps, ease in `cubic-bezier(0.16, 1, 0.3, 1)`:

| What | From | To |
|---|---|---|
| The line draws | 0 | 900 ms |
| The weight appears | 450 ms | 600 ms |
| "Plumbline" | 900 ms | 1050 ms |
| The sentence | 1100 ms | 1250 ms |
| `/design`, `/build`, `/launch` | 1500 ms, then 80 ms apart | held |

Reduced motion shows the held frame and does not move. There is no audio, so a loudness check does not apply.
