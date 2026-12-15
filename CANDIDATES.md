# Candidates v2 — One Line, Real Pain: Deploying on a Friday

Upgrade reason: v1 ranked 3534/4109 in round 1, then 4307/4745 in
round 2 (same score 392189, field grew). Auto-upgrade on rank drop.

v1 line (94 chars):
> A Friday deploy turns your weekend into unpaid QA, with bug reports delivered by 3 a.m. pager.

Diagnosis of v1's collapse: abstract ("unpaid QA" is a concept, not a
scene), the pager-at-3-a.m. punch is the most stock image in the whole
field, and nothing visual happens. In a 4,745-entry pairwise field the
judge sees thousands of pager/weekend-ruined lines; v1 is one of them.

Method (copywriter): 25 candidates drafted before choosing, winners
hide in 15-25; clarity over cleverness; one concrete twist; stock
phrasing (never deploy Friday, see you Monday, works on my machine,
rollback, 3 a.m. pager, incident channel, postmortem) rejected on
sight. Then a 5-pass edit (structure, cuts, clarity, voice, power).

Judge criteria, most important first: (1) single line on subject,
(2) humor, (3) originality, (4) recognisability, (5) concision within
140 characters. Gate sliced by criterion, never aggregate-only
(eval-frameworks).

## The 25 candidates

1. I deployed Friday at 4:58; by 4:59 production had booked me a weekend shift I never applied for.
2. Friday deploy: my code met real users, and my dinner reservation met the cancellation policy.
3. I shipped Friday so Monday would be easy; Monday arrived Saturday, drunk, banging on the database.
4. Deploying Friday is leaving a toddler alone with a wedding cake and calling it monitoring.
5. My Friday deploy passed staging, where the only user was me, clicking gently like it owed me money.
6. I deployed Friday and my weekend plans immediately entered read-only mode.
7. Production took my Friday deploy personally: it waited until my first bite of dinner to fall over.
8. A Friday deploy is a group project where production does its part at 2 a.m. and credits you.
9. I pushed Friday; by dessert my phone had more incident alerts than my table had chairs.
10. Deploying Friday: confidence at five, archaeology by Saturday, digging logs for the line I swore was harmless.
11. My Friday one-line fix was one line in the diff and 400 lines in the error log it inspired.
12. I deployed Friday to beat the Monday rush; the rush found me Saturday in my pajamas.
13. Friday's deploy was so small, the outage needed a magnifying glass to find where it started.
14. I shipped Friday, then watched my out-of-office reply get promoted to incident commander.
15. Deploying on Friday is handing production a loaded confetti cannon in a library.
16. My code went live Friday; my weekend went into maintenance mode without a status page.
17. I deployed Friday and spent Saturday apologising to users by first name, from their tickets.
18. The Friday deploy worked for everyone except the 12,000 people who tried to log in.
19. I merged Friday because CI was green; production preferred red and redecorated the dashboard.
20. I deployed Friday; production RSVP'd to my weekend, brought 3,000 users, and ate all the snacks.
21. Shipping Friday is proposing to production in public: everyone claps, then it says no at dinner.
22. My Friday deploy didn't break production; it introduced production to load, users, and consequences.
23. I deployed Friday; production waited until I was in the shower, shampoo in my eyes, to page me.
24. Friday deploy: staging said "perfect", production said "hold my traffic".
25. I deployed Friday so it could bake over the weekend; by Saturday it had set the kitchen on fire, with me inside.

## Gate — sliced by judge criterion (1-5 each, finalists + v1)

| Line | Humor | Originality | Recognisability | Concision | Weakest slice |
|------|-------|-------------|-----------------|-----------|---------------|
| v1 unpaid QA / 3 a.m. pager | 3 | 3 | 5 | 5 | humor+originality: abstract, stock pager |
| 25 bake / kitchen fire | 5 | 5 | 4 | 4 | recognisability ("let it bake" is dev idiom) |
| 11 one-line fix / 400-line log | 4 | 4 | 5 | 5 | humor: wry contrast, no scene |
| 14 out-of-office promoted | 4 | 5 | 5 | 5 | humor: clever, dry, smaller laugh |
| 23 shower / shampoo pager | 5 | 4 | 5 | 5 | originality: pager punch again, scene saves it |
| 1 weekend shift never applied for | 4 | 4 | 5 | 5 | originality: shift metaphor is familiar |
| 12 Monday rush / pajamas | 4 | 4 | 5 | 5 | humor: soft landing |
| 15 confetti cannon in library | 4 | 5 | 3 | 5 | recognisability: no deploy consequence |

Head-to-head v2 (#25) vs v1, sliced in judge order:
1. On subject: tie — both single lines about deploying Friday.
2. Humor: v2 wins clearly. v1 states a concept; v2 stages a visual
   escalation (bake -> kitchen fire -> trapped inside) with two beats.
3. Originality: v2 wins clearly. No pager, no rollback, no ruined-
   weekend stock phrasing; the bake/fire image is fresh in this field.
4. Recognisability: v1 wins narrowly (pager is universal; "let it
   bake over the weekend" needs the dev idiom, which deployers know).
5. Concision: v1 wins narrowly (94 vs 112 chars, both well under cap;
   length for its own sake does not count per the brief).

Verdict: PASS — submit v2. The judge brief says find the first
criterion where they differ and let it decide unless a later one
differs by much more. First difference is humor (criterion 2), where
v2 wins by a wide margin, and originality (3) confirms it. v1's only
wins are the two lowest-weighted slices, both narrow. No slice of v2
collapses (weakest is 4/5).

## 5-pass edit of the winner

Draft: "I deployed the feature on Friday afternoon so that it could
bake over the weekend, but by Saturday morning it had set the whole
kitchen on fire with me trapped inside it."

1. Structure: setup (deploy Friday, bake) -> escalation (kitchen
   fire) -> personal punch (with me inside). Three beats, one line.
2. Cuts (~25%): "the feature", "afternoon", "so that", "but",
   "morning", "whole", "trapped", trailing "it" all cut.
3. Clarity: "so it could bake" keeps the dev idiom intact; semicolon
   separates setup from consequence.
4. Voice: read aloud — comma before "with me inside" gives the last
   beat its pause; ends on the trapped narrator, not the fire.
5. Power: "set the kitchen on fire" is the strongest verb phrase;
   "inside" is the final word and the joke's lock clicking shut.

Final line (112 characters, in main.py):

I deployed Friday so it could bake over the weekend; by Saturday it had set the kitchen on fire, with me inside.
