# Step 8: the landing page, matched to realworldapp.com

Status: live on theforgenetwork.net since 31 December 2026 (commit ff858203, deploy run 53042816457).

## What changed
- Same sections, order, proportions and finish as the reference: striped hero with a large framed picture, grey glass pills, running strip,
  phone and info card with five segments, wide centred carousel, two columns of campus cards, "What is next" panel with three phone rows,
  "What you get access to", full-colour banner with three phones, glass questions, large panel, grey footer with disclaimer.
- Kept ours: logo, lime, words, pictures. The hero picture is a new render (`climb.webp`, scene in `tools/art/landing_scene.py`).
- The quiz, rankings and other public pages take the same colours and typeface (DM Sans, open licence, self-hosted). The signed-in app is unchanged.

## Where it differs from the reference, on purpose
- **Student videos.** New setting: Control Center, Settings, Landing page, Member stories. Until real ones are added the carousel shows real
  recent activity, or what members can do. Nothing is invented.
- **Price.** The banner shows a price only when a plan or the Stripe subscription exists.
- **Newsletter.** There is no mailing list, so that panel installs the app.
- **Lessons.** Until a course is published the page says "Your First Step Is Minutes Away" and points to the campus rooms.

## Removed
- The "From first lesson to first client" section (learn, build, prove, earn). The reference has no such section.

## Files
- New: `assets/css/forge/fonts/dm-sans-latin-opsz-normal.woff2`, `assets/img/forge/game/climb.webp`, `climb-p.webp`, `assets/img/forge/screens/lesson.webp`, `quiz.webp`
- Changed: `layouts/forge/` landing, quiz, public_page, `_public_data`, `_public_header`, `_public_footer`, `views/control/settings.php`;
  `fns/forge/landing.php`; `assets/css/forge/landing_game.css`; `assets/js/forge/landing.js`; `tests/e2e/step6.mjs`; `docs/LANDING.md`; `tools/art/landing_scene.py`

Database changes: none (stories are saved in the existing `landing_copy` setting). To go back: revert this commit.

## Tests
roles 24, phase2 27, phase3 11, step2 14, step3 17, step4 22, step5 19, audit_flows 21, billing 35: all pass. audit_pages: 222 page loads, 0 problems.
step6 (quiz and landing) 17: all pass (new test: member stories; run again after the last fix).
Nothing is wider than the screen at 320, 390, 820, 1200 and 1440 px. Not checked: a real iPhone or Safari.
