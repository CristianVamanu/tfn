# Step 6: campus quiz and new landing page

Status: live since 26 December 2026 (commit f0dfcba9, no migration, database snapshot saved first).
Branch: `claude/step-6-quiz-landing`

## The campus quiz (`/welcome/quiz/`)

- Four questions: what you want first, what you like doing, your level, your time per day. No account needed.
- The steel emblem gets hotter with every answer.
- The result shows the campus, why it fits, the first course, its number of lessons and how long it takes at that pace.
- If a planned campus fits better, the page says it is not open yet and offers the closest open one.
- After sign-up, a new member lands on their result. One button joins the campus and opens the first lesson.
- Members with no campus see the quiz on Home and on the Campuses page. Staff do not.
- When the membership wall is on, the button goes to the membership page. Nothing is joined before that.

**Control Center, Settings, Campus quiz:** switch it on or off, set the topic of a campus, see how many people fit each topic. That last number shows which campus to open next.

## The landing page, new order

1. Hero, with "Find my campus"
2. The five app screens, from the real app
3. Community
4. Campuses and how the work is checked
5. Your first ten minutes
6. Learn, build, prove, earn
7. Price
8. Questions and install

The pictures use sample people, and the page says so. There are no member numbers, reviews or income claims. The space between sections is smaller than before.

## Changes for privacy and data

- One cookie with the four answers, kept for 30 days and removed after joining.
- Only a total per topic is stored. No names.
- **No database change.** To go back, deploy the previous commit. To hide only the quiz, use the switch.

## Tests

| Suite | Result |
| --- | --- |
| step6 (new) | 15 of 15 |
| roles | 24 of 24 |
| phase2 | 27 of 27 |
| phase3 | 11 of 11 |
| step2 | 14 of 14 |
| step3 | 17 of 17 |
| step4 | 22 of 22 |
| step5 | 19 of 19 |
| audit_flows | 21 of 21 |
| billing | 35 of 35 |
| audit_pages | 222 page loads, 0 problems |

One check in phase2 was changed on purpose: a new member's Home now offers the quiz first.

## Fixed on the way

- `docs/DEVELOPMENT.md` gave two wrong values for a local copy (the "About me" field type and the name of the member role). They made sign-up fail locally. Both are corrected.
- `forge_default_member_role_id()` looked for the wrong role name and always used role 3 instead. It now finds the role by its real name.

## Good to know

- **The live site has one open campus.** Until more are open, the button says "Plan my start", and people who fit another topic are told that campus is planned.
- **The AI Automation course is still a draft on the live site.** Until it is published, the result says the first course is being prepared and there is no first lesson to open.
- The admin lock trigger has the same wrong role name. It still blocks unapproved administrators; a blocked account becomes "unverified" instead of "member". It was left alone because it protects admin access.
- Sign-up was tested without the phone number helper, which loads from the internet. One real sign-up on the live site is still needed.
- There is no trailer on the landing yet. Add a link in Control Center, Settings, Landing page.
