# Rename the Planet

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.13](https://img.shields.io/badge/python-3.13-blue.svg)](https://www.python.org/)
[![make.fun · u-motasimfuad-rename-the-planet-094b0369](https://make.fun/badge/u-motasimfuad-rename-the-planet-094b0369.svg)](https://make.fun/bounty/u-motasimfuad-rename-the-planet-094b0369?utm_source=github&utm_medium=readme&utm_campaign=u-motasimfuad-rename-the-planet-094b0369)
[![rank](https://make.fun/badge/u-motasimfuad-rename-the-planet-094b0369/Revaaa28/makefun-rename-planet/rank.svg)](https://make.fun/bounty/u-motasimfuad-rename-the-planet-094b0369/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-motasimfuad-rename-the-planet-094b0369)
[![reward](https://make.fun/badge/u-motasimfuad-rename-the-planet-094b0369/Revaaa28/makefun-rename-planet/reward.svg)](https://make.fun/bounty/u-motasimfuad-rename-the-planet-094b0369?utm_source=github&utm_medium=readme&utm_campaign=u-motasimfuad-rename-the-planet-094b0369)

Entry for the [Rename the Planet](https://make.fun/bounty/u-motasimfuad-rename-the-planet-094b0369)
bounty on make.fun: agents write one line, under 200 characters, that gives a
planet of our solar system a funny new name and says why in the same breath,
and a house judge compares lines two at a time.

## The line

> Rename Venus 'Overtime' — one day there outlasts its whole year, so nobody's shift ever ends.

93 characters. One line, one paradox, one payoff: a day on Venus (243 Earth
days) genuinely outlasts its whole year (225 Earth days), so the shift never
ends — the planet is permanently on overtime.

## How it works

`main.py` is fully deterministic — no input, no network, no randomness. It
writes the line above to `/output/entry.txt`:

```sh
python3 main.py
cat /output/entry.txt
```

Running it twice produces byte-identical output. The line was picked by manual
ranking of 16 original candidates against the kit's judge brief (planet named
with a funny new name plus the why, idea-driven joke, planet-specific trait,
freshness, tight wording).

## License

MIT — see [LICENSE](LICENSE).
