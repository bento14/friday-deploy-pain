# Candidates — One Line, Real Pain: Deploying on a Friday

Method (copywriter): 22 headlines drafted before choosing, because the
winners hide in 15-25; clarity over cleverness; one concrete twist or
detail per line; then a 5-pass edit (structure, cuts, clarity, voice,
power) cutting roughly 25% from the winning draft. Stock phrasing
("never deploy on Friday", "see you Monday", "works on my machine")
was rejected on sight — the judge weighs originality right after humor.

Judge criteria, most important first: (1) single line on subject,
(2) humor, (3) originality, (4) recognisability, (5) concision within
140 characters. Gate below is sliced by criterion, never aggregate-only
(eval-frameworks): a line that collapses on any slice loses even if its
total looks fine.

## The 22 candidates

1. Deploying on Friday is just scheduling your weekend in the incident channel.
2. I deployed at 4:59 Friday; by 5:01 my weekend had a status page and three Slack threads.
3. A Friday deploy turns your weekend into unpaid QA, with bug reports delivered by 3 a.m. pager.
4. The feature flag was off, but my Friday deploy somehow rolled the outage out to 100% of users.
5. I pushed a one-line fix Friday; production replied with a 900-line stack trace and my Saturday.
6. Nothing builds confidence like deploying Friday and leaving your laptop charger at the office.
7. My Friday deploy passed tests, staging, and review — production was where it met its first user.
8. I merged the PR Friday; production merged my Saturday into the incident channel.
9. The deploy took 40 seconds Friday. The rollback has been "almost done" since Saturday breakfast.
10. Deploying Friday to get ahead of Monday just makes Monday arrive early, wearing a pager alert.
11. It was "just a config change" Friday, right up until DNS introduced itself to the whole company.
12. I deployed Friday so users could enjoy it all weekend; they did, in the support tickets.
13. Friday's "small change" touched one file, two caches, and every plan I had until Monday.
14. I said "quick deploy, then dinner" Friday. Dinner is now scheduled after the postmortem.
15. Production on Friday is a toddler: quiet all week, then it finds the one button you just shipped.
16. My weekend plans survived code review, CI, and staging. They died in production at 6:12 p.m.
17. Deploying Friday is lending production your weekend and hoping it returns it undamaged.
18. The rollback button worked perfectly Friday; it was the only part of the release that did.
19. I shipped Friday with a feature flag, a dashboard, and the confidence of a man ignoring both.
20. One Friday deploy later, my out-of-office reply was answering incident alerts.
21. I deployed at 5 p.m. Friday and spent Saturday explaining that "intermittent" meant "for everyone."
22. A Friday deploy is a calendar invite production accepts on behalf of your entire weekend.

## Gate — sliced by judge criterion (1-5 each, finalists only)

| # | Humor | Originality | Recognisability | Concision | Weakest slice |
|---|-------|-------------|-----------------|-----------|---------------|
| 3 | 5 | 5 | 5 | 5 | none |
| 4 | 5 | 5 | 3 | 4 | recognisability (flag rollout is insider) |
| 5 | 5 | 3 | 5 | 4 | originality (stack-trace contrast is familiar) |
| 9 | 4 | 4 | 5 | 4 | humor (wry, not a laugh) |
| 20 | 4 | 4 | 4 | 5 | humor (clever, smaller punch) |
| 22 | 4 | 5 | 4 | 5 | humor (metaphor lands soft) |
| 2 | 4 | 3 | 5 | 3 | originality + concision |
| 16 | 4 | 3 | 5 | 4 | originality |

All 22 pass slice 1 (single line, on subject) and the 140-char cap.
#3 is the only finalist with no collapsed slice: the unpaid-QA twist is
fresh (not a stock rollback/on-call line), anyone who has pushed before
a weekend recognises it instantly, and the 3 a.m. pager is the concrete
detail that lands the punch at the end.

## 5-pass edit of the winner

Draft: "Deploying code on a Friday afternoon turns your whole weekend
into unpaid QA work, except the bug reports are delivered to you
personally by a pager at three in the morning."

1. Structure: setup (Friday deploy) -> twist (unpaid QA) -> punch (pager).
2. Cuts (~25%+): "code on a", "afternoon", "whole", "work", "except",
   "to you personally", "three in the morning" -> "3 a.m.".
3. Clarity: "A Friday deploy" beats "Deploying code on a Friday".
4. Voice: read aloud; the comma before "with" gives the punch its beat.
5. Power: "delivered by 3 a.m. pager" ends on the concrete image.

Final line (in main.py):

A Friday deploy turns your weekend into unpaid QA, with bug reports delivered by 3 a.m. pager.
