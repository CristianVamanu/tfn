# Step 7: the game look and the new landing page

Status: live on theforgenetwork.net since 27 December 2026 (commit af392a9e, deploy run 52095036879). The deploy check got HTTP 200 for the
landing page and every page it opens; it does not open the quiz.

## What changed for visitors
- The landing page follows the order and layout of realworldapp.com: menu button, centred logo, centred hero with one big button and a
  large picture, a running strip, the app screens as cards, activity, two columns of campus cards, "Your first ten minutes", questions.
- Lime stays the brand colour. Grey steel is replaced by deep green, glossy buttons, hexagon tiles and one colour per campus.
- Eleven pictures rendered for this page (`assets/img/forge/game/`, 240 KB together, scene in `tools/art/landing_scene.py`).
- Nothing of their logo, artwork, wording, member numbers or student stories is used. Where they show student videos, we show real
  activity, or how points are earned when there is none.
- Quiz, rankings, other public pages and the login page have the same colours.

## What changed for members
- The signed-in app has the same look through one new file, `assets/css/forge/game.css`. Layout and functions are as before.
- To go back: remove that one line in `layouts/forge/shell.php`.

## Files
- New: `assets/css/forge/landing_game.css`, `assets/css/forge/game.css`, `assets/img/forge/game/`, `tools/art/landing_scene.py`
- Changed: `layouts/forge/` landing, quiz, public_page, shell, `_public_data`, `_public_header`, `_public_footer`; `assets/js/forge/landing.js`;
  `assets/css/forge/chat_theme.css` (login and chat colours); `assets/img/forge/screens/` (new screenshots, sample people);
  `tests/e2e/step6.mjs`; `docs/LANDING.md`

Database changes: none. New dependencies on the site: none.

## Tests
All suites pass on local copies: roles 24, phase2 27, phase3 11, step2 14, step3 17, step4 22, step5 19, step6 16, audit_flows 21, billing 35;
audit_pages 222 page loads, 0 problems. The landing suite got one new test (menu, screen cards, page without JavaScript) and was run
again after the last style change. Nothing is wider than the screen at 390, 320 and 820 px.

## Not verified
- The live site cannot be reached from the build machine, so nothing was checked on a real phone or in Safari.
- The old chat screens and the Creator Studio were not looked at one by one. The Studio keeps its own colours.
