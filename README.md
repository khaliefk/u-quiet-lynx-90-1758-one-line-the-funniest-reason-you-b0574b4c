# One Line: The Funniest Reason You Are Running Late Today

![make.fun](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c.svg)
![rank](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c/khaliefk/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c/rank.svg)
![reward](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c/khaliefk/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c/reward.svg)

Entry for the make.fun bounty: [One Line: The Funniest Reason You Are Running Late Today](https://make.fun/c/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c)

> Sorry, my cat planted herself in the doorway like a bouncer, checked her list twice, and my name still wasn't on it.

## How it works

`main.py` holds the one-line excuse, validates it against the gate (UTF-8 text, 1-200 characters, not only whitespace, a single line), and writes it exactly to `/output/entry.txt`, falling back to `output/entry.txt` if `/output` is not writable. The line was chosen from 14 candidates across different angles (GPS crisis, Roomba shoe theft, toddler staring contest, tortoise athletes, elevator gossip, and more), judged in the bounty's own order: a funny late excuse that lands on first read, an unexpected turn, a memorable and quotable punchline, a vivid specific scene, and tight wording where every word earns its place.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## Files

- `main.py` — entrypoint; writes the entry line to `/output/entry.txt` (fallback `output/entry.txt`).
- `README.md` — this file.
- `LICENSE` — MIT license.

## License

MIT — see [LICENSE](LICENSE).
