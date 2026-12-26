# Step 4: missions, challenges and honest progress

Status: live on theforgenetwork.net since 26 December 2026 (commit 0281b1eb, database snapshot saved, migration 033 applied).
Branch: `claude/step-4-missions`

## What is new

**For members**
- Missions page: Today, This week, Anytime and Challenge, with progress, XP, time left and a button to the right place. Nothing to claim, the server counts.
- Challenges with start and end dates and a live ranking. Everyone who reaches the target gets the XP. Finished challenges stay readable for 14 days.
- One Achievements area: Badges (with real progress), Missions, Leaderboard, Certificates, and "How XP works" with every reward and its limit.
- Today's mission on Home and on the campus page.
- Finishing a learning path of two or more courses pays once (500 XP by default).

**For campus administrators and professors**
- Control Center, Missions: daily, weekly, one-off or challenge, for the campus or one course. Ten kinds of real activity to choose from. "Add the drafts" creates three drafts to start from.
- Limits: 50 XP daily, 250 weekly, 1000 for others. At most three running of one kind per campus.
- Once somebody has finished a mission, what counts is locked and it can only be archived.

**Video time is checked by the server**
- Before: one false request could finish a 10-minute lesson in under a second. Now watch time is limited by the real time that passed (up to double speed). Skipping to the end or leaving the page open does not finish a lesson.
- Lessons already finished stay finished. Earlier partial progress is kept.

## Fixed on the way

- A mission with 0 XP paid 100 XP.
- "Ends" stopped at the start of the last day instead of the end.
- Editing a mission removed its badge.
- Passing the same quiz again counted for missions.
- Accepting several answers to one question paid each time.
- The weekly leaderboard started on Monday UTC, not Monday in the site's time zone.

## Changed for members

- Replies earn XP from 20 characters, up to 10 a day.
- The campus Missions tab shows only that campus's missions. Missions for everyone are under Achievements.

## Database (migration 033)

- `gr_forge_missions`: `kind`, `period`, `course_id`, `created_by`, five more activity types.
- `gr_forge_user_missions`: `period_key`. The rule changes from one record per member and mission to one per member, mission and period. Existing records become "once".
- `gr_forge_lesson_progress`: `watched_seconds` (filled from the furthest point reached) and `watch_clock`.
- Undo: commands are at the top of the file. Tested on a copy: same tables and same rows afterwards. Undoing deletes the daily and weekly completion records. XP already paid stays.

## Tests

| Suite | Result |
|---|---|
| step4 (new) | 22 of 22 |
| roles | 24 of 24 |
| step3 | 17 of 17 |
| step2 | 14 of 14 |
| phase2 | 27 of 27 |
| phase3 | 11 of 11 |
| audit_flows | 21 of 21 |
| billing | 35 of 35 |
| audit_pages | 194 page loads, 0 problems |

In an earlier full run the roles suite stopped at sign-in, because the test moved on before the sign-in redirect finished. The test now waits for it.

## Known limits

- A video without a saved length uses the length reported by the member's browser until a course editor opens that lesson once.
- Text lessons are still finished with a click.
- "Learning days" missions count the whole platform, not one campus.
- "Update your portfolio" missions wait for Step 5, which adds the portfolio.
- No missions exist after deploying. Staff create them or start from the drafts.
