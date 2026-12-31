"""Rebuild the editable file with bpy 4.5 or Blender in background mode.

    python src/blender_scene.py
    blender -b --python-exit-code 1 -P src/blender_scene.py
    python src/blender_scene.py -- --input work/base.glb --output work/check.blend
"""
import argparse
import json
import math
from pathlib import Path
import re
import struct
import sys

import bpy
from mathutils import Vector

PROJECT = Path(__file__).resolve().parents[1]


def arguments():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--input', type=Path, default=PROJECT / 'stjz.glb')
    cli.add_argument('--output', type=Path, default=PROJECT / 'stjz.blend')
    # A Blender invocation has Blender's own arguments before the separator.
    argv = sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else (
        sys.argv[1:] if bpy.app.binary_path == '' else [])
    args = cli.parse_args(argv)
    args.input, args.output = args.input.resolve(), args.output.resolve()
    if args.output.suffix.lower() != '.blend' or args.input == args.output:
        cli.error('Use a .blend output file distinct from the GLB input')
    return args


def read_views():
    js = (PROJECT / 'src' / 'renderer.js').read_text(encoding='utf-8')
    # Match numeric scene() literals only. No JS evaluation required in Blender.
    rows = re.findall(r"scene\(\s*'([^']+)'\s*,\s*([-+.,\deE\s]+)\)", js)
    presets = []
    for name, params in rows:
        fields = [float(v) for v in params.split(',')]
        if len(fields) != 8 or not all(map(math.isfinite, fields)):
            raise ValueError(f'Invalid camera for {name}')
        presets.append((name, *fields))
    if (len(presets) != js.count("scene('") or
            [p[1] for p in presets[39:46]] != [40, 41, 42, -6, -7, 19, -8]):
        raise ValueError('Incomplete camera presets. Check the scene declarations.')
    return presets


def load_meshes(path):
    with path.open('rb') as source:
        header = struct.unpack('<4sIII4s', source.read(20))
        assert header[:2] == (b'glTF', 2) and header[-1] == b'JSON'
        data = json.loads(source.read(header[3]))
    # Compare imported geometry to the actual asset, including custom edits.
    expected = [mesh['name'] for mesh in data['meshes']]
    triangles = sum(data['accessors'][p.get('indices', p['attributes']['POSITION'])]['count']//3
                    for mesh in data['meshes'] for p in mesh['primitives'])
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=str(path), merge_vertices=False)
    sc = bpy.context.scene
    meshes = [obj for obj in sc.objects if obj.type == 'MESH']
    count = sum(len(obj.data.polygons) for obj in meshes)
    assert len(meshes) == len(expected) and count == triangles, (len(meshes), count)
    assert all(obj.data.color_attributes and obj.data.materials for obj in meshes)
    assert sorted(obj.name for obj in meshes) == sorted(expected)
    print('Campus GLB meshes', len(meshes), 'faces', count)
    groups = {}
    for title in ['Architecture', 'Grounds', 'Distant landscape', 'Interiors']:
        groups[title] = bpy.data.collections.new(title)
        sc.collection.children.link(groups[title])
    bpy.ops.object.select_all(action='DESELECT')
    for obj in meshes:
        code = int(obj.name.split(' ', 1)[0])
        title = ('Interiors' if code >= 40 else
                 'Distant landscape' if code in (15,16) else 'Grounds'
                 if code in (1,2,6,7,9,13,18,32,33,35,36,38,39) else 'Architecture')
        old = list(obj.users_collection)
        groups[title].objects.link(obj)
        for collection in old:
            collection.objects.unlink(obj)
        bpy.context.view_layer.objects.active = obj
        obj.select_set(True)
        bpy.ops.object.origin_set(type='ORIGIN_GEOMETRY', center='BOUNDS')
        obj.select_set(False)
    # The sectional interiors occupy their real location inside solid shells.
    # Keep them selectable for origin_set above, then hide them in both modes.
    groups['Interiors'].hide_viewport = True
    groups['Interiors'].hide_render = True
    return sc


def setup_scene(sc):
    sc.render.engine = 'CYCLES'
    sc.cycles.samples = 18
    sc.render.resolution_x, sc.render.resolution_y = 1600, 1000
    sc.render.resolution_percentage = 100
    sc.world = bpy.data.worlds.new('Sky')
    sc.world.use_nodes = True
    sky = sc.world.node_tree.nodes.get('Background')
    sky.inputs[0].default_value = (.68,.82,.87,1)
    sky.inputs[1].default_value = .84
    sun = bpy.data.lights.new('Sun', 'SUN')
    sun.energy, sun.angle = 2.22, .09
    light = bpy.data.objects.new('Sun', sun)
    sc.collection.objects.link(light)
    light.rotation_euler = Vector((.42,.54,-.69)).to_track_quat('-Z','Y').to_euler()
    sc['scope'] = '校园艺术示意。坐标来自旧图画幅，高程与山海外景为估计。'


def add_cameras(sc, presets):
    sc['original_art'] = 'Nu0TXer · CC BY-NC-SA 4.0 · https://creativecommons.org/licenses/by-nc-sa/4.0/'
    sc['map_data'] = '© OpenStreetMap contributors · ODbL · https://www.openstreetmap.org/copyright'
    sc['credits'] = 'https://github.com/Nu0TXer/stjz/blob/main/CREDITS.md'
    # Match the desktop framing in renderer.js camera(), including the small
    # vertical offset. glTF Y-up becomes Blender Z-up via (X,Y,Z) -> (X,-Z,Y).
    views = bpy.data.collections.new('Views')
    sc.collection.children.link(views)
    aspect = sc.render.resolution_x/sc.render.resolution_y
    for i, (name, code, x, y, z, a, e, w, h) in enumerate(presets):
        eye = Vector((math.sin(a)*math.cos(e), -math.cos(a)*math.cos(e), math.sin(e)))
        aim = Vector(((x-320)/4.8, -(z-185)/4.8, y/4.8))
        height = max(w/aspect, h) * 1.04
        inv = max(0, min(1, (math.pi/2-e)*3)) * .47/max(height, w*.63)
        cam = bpy.data.cameras.new(name)
        cam.sensor_fit, cam.sensor_width = 'HORIZONTAL', 36
        cam.clip_start, cam.clip_end = .025, 1250
        cam.shift_y = .01/aspect
        if inv < 1e-7:
            distance = 225
            cam.type, cam.ortho_scale = 'ORTHO', height*aspect
        else:
            distance = 1/inv
            cam.type = 'PERSP'
            cam.lens = cam.sensor_width * distance/(height*aspect)
        obj = bpy.data.objects.new(f'{i:02d} {name}', cam)
        views.objects.link(obj)
        obj.location = aim + eye*distance
        obj.rotation_euler = (math.pi/2-e, 0, a)
        obj['landmark_id'] = int(code)
        if i == 0:
            sc.camera = obj
    bpy.context.view_layer.update()
    print(len(views.objects), 'camera presets, 1 sun')
    for screen in bpy.data.screens:
        for area in screen.areas:
            if area.type == 'VIEW_3D':
                space = area.spaces.active
                space.region_3d.view_distance = 119
                space.region_3d.view_location = (0,0,5)
                space.region_3d.view_perspective = 'CAMERA'
                space.shading.type = 'SOLID'
                space.shading.color_type = 'VERTEX'
                space.overlay.show_overlays = False


if __name__ == '__main__':
    args = arguments()
    presets = read_views()
    scene = load_meshes(args.input)
    setup_scene(scene)
    add_cameras(scene, presets)
    bpy.ops.wm.save_as_mainfile(filepath=str(args.output), compress=True)
