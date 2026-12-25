"""Renderizador WT FILMES CPU: Edge-TTS -> Blender Workbench -> FFmpeg.
Uso: blender -b --python-exit-code 1 --python src/render_episodio.py -- episodios/epNNN.json
O workflow instala edge-tts/ffmpeg no Python do runner. Blender importa os .blend de caracteres/.
"""
import bpy, json, math, os, subprocess, sys, wave
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"saida"
CHAR_DIR=ROOT/"caracteres"
CONFIG=json.loads((ROOT/"assets/elenco_fitness.json").read_text(encoding="utf-8"))
def run(cmd):
    subprocess.run(cmd,check=True)
def duration(path):
    r=subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","default=nw=1:nk=1",str(path)],text=True)
    return float(r.strip())
def make_audio(ep):
    OUT.mkdir(exist_ok=True); audio_parts=[]; timeline=[]; t=0.0
    voices={"alzira":"pt-BR-FranciscaNeural","segunda":"pt-BR-AntonioNeural","milagrosa":"pt-BR-FranciscaNeural","especialista":"pt-BR-AntonioNeural","competitivo":"pt-BR-AntonioNeural","wellington":"pt-BR-AntonioNeural"}
    for i,line in enumerate(ep["falas"]):
        cid=line["quem"]
        if cid not in CONFIG: raise ValueError("Personagem desconhecido: "+cid)
        mp3=OUT/f"fala_{i:03}.mp3"
        run(["edge-tts","--voice",line.get("voz",voices[cid]),"--text",line["texto"],"--write-media",str(mp3)])
        dur=duration(mp3)
        timeline.append({**line,"inicio":t,"fim":t+dur,"duracao":dur})
        audio_parts.append(mp3); t+=dur
        if i<len(ep["falas"])-1:
            pause=OUT/f"pausa_{i:03}.mp3"
            run(["ffmpeg","-y","-loglevel","error","-f","lavfi","-i","anullsrc=r=24000:cl=mono","-t","0.35","-q:a","9","-acodec","libmp3lame",str(pause)])
            audio_parts.append(pause); t+=.35
    concat=OUT/"audio_concat.txt"
    concat.write_text("".join("file '" + str(p.resolve()) + "'" + chr(10) for p in audio_parts),encoding="utf-8")
" for p in audio_parts),encoding="utf-8")
    run(["ffmpeg","-y","-loglevel","error","-f","concat","-safe","0","-i",str(concat),"-c:a","aac","-b:a","128k",str(OUT/"audio.m4a")])
    return timeline,t
def mat(name,color):
    m=bpy.data.materials.new(name); m.diffuse_color=tuple(int(color[i:i+2],16)/255 for i in (1,3,5))+(1,); return m
def box(name,loc,scale,color):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc); o=bpy.context.object; o.name=name; o.dimensions=scale
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); o.data.materials.append(mat(name,color)); return o
def import_character(cid,x):
    path=CHAR_DIR/(cid+".blend")
    if not path.exists(): raise FileNotFoundError("Modelo ausente: "+str(path))
    with bpy.data.libraries.load(str(path),link=False) as (src,dst):
        dst.collections=[n for n in src.collections if n=="CHAR_"+cid]
    coll=next((c for c in dst.collections if c),None)
    if not coll: raise RuntimeError("Coleção CHAR_"+cid+" não encontrada")
    bpy.context.scene.collection.children.link(coll)
    for obj in coll.objects: obj.location.x+=x
    return next(o for o in coll.objects if o.type=="ARMATURE")
def setup(ep):
    bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene
    s.render.engine="BLENDER_WORKBENCH"; s.render.resolution_x=ep.get("largura",540); s.render.resolution_y=ep.get("altura",960); s.render.resolution_percentage=100; s.render.fps=ep.get("fps",12)
    s.display.shading.light="STUDIO"; s.display.shading.studio_light="paint.sl"; s.display.shading.color_type="MATERIAL"; s.display.shading.show_shadows=True; s.display.shading.show_cavity=True
    s.render.image_settings.file_format="PNG"; s.render.film_transparent=False
    s.world.color=(.12,.12,.12)
    box("piso",(0,0,-.12),(12,12,.2),"#8B9B78")
    box("parede_fundo",(0,3,2.3),(12,.2,4.8),"#D7D2C5")
    # Gym props: floor mats, rack, dumbbells and squat box.
    box("tatame",(0,-.1,.015),(8,5,.04),"#344B59")
    for x in (-2.8,2.8):
        box("coluna_rack",(x,1.1,1.5),(.12,.12,3),"#30343A")
    box("barra_rack",(0,1.1,2.85),(5.8,.12,.12),"#A9ADB2")
    for x in (-1.8,1.8):
        box("halter",(x,-.4,.2),(.65,.25,.25),"#292D33")
    box("caixa_agachamento",(0,1.0,.38),(1.0,.7,.75),"#B66A3D")
    light_data=bpy.data.lights.new("luz_principal","AREA"); light_data.energy=650; light_data.shape="DISK"; light_data.size=6
    light=bpy.data.objects.new("luz_principal",light_data); s.collection.objects.link(light); light.location=(-3,-4,7)
    cam_data=bpy.data.cameras.new("camera"); cam=bpy.data.objects.new("camera",cam_data); s.collection.objects.link(cam); cam.location=(0,-9,2.8); cam.rotation_euler=(math.radians(78),0,0); cam_data.lens=42; s.camera=cam
    return s,cam
def animate(arm,action,start,end):
    if not arm.animation_data: arm.animation_data_create()
    for pb in arm.pose.bones: pb.rotation_mode="XYZ"
    def key(bone,frame,rot=None,loc=None):
        p=arm.pose.bones.get(bone)
        if not p:return
        if rot is not None: p.rotation_euler=rot; p.keyframe_insert(data_path="rotation_euler",frame=frame)
        if loc is not None: p.location=loc; p.keyframe_insert(data_path="location",frame=frame)
    for f in (start,end):
        key("spine",f,(0,0,0))
        for side in ("L","R"):
            key("upper_arm."+side,f,(0,0,0)); key("forearm."+side,f,(0,0,0))
            key("thigh."+side,f,(0,0,0)); key("shin."+side,f,(0,0,0))
    mid=(start+end)//2
    if action in ("treinar","agachar","squat"):
        for side in ("L","R"):
            key("thigh."+side,mid,(math.radians(48),0,0)); key("shin."+side,mid,(math.radians(-75),0,0))
        key("spine",mid,(math.radians(-10),0,0))
    elif action in ("andar","walk"):
        for side,sgn in (("L",1),("R",-1)):
            key("thigh."+side,mid,(math.radians(25*sgn),0,0)); key("upper_arm."+side,mid,(math.radians(-20*sgn),0,0))
    elif action in ("falar","acenar","apontar"):
        key("upper_arm.R",mid,(math.radians(-65),0,math.radians(-15)))
    for frame in (start,mid,end):
        arm.location.z=0; arm.keyframe_insert(data_path="location",frame=frame)
def main():
    args=sys.argv[sys.argv.index("--")+1:]; episode_path=Path(args[0]).resolve()
    ep=json.loads(episode_path.read_text(encoding="utf-8"))
    if ep.get("cenario") not in ("academia","gym","sala"): raise ValueError("Cenário não suportado: "+str(ep.get("cenario")))
    if not ep.get("falas"): raise ValueError("Episódio sem falas")
    timeline,total=make_audio(ep)
    scene,cam=setup(ep)
    roster={}
    for i,p in enumerate(ep.get("personagens",[])):
        cid=p["id"]; roster[cid]=import_character(cid,float(p.get("x",(i-(len(ep["personagens"])-1)/2)*1.7)))
    fps=scene.render.fps; frame=1
    for line in timeline:
        start=frame; end=max(start+1,frame+round(line["duracao"]*fps))
        cid=line["quem"]
        if cid not in roster: raise ValueError("Fala de personagem fora do elenco da cena: "+cid)
        animate(roster[cid],line.get("acao",line.get("gesto","falar")),start,end)
        if line.get("camera")=="close":
            cam.location.x=roster[cid].location.x*.55; cam.data.lens=55
        else: cam.location.x=0; cam.data.lens=42
        frame=end+round(.35*fps)
    scene.frame_start=1; scene.frame_end=frame
    OUT.mkdir(exist_ok=True); frames=OUT/"frames"; frames.mkdir(exist_ok=True)
    scene.render.filepath=str(frames/"frame_"); scene.render.image_settings.file_format="PNG"
    bpy.ops.render.render(animation=True)
    video=OUT/(episode_path.stem+".mp4")
    run(["ffmpeg","-y","-loglevel","warning","-framerate",str(fps),"-i",str(frames/"frame_%04d.png"),"-i",str(OUT/"audio.m4a"),"-c:v","libx264","-preset","ultrafast","-crf","27","-pix_fmt","yuv420p","-c:a","aac","-shortest","-movflags","+faststart",str(video)])
    print("WT_FILMES_VIDEO",video,flush=True)
if __name__=="__main__": main()
