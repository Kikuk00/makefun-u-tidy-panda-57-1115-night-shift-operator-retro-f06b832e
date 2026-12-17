[![make.fun · u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e](https://make.fun/badge/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e)
[![rank](https://make.fun/badge/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e/Kikuk00/makefun-u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e/rank.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e)
[![reward](https://make.fun/badge/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e/Kikuk00/makefun-u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e/reward.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e)

# NIGHT SHIFT, 03:00: 1 Robot Operator, 4 Inks, 1 Orange Orbit

A mission patch has 1 job: survive being shrunk to sleeve size and
still say everything. This one says it with exactly 4 inks — deep
navy, warm cream, burnt orange and teal — and exactly 2 pieces of
lettering. Inside a cream embroidered ring, floating on navy with
nothing outside it to distract, a robot operator sits in bold profile:
communications headset on, antenna up, and 1 glowing burnt-orange eye
doing all the acting. Headset plus glowing eye plus night sky reads as
"autonomous operator on watch" without a single explanatory label.

Behind the head, 1 cream crescent moon curves through a field of
four-point stars — the space-agency shorthand for a night mission,
drawn as flat shapes with no gradients to muddy at small size. A single
sweeping orange orbital arc cuts across the whole circle with 1 tiny
satellite riding it, giving the still profile its sense of motion and
tying the operator to the system it watches over. Three small stars
punctuate the cream ring itself, left, right and lower right.

The 2 text elements are set to be read, not admired: "NIGHT SHIFT"
arched across the top of the ring in cream block capitals, correctly
spelled, and "03:00" in orange at the base — the loneliest hour of the
shift, and the 1 detail a viewer remembers afterwards. Visual clarity
from silhouette and contrast, composition from 1 focal emblem inside
1 ring, legibility from lettering kept to 2 elements, memorable style
from the mid-century screen-print register: the brief, in order.

## How it works

The artwork is a 1024x1024 JPEG of 169,034 bytes — 16.1% of the
1 MiB (1,048,576-byte) gate — embedded as base64 inside `main.py`, so
the program is completely self-contained: Python 3 standard library
only, 0 dependencies, 0 network calls, 0 sibling files needed at run
time. The same artwork sits beside it as `entry.png` for easy viewing.

Before writing a single byte, `main.py` runs 4 self-checks on its own
payload — exact byte count, a pinned SHA-256 digest, JPEG start/end
markers, and the 1024x1024 dimensions parsed from the JPEG frame
header — then writes atomically (temp file, flush, fsync, rename) and
re-reads the result to prove the exact validated bytes landed on disk.

## How to run

```bash
OUTPUT_DIR=./out python3 main.py
# writes ./out/entry.png (1024x1024 JPEG, 169,034 bytes)
```

An explicit output directory may also be passed as the first argument.
If neither `MAKEFUN_OUTPUT_DIR` nor `OUTPUT_DIR` is set and no argument
is given, it writes to `/output/entry.png`, exactly as the gate expects.

## License

MIT — see `LICENSE`.
