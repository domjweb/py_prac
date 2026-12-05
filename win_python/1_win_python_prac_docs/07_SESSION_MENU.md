# 07 — Session Menu (choose on the day)

**EPS:** §2, §9

There is **no fixed weekly schedule.** Any day — weekday or weekend, before, during a break, or after work — you pick the session that fits *today*. Nothing carries over. A skipped day is just a skipped day.

## 1. Pick today's session (30 seconds)

**Q1 — How much time do I realistically have?** (Be honest; count only uninterrupted time.)
**Q2 — How's my energy?** High / OK / Low

| Time available | Energy high or OK | Energy low |
|---|---|---|
| **< 15 min** | Rest — or a 10-min Variant I recall | **Rest** |
| **15–30 min** | **Recovery** | Recovery (recall variant) or Rest |
| **45–90 min** | **Track B** | Track B 45-min, or Recovery |
| **2 h+** | **Track A** (Python block or Python-only deep session) | Track B 90-min |
| **3–4 h** | **Track A** full | Track A with a longer break, or Track B |

Rules:
- Work obligations come first. Choosing Recovery or Rest on a heavy work day is following the plan, not breaking it.
- **Never** double the next session to make up time.
- You can **downgrade mid-session** (A → B → Recovery) at any point. Close properly (verify + log) and stop.

## 2. Decide the content (2 minutes)

1. Open [08_PROGRESS_LOG.md](08_PROGRESS_LOG.md) → look at the last entry's **Next** line and the **focus-cycle pointer**.
2. Pick: one routine drill (pool level per your assessment), one challenge (next unfinished in [05_CHALLENGES.md](05_CHALLENGES.md), or generate one), and the next project milestone.
3. Write **one observable success criterion** (e.g., *"`uv run pytest` passes with ≥3 new tests for P1 milestone 1.2"*).

## 3. Focus cycle (rotate by session, not by weekday)

Each session leans toward the next focus area in the cycle. After a session, advance the pointer by one. If you skip days, you resume where you left off.

| Step | Focus | Leans the session toward… |
|---|---|---|
| 1 | Fundamentals | L1/L2 language drill, Variation challenge |
| 2 | Environments & CLI | Variant S routine, ops micro-drills O.1/O.3/O.6, PY-C-011-type challenges; applied block can be an [Environments Lab](../../win_practice/environments/02_DRILLS.md) drill |
| 3 | Git | Ops micro-drills O.2/O.4/O.5, a branch/merge milestone |
| 4 | Testing | Add/improve tests on an older drill; pytest features; challenge with tests-first |
| 5 | Debugging | Variant D routine, a Diagnosis challenge, debugger use |
| 6 | Project build | Most of the time on the next project milestone(s) |
| 7 | Integration & review | Variant I recall, review last ~6 sessions' commits, update levels in the tracker |

"Leans toward" means it influences the choice — every session still has drill + challenge + applied work.

---

## 4. Session templates

### Track B — Focused (default 60 min)

| Min | Block | What |
|---|---|---|
| 0–15 | Routine | [04_ROUTINES.md](04_ROUTINES.md) standard sequence + one pool drill |
| 15–35 | Challenge | One challenge, independent attempt → hints if needed |
| 35–55 | Applied | Next project milestone |
| 55–60 | Close | Verify, `git diff`, commit, log entry |

**45-min version:** Routine 10 · Challenge 15 · Applied 15 · Close 5
**90-min version:** Routine 15 · Challenge 25 · Applied 40 · Close 10

### Track A — Python block within a full four-language day

When Track A covers all four languages (per EPS), Python's share is:

| Min | Block | What |
|---|---|---|
| 15 | Python routine | Standard sequence + drill |
| 10–15 | Python challenge | One challenge (part of the 45-min shared challenge block) |
| 0–65 | Applied | Only if Python owns the applied/infrastructure block today; otherwise another language or shared ops does |

Rotate language order between Track A sessions so Python isn't always first or last.

### Track A — Python-only deep session (until the other language tracks exist, or by choice)

A single-language variation of Track A, ~180–200 min (extendable to 4 h):

| Min | Block | What |
|---|---|---|
| 0–20 | Routine | Standard sequence + drill + one ops micro-drill |
| 20–30 | Recall | Variant I: re-implement an older drill from memory |
| 30–75 | Challenges | Two challenges of different types (e.g., Combination + Diagnosis) |
| 75–85 | Break | Away from the screen |
| 85–150 | Applied | 2–3 project milestones |
| 150–170 | Ops/infra | Git, environment, or tooling task tied to the project (branch merge, ruff, CI prep…) |
| 170–190 | Close | Full verification, diff review, commits, log, update tracker levels |

### Recovery (15–30 min)

| Min | What |
|---|---|
| 2 | Navigate + `git status` |
| 10–20 | **One** meaningful thing: a drill, a diagnosis challenge, or a small fix in a project |
| 3–5 | Verify it ran/tested; log one line |

### Rest
Valid. Log nothing, or log `Rest` if you like seeing it. No make-up.

---

## 5. Session-start prompt (for ChatGPT / Claude)

Paste with the EPS file and this folder's relevant docs:

> Use the attached Engineering Practice System master plan and my Python track docs. Today I have **[time]** and chose **[Track A Python block / Track A Python-only / Track B 45/60/90 / Recovery]** on **Windows PowerShell 5.1**. Focus-cycle step: **[N – name]**. My current levels: language **[L?]**, ops **[L?]**. Last session: **[paste last log entry]**. Give me the standard warm-up with a fresh drill from the right pool, one new challenge at my level with acceptance tests and withheld hints, and the next applied milestone with a verification command. Don't reveal solutions. At the end, help me verify and write the session log.

## 6. Closing checklist (every session, every track)

- [ ] Verification ran (tests/commands) and I saw the result
- [ ] `git diff` reviewed; useful work committed with a meaningful message
- [ ] Log entry added (2–6 lines is enough)
- [ ] Focus-cycle pointer advanced
- [ ] Next action written down so tomorrow-me can start in 2 minutes
