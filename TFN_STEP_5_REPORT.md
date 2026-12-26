# Step 5: the five daily screens

Status: live since 26 December 2026 (commit 42edcb05, migration 034 applied, database snapshot saved first).
Branch: `claude/step-5-app-layout`

The layout follows the structure of realworldapp.com (five tabs, a daily checklist, a lesson path, a daily puzzle, squads). The look, words, icons and art are TFN's own. Nothing was taken from their site.

## The phone bar

Home, Chat, Learn, Daily, Profile. On a computer the menu adds Opportunities and Settings. On a phone, Opportunities opens from Home and Profile, and Settings from Profile. Old addresses still work.

## What is new

**Home: today's checklist**
- Lessons, daily missions and the daily question, grouped by campus. The server ticks these; nobody can tick them by hand.
- A member can add up to 10 tasks of their own (every day, weekdays or once). Only they see them, and they pay no XP.
- The steel emblem heats up with the share of the list that is done.

**Chat: one list**
- Every room of your campuses and your private messages, with the last message, time and unread count.
- Feed, Discover, Q&A and Members are tabs.

**Learn: your path**
- The course you are doing, as a line of lessons: done, next, still to come. The current module is open; the others open with a tap.
- A lesson is closed only when the course really opens it later, and it shows the date.
- Tabs: My path, Courses, Campuses, Ideas.

**Daily: one question a day**
- One question, one try. A right answer pays 10 XP (you can change it in Control Center, XP & badges).
- Questions come from your campus team first. When those run out, members review questions from quizzes they already passed. A quiz they have not passed is never used, so answers do not leak.
- "x% of members got this right" shows only from five real answers.
- Missions and challenges are on the same page.

**Profile: squads**
- Up to five members, by invitation. Each sees who learned today, answered the question and finished a mission, plus level and streak.
- One reminder a day per person, and not to someone who already learned.
- Blocked and restricted members cannot be invited. Own tasks are never shown.

**Control Center, Missions, Daily questions**
- Campus staff write questions for their own campus; administrators for everyone. After the first answer, the question and its answers are locked.

## Moved, not removed

- Campuses is a tab in Learn. Community is now Chat, and its feed is the Feed tab.
- Achievements, Leaderboard and Certificates are in Profile. Missions is on the Daily page.
- Home's top row no longer shows one opportunity; "Opportunities for you" lower on Home lists them all.

## Database (migration 034)

Six new tables, no change to existing ones: `gr_forge_tasks`, `gr_forge_task_marks`, `gr_forge_daily_questions`, `gr_forge_daily_answers`, `gr_forge_squads`, `gr_forge_squad_members`.
Rollback commands are at the top of `migrations/forge/034_today_squads.php`. Tested on a copy: after the rollback the database was identical to before.

## Tests

| Suite | Result |
| --- | --- |
| step5 (new) | 19 of 19 |
| roles, phase2, phase3, step2, step3, step4 | 115 of 115 |
| audit_flows, billing | 56 of 56 |
| audit_pages | 214 page loads, 0 problems |

The menu checks in phase2 and one Home check in step4 were changed on purpose, because the menu and Home changed.

## Good to know

- Without staff questions, a new member sees no daily question until they pass their first quiz. Ten or twenty questions per campus are a good start.
- There are no missions on the live site until staff create them, so Home lists the next lesson, the question and own tasks.

## Not part of this step (see Step 6)

- The campus quiz at sign-up.
- The landing page in the new order (without invented stories or member numbers).
