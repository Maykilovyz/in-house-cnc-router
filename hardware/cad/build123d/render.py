"""Gera as imagens com o Blender: blender -b -t 6 -P render.py -- saida/cnc.glb ."""
import sys
from math import radians
import bpy
from mathutils import Vector

glb, destino = sys.argv[sys.argv.index("--") + 1:][:2]
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=glb)
c = bpy.context.scene
pts = [o.matrix_world @ Vector(v) for o in c.objects if o.type == "MESH" for v in o.bound_box]
print("LIMITES", [round(min(p[i] for p in pts), 3) for i in range(3)], [round(max(p[i] for p in pts), 3) for i in range(3)])
c.render.engine = "CYCLES"
c.cycles.samples = 32
c.cycles.use_denoising = True
c.view_settings.view_transform = "Standard"
c.world = bpy.data.worlds.new("m")
c.world.use_nodes = True
fundo = next(n for n in c.world.node_tree.nodes if n.type == "BACKGROUND")
fundo.inputs[0].default_value = (.93, .95, .97, 1)
fundo.inputs[1].default_value = .75
sol = bpy.data.objects.new("sol", bpy.data.lights.new("sol", "SUN"))
sol.data.energy, sol.data.angle = 2.2, .2
sol.rotation_euler = (radians(40), radians(-20), radians(-30))
c.collection.objects.link(sol)
cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam"))
cam.data.type = "ORTHO"
cam.data.clip_end = 100
c.collection.objects.link(cam)
c.camera = cam
vistas = {"vista-3d": ((1.1, 3.05, .45), (-.75, -1, .75), 6.6, (1600, 1000)),
          "vista-portico": ((1.1, 2.5, 1.0), (.45, -1, .45), 2.9, (1600, 900)),
          "vista-carro": ((1.12, 2.45, 1.05), (.75, -1, .4), 1.0, (1400, 1100)),
          "vista-transmissao-y": ((0, 2.65, .8), (-1, .5, .25), .75, (1400, 1000))}
for nome, (alvo, direcao, escala, tam) in vistas.items():
    d = Vector(direcao).normalized()
    cam.location = Vector(alvo) + d * 12
    cam.rotation_euler = (-d).to_track_quat("-Z", "Y").to_euler()
    cam.data.ortho_scale = escala
    c.render.resolution_x, c.render.resolution_y = tam
    c.render.filepath = f"{destino}/{nome}.png"
    bpy.ops.render.render(write_still=True)
