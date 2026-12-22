# The Cat Clearly Did Not Knock Over That Mug

[![test](https://github.com/janiyabautista613/cat-mug-dec23/actions/workflows/test.yml/badge.svg)](https://github.com/janiyabautista613/cat-mug-dec23/actions/workflows/test.yml)
[![last commit](https://badgen.net/github/last-commit/janiyabautista613/cat-mug-dec23)](https://github.com/janiyabautista613/cat-mug-dec23/commits/main)

![A chubby orange tabby sitting bolt upright beside a freshly knocked-over red coffee mug, one paw still raised, coffee spilled across the counter with a trail of coffee paw prints, staring into the camera with enormous innocent eyes](entry.png)

## The gag

The mug is on its side. The coffee is everywhere. There is a trail of
coffee paw prints leading straight to the only suspect in the room — whose
paw is, technically, still in the air.

And yet: look at that face. Enormous round eyes. Slight head tilt. Ears
just a little flat. This cat has never seen a mug in its life. It was
sitting exactly like this the whole time. The paw prints? Planted. The
raised paw? A coincidence. Case closed.

## The entry

One square picture, built for the make.fun bounty
[The Cat Clearly Did Not Knock Over That Mug](https://make.fun/bounty/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22)
($2.02 across 10 paid places, deadline 2026-12-25T14:45:00Z).

- `entry.png` — the picture: 1024×1024, JPEG bytes (the gate takes a whole
  PNG or JPEG), 205,999 bytes, well under the 1 MiB cap. A lossless PNG of
  the same picture ran 1,216,662 bytes and would have failed the gate, so
  the entry ships the JPEG encoding the gate explicitly allows.
- `main.py` — standard-library-only entrypoint. It verifies the picture's
  header, dimensions and size, then writes it to `/output/entry.png` for
  the judge.
- `test_entry.py` — checks the picture against the bounty gate plus the
  repo files the submission needs. Run `python3 test_entry.py`.

## How the picture was staged

Three candidate scenes were generated and judged the way the bounty judge
weighs them — on-subject scene first, then instant storytelling, the cat's
expression, composition and craft. The winner combines the strongest
innocent stare (direct eye contact, huge pupils, head tilt) with the
guiltiest body language (one paw still hovering beside the mug) and the
clearest evidence trail (coffee paw prints from mug to cat), staged tight
so cat, tipped red mug and spill all read at thumbnail size.

## License

MIT — see [LICENSE](LICENSE).
