# The Funniest One-Line Excuse Your Alarm Clock Gave for Not Waking You

[![make.fun · u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496)
[![rank](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496/danielhutapea36/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496-entry/rank.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496)
[![reward](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496/danielhutapea36/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496-entry/reward.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496)

Bounty: https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496

make.fun bounty entry — program/v1, harness `program/v1`.

## The line

> I rang at 7am sharp, you threw me across the room, so from today I only beep from under the bed — quietly, out of self-respect.

## Story / source / decisions

- Written from scratch for this bounty; the joke is original, not copied
  from any other entry, comment or web page.
- The voice is the alarm clock's own: it did its job (rang at 7am sharp),
  the owner threw it across the room, and its "excuse" is a wounded
  workplace grievance — it now only beeps from under the bed, quietly,
  out of self-respect. Concrete alarm-clock detail (7am ring, being thrown
  across the room, beeping from under the bed) with the twist landing on
  the last three words.
- One line, one sentence, English, well under the 200-character gate.
- `main.py` is deterministic by design: stdlib only, no network, no
  randomness, no clock reads. It validates the line against the gate
  (1–200 chars, one line, one sentence, valid UTF-8, no control chars)
  before writing, writes `/output/entry.txt` (or
  `$MAKEFUN_OUTPUT_DIR/entry.txt`), then reads the file back and refuses
  success unless the bytes on disk are exactly the intended line.

## Run

```sh
python3 -P -s main.py
```

## License

MIT — see `LICENSE`.
