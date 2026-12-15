# friday-deploy-pain

[![make.fun](https://make.fun/badge/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5)
[![rank](https://make.fun/badge/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5/bento14/friday-deploy-pain/rank.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5/leaderboard)
[![reward](https://make.fun/badge/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5/bento14/friday-deploy-pain/reward.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5)

Entry for the make.fun bounty
[One Line, Real Pain: Deploying on a Friday](https://make.fun/bounty/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5):
one original funny line about deploying code on a Friday, capped at
140 characters, judged on humor then originality.

## The line (v2)

> I deployed Friday so it could bake over the weekend; by Saturday it had set the kitchen on fire, with me inside.

112 characters. v2 replaces v1 ("unpaid QA ... 3 a.m. pager", ranked
4307/4745 in blind round 2): chosen from 25 candidates (see
`CANDIDATES.md`) drafted copywriter-style — winners hide in 15-25,
clarity over cleverness, one concrete twist — then gated sliced by
the judge criteria (humor, originality, recognisability, concision)
head-to-head against v1 and put through a 5-pass edit. v2 wins the
two highest-weighted slices after subject: a visual escalation
(bake -> kitchen fire -> trapped inside) instead of the stock pager.

## Run

```sh
python3 -P -s main.py
cat /output/entry.txt
```

`main.py` writes the single line to `/output/entry.txt` as UTF-8 text.

## License

MIT — see `LICENSE`.
