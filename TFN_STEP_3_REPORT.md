# Step 3: the professor's desk

Status: deployed to theforgenetwork.net on 24 December 2026 (commit 21192d2c, migration 032 applied, database snapshot taken first).
Branch: `claude/step-3-professor-desk`

## What is new

**For professors and campus administrators**
- The desk front page shows what is waiting longest, which members went quiet for 7 days, open questions and the next live session.
- Assignment reviews: tabs with counts, longest wait first, earlier attempts and feedback, one form with three decisions.
- Marking guide per assignment (what you look for, points, optional pass mark). Members see it before they start. The score adds up by itself. Under the pass mark, work cannot be approved.
- Students: progress, last activity and mentor for the courses you run. A page per student with courses, work, mentor and a Message button. Email addresses are not shown.
- Live sessions on an outside link (Zoom, Meet). Plan, move, cancel, add a recording, see who is coming and who opened the link.
- An alert when new work arrives. Unread alerts are updated, not repeated.

**For mentors (new role)**
- Review work in their campus and follow the members assigned to them. They cannot edit lessons, plan sessions, or see other students.

**For members**
- "How it is marked" on the assignment, then marks, score and feedback after the review.
- "Your mentor" and "Next live session" on the campus page, and a Live tab once a session exists. "I'm coming", one reminder within the hour before, and the meeting link from 15 minutes before the start.

**Also in this version**
- The lesson video is smaller, so the title, progress and buttons fit under it without scrolling.

## Rules checked by the server

- Nobody on a campus team reviews their own work. Platform administrators can.
- The first decision on a submission counts. A second one is refused.
- Asking for changes or not approving needs written feedback.
- Members never receive the meeting link in a page. It comes only when the session is open, and only for campus members.
- Who is told about new work: the member's mentor, else the professors, else the campus administrator and mentors, else platform administrators.

## Database (migration 032, only adds)

- `gr_forge_assignments`: `rubric`, `pass_score`
- `gr_forge_assignment_submissions`: `score`, `rubric_marks`
- New tables: `gr_forge_events`, `gr_forge_event_attendance`, `gr_forge_mentees`
- The undo commands are at the top of the migration file. They were run on a copy: lessons, assignments, submissions and enrolments were unchanged. Undoing removes guides, marks, sessions and mentor pairings.

The course import adds the marking guide to "Business problem analysis" once, only if nobody has saved that assignment's guide.

## Tests

| Suite | Result |
|---|---|
| step3 (new) | 17 of 17 |
| roles | 23 of 23 |
| step2 | 14 of 14 |
| phase2 | 27 of 27 |
| phase3 | 11 of 11 |
| audit_flows | 21 of 21 |
| billing | 35 of 35 |
| audit_pages | 186 page loads, 0 problems |

The smaller lesson video was added after this run and checked at four screen sizes.

Found and fixed while testing: a mentor could open the review form but the server refused the decision; a second click could send a form twice; a professor's own work was listed as waiting for them; the member picture was squashed on phones.

Changed on purpose in older tests: the label "Submitted" is now "Waiting for review", and approving the Module 1 assignment now needs marks.

## Not tested

- Real emails (no mail server on the test copy).
- A real Zoom or Meet link.
- Anything on the live site.

## Files

New: `migrations/forge/032_professor_desk.php`, `fns/forge/desk.php`, `fns/forge/api_desk.php`, views `_rubric`, `_campus_live`, `control/students`, `control/student`, `control/live`, `tests/e2e/step3.mjs`.
Changed: permissions, router, API, navigation, control/campus/learn controllers, reviews, team overview, campus, lesson and lesson form views, `forge.css`, `control.js`, `forge.js`, the course file and importer, role docs, tests.
