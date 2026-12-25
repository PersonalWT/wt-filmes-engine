"""Gera seis personagens fitness estilizados em .blend, cada um com armature simples.
Uso: blender --background --python src/gerar_personagens.py
Compatível com Blender 3.6+ (API básica).
"""
import bpy, json, math
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"caracteres"
CONFIG=ROOT/"assets/elenco_fitness.json"
OUT.mkdir(parents=True,exist_ok=True)

def mat(name,hexcolor):
    m=bpy.data.materials.new(name); m.diffuse_color=tuple(int(hexcolor[i:i+2],16)/255 for i in (1,3,5))+(1,)
    return m

def cube_obj(name,loc,scale,material,bevel=.06):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc)
    o=bpy.context.object; o.name=name; o.dimensions=scale
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    o.data.materials.append(material)
    if bevel:
        mod=o.modifiers.new("acabamento_suave","BEVEL"); mod.width=bevel; mod.segments=2
        o.modifiers.new("normais","WEIGHTED_NORMAL")
    return o

def make_character(cid,d):
    bpy.ops.object.select_all(action="SELECT"); bpy.ops.object.delete(use_global=False)
    coll=bpy.data.collections.new("CHAR_"+cid); bpy.context.scene.collection.children.link(coll)
    mats={k:mat(cid+"_"+k,v) for k,v in {
      "skin":d["pele"],"hair":d["cabelo"],"shirt":d["camisa"],"pants":d["calca"],"shoe":d["sapato"],"white":"#F4F0E8","dark":"#28211E","accent":"#E9B83D"}.items()}
    # Armature in local character coordinates; bone names are stable for animation.
    arm_data=bpy.data.armatures.new("RIG_"+cid); arm=bpy.data.objects.new("RIG_"+cid,arm_data); coll.objects.link(arm)
    bpy.context.view_layer.objects.active=arm; arm.select_set(True); bpy.ops.object.mode_set(mode="EDIT")
    bones={}
    def bone(name,head,tail,parent=None):
        b=arm_data.edit_bones.new(name); b.head=head; b.tail=tail
        if parent: b.parent=bones[parent]
        bones[name]=b
    bone("root",(0,0,0),(0,0,.25))
    bone("spine",(0,0,.75),(0,0,1.35),"root")
    bone("head",(0,0,1.35),(0,0,1.95),"spine")
    for side,s in (("L",-1),("R",1)):
        bone("upper_arm."+side,(s*.32,0,1.25),(s*.58,0,.92),"spine")
        bone("forearm."+side,(s*.58,0,.92),(s*.62,0,.62),"upper_arm."+side)
        bone("thigh."+side,(s*.14,0,.72),(s*.15,0,.38),"root")
        bone("shin."+side,(s*.15,0,.38),(s*.15,0,.08),"thigh."+side)
    bpy.ops.object.mode_set(mode="OBJECT"); arm.select_set(False)
    def part(name,loc,size,material,bone_name,bev=.04):
        o=cube_obj(name,loc,size,material,bev)
        # move object into character collection
        for c in list(o.users_collection): c.objects.unlink(o)
        coll.objects.link(o)
        vg=o.vertex_groups.new(name=bone_name); vg.add(list(range(len(o.data.vertices))),1.0,"REPLACE")
        mod=o.modifiers.new("rig_skin","ARMATURE"); mod.object=arm
        return o
    part("tronco",(0,0,1.03),(.62,.34,.68),mats["shirt"],"spine",.09)
    part("cabeca",(0,0,1.72),(.58,.52,.58),mats["skin"],"head",.13)
    part("cabelo",(0,.015,2.02),(.62,.55,.16),mats["hair"],"head",.07)
    if d["cabelo_estilo"]=="coque":
        part("coque",(0,.13,2.14),(.28,.28,.25),mats["hair"],"head",.11)
    elif d["cabelo_estilo"]=="cacheado":
        for i in range(5):
            part("cacho_"+str(i),(-.22+i*.11,.02,2.02+(.04 if i%2 else 0)),(.13,.16,.18),mats["hair"],"head",.06)
    elif d["cabelo_estilo"]=="espetado":
        for i in range(4):
            part("espinho_"+str(i),(-.2+i*.13,0,2.13),(.1,.12,.2),mats["hair"],"head",.025)
    # face, oriented toward -Y
    for s in (-1,1):
        part("olho",(s*.13,-.266,1.79),(.07,.025,.09),mats["dark"],"head",.018)
    part("boca",(0,-.275,1.60),(.12,.025,.035),mats["dark"],"head",.01)
    for side,s in (("L",-1),("R",1)):
        part("braco_"+side,(s*.47,0,1.02),(.2,.25,.48),mats["shirt"],"upper_arm."+side,.06)
        part("antebraco_"+side,(s*.61,0,.77),(.17,.21,.35),mats["skin"],"forearm."+side,.05)
        part("mao_"+side,(s*.63,-.015,.59),(.18,.19,.16),mats["skin"],"forearm."+side,.05)
        part("coxa_"+side,(s*.15,0,.55),(.25,.3,.42),mats["pants"],"thigh."+side,.05)
        part("canela_"+side,(s*.15,0,.22),(.22,.25,.34),mats["pants"],"shin."+side,.04)
        part("tenis_"+side,(s*.15,-.07,.07),(.28,.42,.14),mats["shoe"],"shin."+side,.04)
    if d["acessorio"] in ("oculos","oculos_fone"):
        for s in (-1,1):
            part("aro_oculos",(s*.13,-.30,1.80),(.15,.035,.14),mats["dark"],"head",.025)
        part("ponte_oculos",(0,-.32,1.80),(.09,.035,.025),mats["dark"],"head",.01)
    if d["acessorio"]=="oculos_fone":
        for s in (-1,1): part("fone",(s*.31,0,1.77),(.09,.18,.23),mats["accent"],"head",.035)
    if d["acessorio"]=="munhequeira":
        for s in (-1,1): part("munhequeira",(s*.61,0,.87),(.19,.23,.08),mats["accent"],"forearm."+("L" if s<0 else "R"),.02)
    if d["acessorio"]=="logo_wt":
        part("emblema",(0,-.178,1.14),(.2,.025,.12),mats["white"],"spine",.01)
    # Save an independent .blend per character with a clean collection.
    bpy.ops.object.select_all(action="DESELECT"); arm.select_set(True); bpy.context.view_layer.objects.active=arm
    bpy.ops.wm.save_as_mainfile(filepath=str(OUT/(cid+".blend")))
    print("PERSONAGEM_GERADO",cid,flush=True)

def main():
    elenco=json.loads(CONFIG.read_text(encoding="utf-8"))
    for cid,d in elenco.items():
        make_character(cid,d)
if __name__=="__main__": main()
