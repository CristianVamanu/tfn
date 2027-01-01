# main.js = the shared parts of the first trailer + this trailer's shots
import re
S='/tmp/claude-0/s/018426793369/scratchpad/'; L=open(S+'trl/main.js').read().split('\n')
i=[k for k,x in enumerate(L) if x.startswith('shot(0, 2.35')][0]; head='\n'.join(L[:i])
card=[x for x in L if x.startswith('const card = ')][0]+'\n'+[x for x in L if x.startswith('const wallBg = ')][0]
j=[k for k,x in enumerate(L) if x.startswith('const WD = ')][0]; e=[k for k,x in enumerate(L) if x.startswith('/* ---------- captions')][0]
tail='\n'.join(L[j:e]).replace('shot(32.15, 35.2','shot(39.25, 42.3').replace('shot(35.2, 41','shot(42.3, 48.1'); fin='\n'.join(L[e:])
tail=tail.replace("g.fillStyle = LIME; g.shadowColor = LIME; g.shadowBlur = 18; g.fillText('theforgenetwork.net', 800, 104);","g.fillStyle = '#d8ff7a'; g.shadowColor = '#000'; g.shadowBlur = 14; g.fillText('theforgenetwork.net', 800, 104);").replace('s.add(p, ring, e, k, w, u);',"const fine = plane(cvs(1900, 80, (g) => { g.font = '500 38px Instrument'; g.textAlign = 'center'; g.fillStyle = '#dfe6da'; g.fillText('This course teaches skills. It does not promise clients or income.', 950, 52); }), 7.4, .311); fine.position.y = -2.60; fine.renderOrder = 8; s.add(p, ring, e, k, w, u, fine);").replace('u.material.opacity = b;','u.material.opacity = b; u.material.color.setScalar(.85); fine.material.opacity = seg(t, 2.6, 3.0);'); assert tail.count('fine')>4 and '#d8ff7a' in tail
fin=re.sub(r"await Promise\.all\(\[\['helmet'.*?\)\)\)\);\n","await Promise.all([['hero', 'hero-background.jpg'], ...['w1','w2','w3','w4','w5','tb','ch'].map((k) => [k, k + '.jpg'])].map(([k, f]) => load(k, '/img/' + f)).concat([0, 12, 25, 38, 50, 62, 75, 88, 100].map((k) => load('h' + k, `/heat/f${String(k).padStart(3, '0')}.png`).then(() => { const x = T['h' + k]; x.wrapS = x.wrapT = THREE.MirroredRepeatWrapping; x.needsUpdate = true; })), Array.from({ length: 32 }, (_, i) => load('t' + (i + 1), `/clip/t/${String(i + 1).padStart(2, '0')}.jpg`))));\n",fin,flags=re.S)
assert "'t' + (i + 1)" in fin
fin=fin.replace("CAP = await (await fetch('/captions.json')).json(); BOX = await (await fetch('/img/boxes.json')).json();","CAP = await (await fetch('/captions.json')).json();")
fin=fin.replace("const l = t - s.a, D = s.b - s.a, q = clamp(l / D), r = s.b - t, u = post.uniforms; live.up(l * (s.sp || 1), q); const app = (t > 7.75 && t < 22.75) || (t > 29.75 && t < 32.15);","const l = t - s.a, D = s.b - s.a, q = clamp(l / D), r = s.b - t, u = post.uniforms; if (live.pre) await live.pre(l, q); live.up(l * (s.sp || 1), q); const app = !!s.app;")
fin=re.sub(r"tag\.style\.opacity = .*?;","tag.style.opacity = s.tag ? .75 : 0;",fin,count=1)
assert 's.tag' in fin and 'live.pre' in fin
open('main.js','w').write(head+'\n'+card+'\n'+open('shots.js').read()+'\n'+tail+'\n'+fin)
