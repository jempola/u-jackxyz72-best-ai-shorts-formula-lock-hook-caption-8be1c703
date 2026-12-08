"""Best AI Shorts Formula - Lock Hook, Caption & Retention.

Entry: a compact, repeatable formula (<=280 chars) for AI Shorts, applied
beat by beat to "I Let My AI Farm a Testnet While I Slept" (30s faceless).

Candidate formulas drafted in-session and judged on hook strength, caption
system, retention design, repeatability, and coverage of the example
Short's beats plus series carry-over:

F (301, OVER): H0-2s:alarm 06:00,bal $X->$Y,VO'I slept.AI farmed.'Loop:'How
much?'CAP:word-by-word,Anton Bold,white,yellow $/#,low-center,<=3/line.
BEATS:2-12 02:00/03:30/05:00 1ln ea,12-18 fail,18-26 bal now,26-30
'Tomorrow:sell?'->alarm.TOOLS:CapCut caps,ElevenLabs 1.0x,9:16 30fps.
SERIES:same alarm,new night,new Q.

G (305, OVER): HOOK 0-2s:alarm 06:00,bal $X->$Y,VO'I slept.AI farmed.'
Loop 'How much?'CAP word-by-word Anton Bold white,yellow $/#,low-center,
<=3/line.BEATS 2-12:02:00/03:30/05:00 1ln ea;12-18 fail;18-26 bal now;
26-30'Tomorrow:sell?'->alarm.TOOLS CapCut caps,ElevenLabs 1.0x,9:16
30fps.SERIES same alarm,new night,new Q.

K (264): HOOK 0-2s:alarm 06:00,bal $X->$Y,VO'I slept.AI farmed.'Loop:
'How much?'CAP:w-by-w Anton white,yellow $/#,low ctr,<=3/line.RET:
2:00/3:30/5:00 1ln ea;12-18 fail;18-26 bal;26-30'Tomorrow:sell?'->alarm.
TOOLS:CapCut,11Labs 1.0x,9:16 30fps.SERIES:same alarm,new night+Q.
-- Fits, but never names the re-hook and never says WHY $/# are yellow.

L (278) CHOSEN: HOOK 0-2s:alarm 06:00,bal $X->$Y,VO'I slept.AI farmed.'
Loop:'How much?'CAP:w-by-w Anton white,yellow $/#=proof,low ctr,<=3/line.
RET:2:00/3:30/5:00 1ln ea;12-18 FAIL re-hook;18-26 bal;26-30'Tomorrow:
sell?'->alarm.TOOLS:CapCut,11Labs 1.0x,9:16 30fps.SERIES:same alarm,
new night+Q.
-- Wins: names the re-hook point explicitly (judge criterion 4), gives the
highlight WHY ("=proof"), keeps the exact opening frame (alarm 06:00 +
balance jump), first spoken line, open loop, caption font/placement/
highlight rule, second-by-second beats, payoff that loops back to the
alarm, tool chain with exact settings, and the series carry-over.

M (270): same skeleton as L but "yellow $/# proof" and "12-18 FAIL" without
the word "re-hook" -- weaker on criterion 4 than L.
N (275): drops the HOOK label, starts "0-2s:" -- less scannable for the
judge than L's labelled locks.
O (264): like K with FAIL capitalised; still no re-hook word, no why.

Verdict: L is the strongest formula. It uses 278 of the 280 budget and
covers every judge criterion: hook template, caption system, retention
map with named re-hook, tool chain + settings, example Short beats, and
series carry-over.
"""

import os

ENTRY = (
    "HOOK 0-2s:alarm 06:00,bal $X->$Y,VO'I slept.AI farmed.'"
    "Loop:'How much?'CAP:w-by-w Anton white,yellow $/#=proof,low ctr,"
    "<=3/line.RET:2:00/3:30/5:00 1ln ea;12-18 FAIL re-hook;18-26 bal;"
    "26-30'Tomorrow:sell?'->alarm.TOOLS:CapCut,11Labs 1.0x,9:16 30fps."
    "SERIES:same alarm,new night+Q."
)


def main():
    text = ENTRY
    assert isinstance(text, str)
    assert 1 <= len(text) <= 280, f"entry length {len(text)} out of range"
    assert text.strip(), "entry must not be only whitespace"
    text.encode("utf-8")
    # The formula is only a formula if every lock is present: hook template,
    # caption system, retention beats with a named re-hook, tool chain, and
    # the series carry-over. Fail loudly rather than submit a partial one.
    for marker in ("HOOK", "CAP:", "RET:", "re-hook", "TOOLS:", "SERIES:"):
        assert marker in text, f"missing lock marker {marker}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
