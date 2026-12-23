# The Forge Network: second audit and target architecture (Phase 0 of the restructure brief)

Date: 23 December 2026. Code: branch `claude/phase-3-flagship-course`, commit `fc05b3ce`. Nothing in this document has been built yet unless it says so.

This builds on `TFN_PRODUCT_AUDIT.md` (20 December), which still holds for the parts not repeated here. That audit tested the owner, administrators and ordinary members. This one also tests **campus staff** (manager, instructor, moderator), and that is where most of the new faults are.

**How it was checked**
- Read in the code: routes, permissions, API actions, database tables.
- Tested on the local copy: 57 scripted checks (all pass) plus a new staff-role probe (results in section 3).
- Not checked: the live server. Its content, members and settings cannot be seen from here.

---

## 1. The short version

**You do not need a rebuild.** Most of the brief exists: campuses, learning paths, courses, lessons with resume, quizzes, assignments with review and resubmission, certificates, XP, streaks, missions, leaderboards, campus chat, jobs, opportunities, Stripe membership and a Control Center.

**What is wrong is mainly this:**

1. **Campus staff cannot do their jobs.** The roles exist, but most staff screens refuse anyone who is not a full administrator.
2. **A campus is a folder of courses, not a school.** It has no named professor, no live sessions, no graduation of its own, and no daily rhythm.
3. **Progress stops at a certificate.** There is no portfolio, no verified skills, and approved work cannot be shown to an employer.
4. **The same thing is reachable by several names.** This is the "messy" feeling (section 5).

**Recommended first step:** fix staff access and finish the campus structure together (Step 1 in section 9). Professors, mentors and captains all depend on it.

---

## 2. Feature inventory

A = working. B = incomplete. C = works, poorly presented. D = duplicate or conflicting. E = missing. F = broken.

### Learning

| Feature | Class | Notes |
|---|---|---|
| Campuses: create, edit, publish, cover, icon, visibility, plan access | A | No category and no professor field |
| Learning paths | B | Work, but finishing a path does nothing: a 500 XP reward is defined and never awarded |
| Courses: levels, objectives, tools, prerequisites, draft/publish, "still releasing" | A | |
| Chapters and lessons: create, reorder, drip by days, free preview, staff preview | A | |
| Lesson description and lesson objectives | E | Only the course has objectives |
| Scheduled publication of a lesson | E | Only "opens N days after enrolment" |
| Video: several providers, resume, save every 10 seconds, auto-complete at 90% | A | See integrity fault F5 |
| Lesson screen in your reference layout | A | Built, tested, on the branch, **not deployed** |
| Resources, notes, lesson Q&A | A | |
| Quizzes | A | Multiple choice and true/false |
| Assignments and review | B | Text or link only; no rubric, no score, reviewer is not notified |
| File upload on an assignment | F | The admin form offers "file"; the member has no way to upload one |
| Certificates with a public check page | A | Per course only |
| Campus graduation | B | A badge appears when every published course is complete. No criteria, no approval, no certificate |

### People and community

| Feature | Class | Notes |
|---|---|---|
| Roles and server-side checks | F | Correct refusals, but staff are refused their own work (section 3) |
| Professor presentation | E | Only a "Campus staff" list in the Members tab |
| Mentors and mentees | E | |
| Campus chat rooms, announcements, wins, questions, resources | A | |
| Central community feed | A | |
| Private messages | D | Exists in GrupoChat and in TFN |
| Group discussion | D | GrupoChat groups and TFN campus rooms; members see only TFN's |
| Restrict a member | F | Saves a label; the member can still post |
| Reporting a chat message or person | E | Only jobs, listings and opportunities can be reported |
| Live sessions | E | |

### Engagement

| Feature | Class | Notes |
|---|---|---|
| XP with one reward per event | A | One table, one currency |
| Levels, streaks, achievements | A | |
| Missions | B | One-time only. No daily or weekly reset. Five count types |
| Leaderboards: weekly, monthly, all time, per campus | A | Calculated on the server |
| Challenges | E | |
| Verified skills, separate from XP | E | Skills on a profile are typed in by the member |

### Work

| Feature | Class | Notes |
|---|---|---|
| Opportunities and applications | A | Can require completed courses |
| Jobs, companies, applicant pipeline | A | |
| Portfolio | E | An unused database column exists |
| Business Exchange | A | Hidden from members at launch, by your earlier decision |

### Business and administration

| Feature | Class | Notes |
|---|---|---|
| Stripe membership: £19.99 founding (100 seats), standard price, portal, webhooks, reconciliation | B | Built and tested against a stand-in. Needs your Stripe test keys |
| Free trial | E | Stripe "trialing" is understood, but no trial can be offered |
| Control Center | C | Complete for administrators; not usable by campus staff |
| Learning analytics | A | |
| Revenue, retention and graduation reporting | E | |
| Audit log | A | |
| Email | B | Works once your mail server details are entered |
| Light mode | — | TFN screens are dark only. The old chat screens have one. Nothing to preserve |

---

## 3. Permission map (tested)

Each role was given for **one campus** and used against that campus.

| Action in their own campus | Manager | Instructor | Moderator |
|---|---|---|---|
| Open the Control Center | yes | yes | yes |
| Open the **campus list** | **refused** | refused | refused |
| Edit their campus (direct address) | yes | refused | refused |
| Open the **course list** | **refused** | **refused** | refused |
| Open "New course" | **refused** | **refused** | refused |
| Create a course (server action) | yes | yes | not tested |
| Edit a course (direct address) | yes | yes | refused |
| Open **assignment reviews** | **refused** | **refused** | refused |
| Open questions and ratings | **refused** | **refused** | **refused** |
| Post an announcement | yes | **refused** | not tested |
| Pin a chat message | not tested | **refused** | **refused** |
| Remove a chat message | not tested | not tested | **refused** |
| Create a campus mission | **refused** | not tested | not tested |
| Add a moderator to the campus | **refused** | not tested | not tested |

Bold = the role should be able to do this and cannot. Other campuses were correctly refused, with one exception (F3).

### Faults to fix

| # | Fault | Effect | Cause |
|---|---|---|---|
| F1 | Staff screens refuse campus-scoped staff | No professor can review work or reach their courses without being made a full administrator | Pages ask "do you have this permission everywhere?" instead of "anywhere?" |
| F2 | Campus moderators cannot moderate | A captain has no powers | The chat check ignores the campus |
| F3 | An instructor can move a course into a campus they do not run | Breaks the boundary between campuses | `course.save` checks the course, not the destination |
| F4 | "Restricted" members can still post | Moderation has no teeth | The label is stored and never read |
| F5 | Video progress is trusted from the browser | One forged request completed a 10-minute lesson in under a second and earned XP | No comparison with real time passed |
| F6 | Deleting a course deletes its enrolments, progress and **certificates** | A graduate's proof can vanish. Deleting a lesson also deletes progress on it | Hard delete; should archive once anyone has enrolled |
| F7 | File assignments cannot be completed with a file | Members are stuck | Upload was never connected |
| F8 | Reviewers are not told about new submissions | Work waits unseen | No notification is sent |

F5 cannot produce a certificate on a course that also requires quizzes and approved assignments (the flagship course does). It can on a course set to "lessons only", and it affects XP and leaderboards.

---

## 4. Database relationship map

TFN tables use `gr_forge_`. There are no database-level foreign keys; links are kept by the code.

```
site_users (GrupoChat)
 ├─ subscriptions ─ billing_customers ─ stripe_events        membership
 ├─ site_users_membership (GrupoChat)                        access by plan
 ├─ user_roles (role + campus or course)                     staff
 ├─ campus_members ── campuses                               joining a campus
 ├─ enrollments ───── courses ─ campuses                     progress %, certificate code
 ├─ lesson_progress ─ lessons ─ modules ─ courses            position, watched %, status
 ├─ quiz_attempts ─── quizzes ─ lessons
 ├─ assignment_submissions ─ assignments ─ lessons           a new row for each attempt
 ├─ xp_ledger / user_stats / learning_days                   XP, level, streak
 ├─ user_missions ─ missions     user_achievements ─ achievements
 ├─ channel_messages ─ channels ─ campuses
 ├─ lesson_threads ─ thread_replies                          lesson Q&A
 ├─ profiles
 └─ opportunity_applications ─ opportunities     candidates ─ jobs ─ companies

learning_paths ─ path_courses ─ courses
```

Your target chain is covered up to **Submission**. Missing links: graded assessment, campus graduation, portfolio, and the link from portfolio to application.

The indexes match the main lookups. The curriculum loads with three queries however long the course is, so there is no N+1 problem there.

---

## 5. Why it feels messy

1. **Learning has four doors.** `/learn/`, `/courses/`, `/campuses/` and `/dashboard/` each list courses. Campus is one tab among four, although it should be the front door.
2. **Names do not agree.** "Community", "My Community", "Groups" and "Channels" are one area. "Opportunities", "Work", "Jobs" and "Explore" are another.
3. **The account menu is a second navigation.** It has about ten member links. Achievements, Certificates and Settings are not in the main navigation at all.
4. **Two "profile" links** open different pages: "My Profile" and "Profile & progress".
5. **A "Chat & Tools" page** still exposes the old script's structure.
6. **Achievements, missions and leaderboards** are three separate pages with no shared home.
7. **A campus opens on a course list.** It does not say who teaches, what to do today, or how to graduate.

---

## 6. Design audit

- **Consistent:** one stylesheet, one colour set, one type system, shared intro, tab and empty-state components. The login and landing pages match.
- **Not consistent:** the old GrupoChat chat screens keep their own look.
- **Out of date:** `docs/DESIGN.md` still lists the old navy colours beside the current ones.
- **Large files:** `forge.css` is about 1,800 lines with layers of overrides. A tablet bug found today came from one rule overriding another. Tidy it page by page, not in one go.
- **Colour:** the brief says emerald. TFN's brand is lime `#B7FF00` with cut corners, and you asked earlier for everything to match it. **I will keep lime for actions and use green only for "completed"**, as on the new lesson screen.

---

## 7. Target architecture

### Navigation

| Place | Desktop rail | Phone bar |
|---|---|---|
| Home (today, next lesson, missions) | yes | yes |
| Campuses (mine first, then explore) | yes | yes |
| My Learning (courses in progress, certificates) | yes | inside Campuses |
| Community | yes | yes |
| Opportunities | yes | yes |
| Achievements (missions, badges, leaderboards) | yes | inside Profile |
| Profile | yes | yes |
| Settings | bottom of rail | inside Profile |

- **Ideas** moves into My Learning. It stays reachable at the same address.
- The account menu shrinks to: profile, membership, settings, staff links, log out.
- Every old address keeps working.

### Inside a campus

```
Campus
 ├─ Overview      professor, continue learning, today's mission, next live session, latest announcement
 ├─ Curriculum    learning paths → courses → chapters → lessons
 ├─ Community     existing campus rooms
 ├─ Live          sessions with a date and a meeting link
 ├─ Leaderboard   existing, per campus
 └─ Graduation    the requirements and what this member still needs
```

### Roles: extend the current system, no second one

| Brief | Today | Change |
|---|---|---|
| Super Admin, Admin | same | none |
| Campus Administrator | Campus Manager | Rename. May appoint professors, mentors and captains for their own campus only |
| Professor | Instructor | Rename. Add announcements, live sessions and student progress for their campus |
| Mentor | — | New: review submissions, see assigned mentees. Cannot edit lessons |
| Campus Captain | Moderator | Rename. Moderate rooms, welcome members, escalate. Campus only |
| Member | same | none |

The internal names stay, so existing role records keep working. The owner's approval rule for administrators is untouched.

### Reuse, improve, build

| Reuse as is | Improve | Build |
|---|---|---|
| Login, sessions, chat rooms, Stripe, XP ledger, levels, streaks, achievements, leaderboards, quizzes, certificates, jobs, opportunities, uploads, audit log | Staff permissions, campus page, navigation, missions, assignments and review, reporting | Live sessions, mentor assignment, rubrics, campus graduation, verified skills, portfolio |

### Rules that keep it honest

- **XP is activity. A verified skill is proof.** A skill is marked verified only by an approved project or graduation, never by watching.
- **Graduation needs work that a person approved.** Paying never counts.
- **No invented people.** A campus with no professor shows no professor. A campus with no content stays hidden or says "Coming soon".

---

## 8. Database changes proposed

All of these add to the database; none removes data. Each ships as a numbered migration with a database snapshot taken first.

| Step | Change | Undo |
|---|---|---|
| 1 | `campuses`: category, professor | Drop the columns |
| 2 | `lessons`: summary, objectives, publish date | Drop the columns |
| 3 | `assignments`: rubric, pass score. `assignment_submissions`: score, rubric marks. New `events`, `event_attendance`, `mentees` | Drop the new columns and tables |
| 4 | `missions`: period (once, daily, weekly), new types. `user_missions`: period key | See below |
| 5 | New `campus_graduations`, `verified_skills`, `portfolio_items`. `opportunity_applications`: attached portfolio items | Drop the new tables and column |

**One change needs care:** step 4 replaces the "one record per member per mission" rule with "one per member per mission per period". Existing records are kept as "once". After daily missions have run, undoing it means removing the repeat records first.

**No change** to GrupoChat tables, login or payments in any step.

---

## 9. Implementation sequence

Your brief's phases, adjusted for what already exists.

| Step | Brief phase | Contents | Already done |
|---|---|---|---|
| **1** | 1 and part of 3 | Fix F1 to F4 and F6. New navigation. Campus overview with professor. My Campuses and Explore. Role names | Dashboard, campus and course relationships |
| **2** | 2 | Lesson summary and objectives, instructor card, scheduled publishing, file uploads (F7) | Lesson screen, curriculum panel, resume, phone layout |
| **3** | 3 | Professor desk (reviews, questions, students). Mentors and mentees. Rubrics. Live sessions. Reviewer alerts (F8) | Assignment flow, announcements |
| **4** | 4 | Daily and weekly missions. Challenges. Video-time check (F5). Path reward. One Achievements area | XP, streaks, badges, leaderboards |
| **5** | 5 | Campus graduation. Verified skills. Portfolio with a public page. Apply with portfolio | Certificates, listings, applications |
| **6** | 6 | Full test of every item in your list, on phone and desktop, then the live checks | 57 checks, billing suite |

After each step I report the changed files, the database changes, the test results and anything still open. Nothing goes live without your approval.

**What I cannot do for you:** supply real professors, host live sessions, enter Stripe and mail details, or confirm how the live site behaves for a new sign-up.

---

## 10. Risks

| Risk | Handling |
|---|---|
| Opening staff screens exposes another campus's data | Every list is filtered by campus on the server; the role probe becomes a permanent test |
| Members lose bookmarks when navigation changes | Old addresses redirect |
| Too much structure for the content that exists | Only AI & Automation is live at launch; the others wait for content |
| Payments are untested against real Stripe | Test-mode run before the paywall is switched on |
| Phase 3 is not deployed, so the branch drifts from the live site | Deploy it before or together with Step 1 |

---

## 11. Decisions already assumed

Say so if you want any of these changed. Otherwise I continue with them.

1. **One live campus at launch:** AI & Automation. Others are created when they have content.
2. **AI Video Editor** stays in AI & Automation for now and moves to Content & Media when that campus opens. Moving it keeps member progress.
3. **Lime stays** the brand colour.
4. **£19.99 founding and £29.99 standard** stay as settings, not fixed in the code.
5. **Live sessions use an outside meeting link** (Zoom, Meet). No streaming is built in.
6. **No escrow, payment custody or disputes** in Opportunities.
