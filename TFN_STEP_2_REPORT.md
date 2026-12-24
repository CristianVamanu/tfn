# Step 2 report: Forged Steel look, new landing, lesson details, file hand-ins

Branch `claude/step-2-forged-steel`. Built and tested on the local copy, then deployed to theforgenetwork.net on 24 December 2026 with migration 031 (commit a3a94f0a). The server run finished without errors and the pages answer; signed-in screens and cloud uploads on the live site still need a look by a person.

## What changes for members

* **New look** across the app, login and landing. Home shows the TFN emblem heating up with your real progress in the current module.
* **New landing.** Card board for campuses, how work is checked, tools and joining. A campus tile is lit only when that campus is published; the others are dark and say "Planned". No made-up numbers, faces or results.
* **Lessons** open with a short summary and what you can do afterwards, and show who teaches them, with a button to ask a question.
* **Assignments take files**: PDF, Office, images, video, audio, ZIP, text, JSON. Limit 100 MB with cloud storage, otherwise the server's upload limit. Text and links still work.

## What changes for staff

* The lesson form has Summary, Objectives and a third visibility, **Scheduled**, with a date in your own time zone. The lesson stays hidden and goes live at the first page view after that time.
* Assignment types: text, file or link; file required; text or link; link only.
* Reviewers get a button that opens the member's file.
* Module 1 of the AI Automation Freelancer course has summaries and objectives, written from its lesson text.

## Problems found and fixed

* A member could mark a hidden lesson complete by calling the site's API directly. Refused now, also for lessons in hidden modules.
* On phones, "Mark complete" did nothing on quiz and assignment lessons. It now goes to the quiz or the hand-in.

## Safety of member files

Only listed file types are accepted, checked by content. Files that could run in a browser or on the server are refused. Only files uploaded here can be attached, never an outside address. Each file gets an address with 24 random characters; anyone who is given that address can open the file, as with all uploads on the site. Limit: 30 files per member in 24 hours.

## Database

Migration `migrations/forge/031_lesson_details.php` adds three empty columns and one index to `gr_forge_lessons`: `summary`, `objectives`, `publish_on`. Existing lessons are not changed by it.

When the course file is imported, summaries and objectives are filled in only on lessons where nobody has saved any.

Rollback, tested on a copy with all 97 lessons unchanged:

```sql
ALTER TABLE gr_forge_lessons DROP INDEX idx_lesson_publish, DROP COLUMN publish_on, DROP COLUMN objectives, DROP COLUMN summary;
DELETE FROM gr_forge_settings WHERE setting_key = 'next_lesson_publish';
```

Put the previous code back first. Summaries, objectives and schedules entered by then are lost; scheduled lessons stay hidden.

## Tests

Run with `tests/e2e/all.sh`.

| Suite | Result |
|---|---|
| Lesson details, scheduling, file hand-ins (new) | 14 of 14 |
| Staff roles, restricted members | 23 of 23 |
| Navigation, home, page sweeps | 27 of 27 |
| Flagship course to certificate | 11 of 11 |
| Sign-up, learning, jobs, permissions flows | 21 of 21 |
| Card subscriptions, with a local stand-in for Stripe | 35 of 35 |
| Every screen, desktop and phone | 186 page loads, no problems |

One existing test was updated because the menu labels are no longer in capitals.

Not tested: the live server, uploads straight to cloud storage, real Stripe, real email.

## Not restyled

Creator Studio (admins only) keeps the old look. The inner screens of the vendor chat were not checked in the new look.

## Files

Look: `steel.css`, `landing_steel.css`, `chat_theme.css`, `forge.css`, two fonts, `assets/img/forge/steel/`.
Screens: `shell.php`, `landing.php`, `public_page.php`, `_public_data.php`, `_public_header.php`; views dashboard, learn, control lesson_form, course_form, reviews.
Code: `fns/forge/` lms, api, api_admin, api_studio, studio, landing, ui, router; controllers learn, control, dashboard, forge_upload; `pages/forge_api.php`; `bin/forge-import-course.php`; `forge.js`, `landing.js`.
Other: course.json, migration 031, tests, docs (LANDING, DESIGN).
