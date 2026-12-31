# Step 9: the inside of the app in the new look

Status: built and tested locally. Live since 31 December 2026 (deploy of commit e803672b finished without errors, all page checks answered).

## What members see

| In your reference | In TFN |
| --- | --- |
| Top bar: logo, search, Monthly menu, settings, bell, avatar | Same places. Messages has its own button too |
| Menu in groups: General, More, Course study, Show more | General, More, Course study with the member's own courses |
| Upgrade to Pro button | "Continue learning" or "Find a course". It turns into the membership button once payments are switched on |
| Greeting | "Hi, (name)! What do you want to do?" with level and XP |
| Students card with striped bar | Your lessons: finished, in progress, still to do |
| Glowing picture card | Today's list with the TFN emblem, which lights up as the list gets done |
| Calendar with Create Activity | Works: own activities, live sessions, project deadlines |
| Four figure cards with View all and expand | Lessons, Quizzes, XP, Attendance. Expand shows every day |
| Weekly Engagement grid | Lessons, quizzes, tasks, projects and community, per day |
| List Todo | To-do list page |
| AI Assistants | **Left out.** It needs a paid AI service and a key |

Every figure is counted from the member's own records. A new member sees zeros and what to do next.

The look is on every signed-in page, on the Control Center and on Creator Studio. The accent colour (lime or violet) is a setting in Control Center, Settings, App colour. The sign-in page and the landing keep their look; only the app pictures on the landing were renewed.

## Not copied

The Sapphire name, logo and artwork. The emblem and its picture are TFN's own.

## Database

One new table, `gr_forge_activities` (migration `035_activities.php`): a member's own calendar entries. Nothing existing is changed, so the previous version of the site keeps working with it.

Rollback: go back to the previous version of the code, then `DROP TABLE gr_forge_activities;`. That deletes the activities members created, nothing else.

## Changed files

- New: `fns/forge/insights.php`, `migrations/forge/035_activities.php`, `assets/css/forge/app.css`, `assets/css/forge/studio_app.css`, `assets/js/forge/dash.js`, the emblem pictures `assets/img/forge/steel/stage-*.webp`, and the views `_calendar`, `_figures`, `_engagement`, `_progress_card`, `progress`, `todo`
- Changed: `layouts/forge/shell.php`, Home, Control Center settings, Creator Studio's frame, `api_today.php`, `api_admin.php`, `api.php`, the shared style files, and the app pictures on the landing
- Removed: `assets/css/forge/game.css` (the green look)

## Tests

All 12 test groups pass, including roles, payments and lessons: 221 checks passed, 0 failed. A separate check opened 222 page views as every kind of user, on desktop and phone. It found one admin page 2 px too wide on phones; that is fixed and the check now finds nothing. The new group (`tests/e2e/step9.mjs`) compares every figure with the database, checks that members cannot see or change each other's activities, and checks phones (320 and 390 px), tablet and small laptop.

Not tested: a real iPhone, and the live server.
