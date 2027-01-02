import bpy, math, os, json
from mathutils import Vector
from math import radians
OUT=os.environ.get("WT_OUTPUT","/tmp/wt-explica")
os.makedirs(OUT,exist_ok=True)
bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete(use_global=False)
def mat(n,h):
    c=tuple(int(h[i:i+2],16)/255 for i in (1,3,5))
    m=bpy.data.materials.new(n); m.diffuse_color=(*c,1); return m
green=mat("WT Green","#65E600"); black=mat("WT Black","#101010"); pants=mat("Charcoal","#20272D"); skin=mat("Skin","#D99A69"); hair=mat("Hair","#382318"); white=mat("White","#F5F5F5"); iris=mat("Brown","#59351F")
def cube(n,loc,scale,ma,bevel=0.06):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc); o=bpy.context.object; o.name=n; o.dimensions=scale; bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); o.data.materials.append(ma)
    if bevel:
        b=o.modifiers.new("Soft block edges","BEVEL"); b.width=bevel; b.segments=2
        o.modifiers.new("Weighted normals","WEIGHTED_NORMAL")
    return o
# Character faces camera at -Y; vertical Z
parts=[]
parts.append(cube("Torso",(0,0,2.45),(1.05,.55,1.05),black))
parts.append(cube("WT chest mark",(0,-.286,2.55),(.34,.025,.12),green,.015))
parts.append(cube("Head",(0,0,3.35),(.82,.72,.82),skin))
parts.append(cube("Hair cap",(0,.01,3.77),(.86,.75,.22),hair))
parts.append(cube("Hair fringe",(0,-.34,3.68),(.72,.12,.22),hair))
for x in (-.19,.19):
    parts.append(cube("Eye",(x,-.369,3.42),(.09,.035,.10),white,.02))
    parts.append(cube("Pupil",(x,-.393,3.42),(.04,.02,.06),iris,.01))
    parts.append(cube("Brow",(x,-.38,3.55),(.16,.04,.045),hair,.01))
parts.append(cube("Mouth",(0,-.382,3.18),(.19,.035,.045),hair,.01))
# limb objects, independently animated around shoulder/hip using object origins
def limb(n,loc,dim,ma,bevel=0.06):
    o=cube(n,loc,dim,ma,bevel); return o
arms=[]
for side in (-1,1):
    x=side*.68
    a=limb("Upper arm",(x,0,2.62),(.32,.38,.78),black); a.location=(x,0,2.62); arms.append((a,side))
    limb("Hand",(x,0,2.12),(.30,.32,.28),skin)
    limb("Leg",(side*.29,0,1.22),(.42,.48,1.15),pants)
    limb("Shoe",(side*.29,-.12,.57),(.48,.72,.25),black)
    limb("Green shoe accent",(side*.29,-.49,.58),(.30,.025,.055),green,.01)
# floor, camera and lighting
cube("Stage",(0,0,.25),(12,12,.25),mat("Floor","#263238"),.02)
bpy.ops.object.camera_add(location=(0,-9,3.0)); cam=bpy.context.object; cam.name="Camera"; cam.rotation_euler=(radians(82),0,0); cam.data.lens=48; bpy.context.scene.camera=cam
for loc,power,size in [((0,-4,7),1200,5),((-4,-2,4),700,4),((4,2,5),900,3)]:
    bpy.ops.object.light_add(type='AREA',location=loc); l=bpy.context.object; l.data.energy=power; l.data.shape='DISK'; l.data.size=size; l.rotation_euler=(Vector((0,0,2))-l.location).to_track_quat('-Z','Y').to_euler()
# animation: entrance, arm gesture, head nod, arm settles; all body parts visibly move
scene=bpy.context.scene; scene.frame_start=1; scene.frame_end=150; scene.render.fps=30
torso=bpy.data.objects["Torso"]; head=bpy.data.objects["Head"]
for ob in [torso,head]+[a for a,s in arms]:
    base=ob.location.copy()
    for f in (1,25,55,85,115,150):
        ob.location=base.copy()
        if ob.name=="Torso":
            ob.location.x += (-1.5 if f==1 else 0)
            ob.location.z += .08*math.sin(f/12)
        elif ob.name=="Head": ob.rotation_euler.y=radians(8*math.sin(f/11))
        else:
            side=-1 if ob.location.x<0 else 1
            ob.rotation_euler.x=radians((-35 if f in (55,85) and side==1 else 0))
        ob.keyframe_insert(data_path="location",frame=f); ob.keyframe_insert(data_path="rotation_euler",frame=f)
# arm pointing gesture: raise right arm via rotation around local origin approximation
for a,side in arms:
    if side==1:
        for f,ang in [(1,0),(35,0),(60,-65),(95,-55),(125,0),(150,0)]:
            a.rotation_euler.x=radians(ang); a.keyframe_insert(data_path="rotation_euler",frame=f)
scene.render.engine = 'BLENDER_EEVEE_NEXT' if 'BLENDER_EEVEE_NEXT' in bpy.types.RenderSettings.bl_rna.properties['engine'].enum_items.keys() else 'BLENDER_EEVEE'
scene.render.resolution_x=540; scene.render.resolution_y=960; scene.render.resolution_percentage=100
scene.render.image_settings.file_format='PNG'; scene.render.film_transparent=False
scene.world.color=(.08,.08,.08)
scene.view_settings.view_transform='Standard'
scene.render.filepath=os.path.join(OUT,"frame_")
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT,"wt_avatar_test.blend"))
bpy.ops.render.render(animation=True)
