import os; exec(open(os.path.join(os.path.dirname(__file__), 'common.py')).read())
phone = False; FILL = 0.40; frames = [int(x) for x in argv[5].split(',')]
world((0.012, 0.014, 0.012), 1.0)
S = 4.0 / 64
def extr(pts, depth, bevel):
    c = bpy.data.curves.new('e', 'CURVE'); c.dimensions = '2D'; c.fill_mode = 'BOTH'; c.extrude = depth; c.bevel_depth = bevel; c.bevel_resolution = 4
    s = c.splines.new('POLY'); s.points.add(len(pts) - 1); s.use_cyclic_u = True
    for p, (x, y) in zip(s.points, pts): p.co = ((x - 32) * S, (55 - y) * S, 0, 1)
    o = bpy.data.objects.new('e', c); sc.collection.objects.link(o); o.rotation_euler = (math.pi / 2, 0, 0); return o
n = N('steel'); g = n.n('NewGeometry'); sep = n.n('SeparateXYZ'); n.l(g.outputs['Position'], sep.inputs[0])
tc = n.n('TexCoord')
big = n.n('TexNoise', i_Scale=1.6, i_Detail=8.0, i_Roughness=0.62); n.l(g.outputs['Position'], big.inputs['Vector'])
ham = n.n('TexVoronoi', i_Scale=3.4, feature='SMOOTH_F1'); n.l(g.outputs['Position'], ham.inputs['Vector'])
fine = n.n('TexNoise', i_Scale=28.0, i_Detail=8.0, i_Roughness=0.7); n.l(g.outputs['Position'], fine.inputs['Vector'])
# heat: hot at the foot, wandering edge
wob = n.n('Math', operation='MULTIPLY_ADD'); n.l(big.outputs[0], wob.inputs[0]); wob.inputs[1].default_value = 1.5; wob.inputs[2].default_value = -0.75
ht = n.n('Math', operation='ADD'); n.l(sep.outputs[2], ht.inputs[0]); n.l(wob.outputs[0], ht.inputs[1])
heat = n.n('MapRange', i_1=3.12 * FILL + 0.45, i_2=3.12 * FILL - 0.75); n.l(ht.outputs[0], heat.inputs[0])
ramp = n.n('ValToRGB'); cr = ramp.color_ramp; cr.elements[0].position = 0; cr.elements[0].color = (0, 0, 0, 1); cr.elements[1].position = 1; cr.elements[1].color = (0.50, 1, 0.02, 1)
e = cr.elements.new(0.25); e.color = (0.015, 0.05, 0, 1); e = cr.elements.new(0.6); e.color = (0.16, 0.5, 0, 1)
n.l(heat.outputs[0], ramp.inputs[0])
crk = n.n('TexVoronoi', i_Scale=3.2, feature='DISTANCE_TO_EDGE'); vm = n.n('MixRGB', i_0=0.16); n.l(g.outputs['Position'], vm.inputs[1]); n.l(big.outputs[1], vm.inputs[2]); n.l(vm.outputs[0], crk.inputs['Vector'])
cl = n.n('MapRange', i_1=0.0, i_2=0.045, i_3=1.0, i_4=0.42); n.l(crk.outputs[0], cl.inputs[0])
es = n.n('Math', operation='MULTIPLY'); n.l(cl.outputs[0], es.inputs[0]); es.inputs[1].default_value = 1.05
p = n.n('BsdfPrincipled'); p.inputs['Metallic'].default_value = 1.0
col = n.n('MixRGB'); n.l(fine.outputs[0], col.inputs[0]); col.inputs[1].default_value = (0.10, 0.108, 0.104, 1); col.inputs[2].default_value = (0.30, 0.32, 0.31, 1); n.l(col.outputs[0], p.inputs['Base Color'])
ro = n.n('MapRange', i_1=0.3, i_2=0.75, i_3=0.2, i_4=0.48); n.l(fine.outputs[0], ro.inputs[0]); n.l(ro.outputs[0], p.inputs['Roughness'])
b1 = n.n('Bump', i_Strength=0.3, i_Distance=0.05); n.l(ham.outputs[0], b1.inputs['Height'])
b2 = n.n('Bump', i_Strength=0.22, i_Distance=0.02); n.l(fine.outputs[0], b2.inputs['Height']); n.l(b1.outputs[0], b2.inputs['Normal']); n.l(b2.outputs[0], p.inputs['Normal'])
n.l(ramp.outputs[0], p.inputs['Emission Color']); n.l(es.outputs[0], p.inputs['Emission Strength']); n.l(p.outputs[0], n.out.inputs[0])
a = extr([(32, 5), (58, 55), (45.5, 55), (32, 29.5), (18.5, 55), (6, 55)], 0.42, 0.055); a.data.materials.append(n.m)
i = extr([(24.5, 55), (32, 41.5), (39.5, 55)], 0.24, 0.045); i.data.materials.append(n.m)
# anvil floor: worn dark steel
f = N('floor'); fg = f.n('NewGeometry'); nn = f.n('TexNoise', i_Scale=0.9, i_Detail=10.0, i_Roughness=0.68); f.l(fg.outputs['Position'], nn.inputs['Vector'])
hv = f.n('TexVoronoi', i_Scale=2.4, feature='SMOOTH_F1'); f.l(fg.outputs['Position'], hv.inputs['Vector'])
fp = f.n('BsdfPrincipled', i_Metallic=1.0); fp.inputs['Base Color'].default_value = (0.13, 0.135, 0.13, 1)
fr = f.n('MapRange', i_1=0.35, i_2=0.7, i_3=0.16, i_4=0.5); f.l(nn.outputs[0], fr.inputs[0]); f.l(fr.outputs[0], fp.inputs['Roughness'])
fb = f.n('Bump', i_Strength=0.35, i_Distance=0.05); f.l(hv.outputs[0], fb.inputs['Height']); f.l(fb.outputs[0], fp.inputs['Normal']); f.l(fp.outputs[0], f.out.inputs[0])
mesh('floor', [(-40, -20, 0), (40, -20, 0), (40, 40, 0), (-40, 40, 0)], [(0, 1, 2, 3)], f.m)
# sparks
random.seed(7); SP = []; sp = emit('spark', (0.5, 1, 0.02, 1), 1.6)
for k in range(0):
    ang = random.uniform(0.15, math.pi - 0.15); d = random.expovariate(0.55) + 0.5
    x = math.cos(ang) * d * 1.5; z = math.sin(ang) * d * 0.95 + 0.1; y = random.uniform(-1.8, 1.0); r = random.uniform(0.003, 0.010)
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=r, location=(x, y, z)); o = bpy.context.object
    o.scale = (1, 1, random.uniform(1, 7)); o.rotation_euler = (0, math.atan2(x, z + 1.2), 0); o.data.materials.append(sp); SP.append(o)
area((-6, -5, 6.5), (0, 0, 1.6), 2.2, 620, (0.93, 1, 0.95), 7)
area((6.5, 1.5, 4), (0, 0, 1.6), 1.0, 900, (0.9, 1, 0.92), 6)
area((0, 6, 7), (0, 0, 2.4), 9, 900, (0.8, 0.95, 0.8), 1.4)
area((-4, -14, 7), (0, 0, 1.6), 9, 420, (0.86, 0.95, 0.9), 5)
area((0, 9, -.5), (0, 14, 3), 14, 700, (0.35, 0.8, 0.12), 2)
w = N('wall'); wp = w.n('BsdfPrincipled', i_Roughness=.7); wp.inputs['Base Color'].default_value = (.022, .028, .022, 1); w.l(wp.outputs[0], w.out.inputs[0]); mesh('wall', [(-40, 16, -1), (40, 16, -1), (40, 16, 30), (-40, 16, 30)], [(0, 1, 2, 3)], w.m)
p0 = bpy.data.lights.new('hot', 'POINT'); p0.energy = 60; p0.color = (.5, 1, .05); p0.shadow_soft_size = .6; q0 = bpy.data.objects.new('hot', p0); q0.location = (0, -1.4, .5); sc.collection.objects.link(q0)
if phone: cam((-1.3, -9.6, 1.35), (0, 0, 2.25), 46, (0, 0.10), 3.2, 9.4)
else: cam((-1.5, -10.4, 1.15), (0, 0, 1.75), 46, (0, -0.045), 4.0, 10.3)

sc.render.use_persistent_data = True
for f in frames:
    q = f / 100; F = -0.15 + 1.4 * q
    heat.inputs[1].default_value = 3.12 * F + 0.45; heat.inputs[2].default_value = 3.12 * F - 0.75
    p0.energy = 4 + 140 * q
    for k, o in enumerate(SP): o.hide_render = k >= (0 if f == 0 else 50 + 370 * q)
    sc.render.filepath = f'{OUT}/f{f:03d}.png'; bpy.ops.render.render(write_still=True)
