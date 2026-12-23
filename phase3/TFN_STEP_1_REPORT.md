# Step 1 report: staff access, navigation, campuses

Branch `claude/step-1-campuses`. Built and tested on the local copy, then deployed to theforgenetwork.net on 23 December 2026 with migrations 029 and 030 and the two draft courses.

## What changed for members

* **Navigation.** Computer: Home, Campuses, My Learning, Community, Opportunities, Achievements, Profile, and Settings at the bottom. Phone: Home, Campuses, Community, Work, Profile. On a phone, My Learning and Ideas are tabs on Campuses; Achievements, Missions, Leaderboard, Certificates, Settings, Tools and Radio open from Profile. Every old address still works.
* **Campuses.** "My campuses" with progress comes first, then "Explore campuses". A category filter appears only once open campuses use two or more categories.
* **Campus front page (Overview).** Continue learning in that campus, today's mission, the professor, the latest announcement, courses, and recent posts from its rooms. A block with no real content is left out.
* Ideas moved from its own menu item into My Learning. Address unchanged.

## What changed for staff

Numbers are from `TFN_TARGET_ARCHITECTURE.md`. A campus can now also name its professor.

| Finding | Before | Now |
|---|---|---|
| F1 | Staff screens refused campus staff, so a professor needed full admin rights to work | Professors and Campus Administrators see and edit only their own campus or courses |
| F2 | A captain could not moderate | Captains moderate the rooms and questions of their campus |
| F3 | An instructor could move a course into a campus they do not run | Refused: the destination campus is checked too |
| F4 | "Restricted" members could still post | They cannot post, upload (except a CV) or message anyone but support and staff, on Forge pages or through the chat API |
| F6 | Deleting a course or lesson erased progress and certificates | Refused once members have records on it; archive instead |

Role names shown: Campus Administrator, Professor, Campus Captain. The stored keys did not change, so existing roles keep working. A Campus Administrator can add or remove Professors and Captains in their campus only. Nobody can create an admin this way.

Also fixed on the way: campus staff could not upload covers or videos; naming someone as a course professor silently gave them a staff role; campus staff saw platform-wide numbers.

## Database

Migration `migrations/forge/030_campus_professor.php` adds two empty columns to `gr_forge_campuses`: `category` and `professor_user_id`. Nothing existing is changed.

Rollback, tested on a copy with the campus rows unchanged:

```sql
ALTER TABLE gr_forge_campuses DROP COLUMN professor_user_id, DROP COLUMN category;
```

Put the previous code back first, then run it. Any category or professor entered by then is lost.

## Tests

Run with `tests/e2e/all.sh`, which gives each suite its own copy of the site and database.

| Suite | Result |
|---|---|
| Staff roles, restricted members (new) | 23 of 23 |
| Navigation, home, page sweeps | 27 of 27 |
| Flagship course to certificate | 11 of 11 |
| Sign-up, learning, jobs, permissions flows | 21 of 21 |
| Card subscriptions, with a local stand-in for Stripe | 35 of 35 |
| Every screen, desktop and phone | 186 page loads, no problems |

Not tested: the live server, real Stripe, real email sending.

## Your part

* Choose a professor for AI & Automation: add them under Control Center → Campuses → Campus team, then pick them as Professor. Until then the block stays hidden.
* They should fill in the headline and bio in their profile, since the campus page shows both.

## Files

Core: `fns/forge/` permissions, helpers, lms, academy, channels, messages, gamification, api, api_admin, api_request_gate, ui; controllers campuses, control, dashboard, learn, forge_upload.
Screens: `layouts/forge/shell.php`; views campus, campuses, `_campus_overview` (new), `_section_tabs` (new), learn_hub, ideas, achievements, missions, leaderboard, certificates, profile, course, learn; control overview, `overview_team` (new), campus_form, campuses, courses, course_form, lesson_form, analytics, user.
Other: `forge.css`, `forge.js`, migration 030, tests, docs (ROLES, DESIGN, VENDOR_CHANGES, DEPLOYMENT).
