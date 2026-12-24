import fs from 'node:fs'; import { chromium } from '/home/user/grupo-chat-tfn/tests/e2e/node_modules/playwright/index.mjs';
const [w, n, a, b] = process.argv.slice(2).map(Number); fs.mkdirSync('fr', { recursive: true });
const br = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }); const p = await br.newPage({ viewport: { width: 1920, height: 1080 } });
p.on('pageerror', (e) => console.log('ERR', e.message)); await p.goto('http://127.0.0.1:8190/'); await p.waitForFunction(() => window.draw); await p.evaluate(() => window.READY);
let c = 0; for (let f = a; f < b; f++) { if ((f - a) % n !== w) continue; const o = `fr/${String(f).padStart(5, '0')}.jpg`; if (fs.existsSync(o)) continue; await p.evaluate((t) => window.draw(t), f / 30); await p.screenshot({ path: o + '.tmp', type: 'jpeg', quality: 96 }); fs.renameSync(o + '.tmp', o); c++; } console.log('done', w, c); await br.close();
