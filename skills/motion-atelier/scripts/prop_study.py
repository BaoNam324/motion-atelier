"""Lạc Vân • sculptural, fictional game collectible. Blender 4.3 background script.
Run with -- --out <empty-directory> --skin all. World units are arbitrary.
"""
from pathlib import Path
import argparse
import bpy
import math
from mathutils import Vector
import sys

choices = {
    # shell, facets, underbody, grip, trim, graphic, sun, light
    "crane": ("F2E5CA", "FFF6E4", "102F36", "154A49", "EAA851", "167476", "EB4833", "FFBB54"),
    "reef": ("242044", "46417D", "100E27", "231848", "AD91FF", "3E55CC", "45EADA", "36FAE4"),
    "rally": ("FF5A19", "FF9A31", "202331", "32323A", "D9D9CF", "27273C", "FFF8C9", "FFED81")
}
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--out", required=True, type=Path)
parser.add_argument("--skin", choices=[*choices, "realistic", "fantasy", "comedy", "cartoon", "all"], default="all")
parser.add_argument("--samples", type=int, default=12)
args = parser.parse_args(sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else [])
args.out.mkdir(parents=True, exist_ok=True)


def linear(code):
    def decode(i):
        a = int(code[i:i+2], 16) / 255
        return a / 12.92 if a < .04045 else ((a + .055) / 1.055) ** 2.4
    return tuple(decode(i) for i in (0, 2, 4)) + (1,)


def paint(name, code, metal, roughness, glow=0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    node = m.node_tree.nodes["Principled BSDF"]
    m.diffuse_color = node.inputs["Base Color"].default_value = linear(code)
    node.inputs["Metallic"].default_value = metal
    node.inputs["Roughness"].default_value = roughness
    if glow:
        node.inputs["Emission Color"].default_value = linear(code)
        node.inputs["Emission Strength"].default_value = glow
    return m


def finish(ob, name, mat, edge):
    ob.name = name
    ob.data.materials.append(mat)
    if edge:
        bevel = ob.modifiers.new("Soft rim", "BEVEL")
        bevel.width, bevel.segments = edge, 3
        bevel.harden_normals = True
        normals = ob.modifiers.new("Facet normals", "WEIGHTED_NORMAL")
        normals.keep_sharp = True
    return ob


def slab(name, points, depth, m, b=.025, y=0):
    # Draw the side profile in X/Z. Both broad faces have outward normals.
    n = len(points)
    if sum(a*d-bb*c for (a,bb),(c,d) in zip(points, points[1:]+points[:1])) < 0:
        points = points[::-1]
    pts = [(x,y+side*depth/2,z) for side in (-1,1) for x,z in points]
    faces = [list(range(n)), list(range(2*n-1,n-1,-1))]
    for i in range(n):
        j = (i+1)%n
        faces.append([i,n+i,n+j,j])
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(pts, [], faces)
    mesh.update()
    obj = bpy.data.objects.new(name,mesh)
    bpy.context.collection.objects.link(obj)
    return finish(obj,name,m,min(depth*.42,b))


def disc(name, x, z, radius, depth, mat, y=0, edge=.016, sides=64):
    bpy.ops.mesh.primitive_cylinder_add(vertices=sides, radius=radius, depth=depth,
                                      location=(x,y,z), rotation=(math.pi/2,0,0))
    return finish(bpy.context.object,name,mat,min(edge,depth*.4))


def design(style):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    codes=choices[style]
    shell, pearl, dark, rubber, trim, ink, sun, lit = [
        paint(label, code, metal, rough, emit)
        for code,(label,metal,rough,emit) in zip(codes,[
            ("Lacquer",.23,.28,0),("Glaze",.12,.27,0),("Basalt",.55,.32,0),
            ("Grip",.08,.55,0),("Inlay",.77,.22,0),("Ink",.28,.3,0),
            ("Pigment",.2,.28,0),("Soul",.12,.24,2.4)
        ])
    ]
    slab("Kite", [(-2.5,.55),(-2.38,.94),(2.35,.94),(2.82,.64),(2.72,.08),
                 (2.35,-.13),(.72,-.13),(.16,-.52),(-1.45,-.48),(-2.36,-.06)],.76,dark,.09)
    slab("Crown", [(-2.33,.93),(-2.02,1.29),(.17,1.25),(.48,.92)],.52,dark,.055)
    slab("Spine",[(.5,.85),(.9,1.16),(2.38,1.16),(2.64,.77)],.49,trim,.055)
    slab("Nose",[(2.28,.83),(2.63,1.17),(2.88,.98),(3.09,.2),(2.72,-.23),(2.33,-.08)],.86,dark,.065)
    slab("Lens cap",[(2.88,.95),(3.05,.8),(3.21,.22),(3.04,.12),(2.88,.52)],.71,trim,.042)
    slab("Lower fin",[(.15,-.19),(1.98,-.14),(1.58,-.48),(.52,-.57)],.52,dark,.045)
    slab("Bow", [(-1.52,-.16),(.37,-.08),(-.18,-.92),(-1.43,-.91),(-1.48,-.76),(-.27,-.75),(.06,-.32),(-1.63,-.29)],.26,trim,.038)
    slab("Tail", [(-1.83,.2),(-.65,-.27),(-1.31,-1.93),(-1.21,-2.13),
                  (-1.41,-2.31),(-2.52,-2.19),(-2.57,-1.98),(-2.01,-.49),(-2.12,-.02)],.63,dark,.095)
    slab("Heel",[(-2.6,-1.92),(-1.36,-2.02),(-1.17,-2.26),(-1.34,-2.42),
                 (-2.66,-2.26)],.78,shell,.057)
    slab("Stern",[(-2.65,.55),(-2.57,1),(-2.27,1.2),(-1.54,1.14),(-1.99,.06),(-2.4,.06)],.91,trim,.046)
    slab("Core housing",[(-2.47,.78),(-2.05,1.18),(-.35,1.18),(.08,.69),
                        (-.27,-.44),(-1.73,-.39),(-2.47,.14)],.99,shell,.075)
    slab("Canvas",[(-.19,-.04),(.19,1.04),(2.5,1.04),(2.78,.11),
                  (2.48,-.18),(.15,-.18)],.98,shell,.062)
    slab("Brow",[(-.3,.96),(.1,1.19),(2.52,1.19),(2.65,1.03),(.55,.96)],.85,pearl,.033)
    disc("Orbital case",-.53,.48,.815,1.08,dark,edge=.064)
    for sign in (-1,1):
        def side(name,pts,d,m,b=.01,th=.028):
            slab(name,pts,th,m,b,sign*(d+th/2))
        def badge(name,x,z,rad,d,m,th=.02,n=64):
            disc(name,x,z,rad,th,m,sign*(d+th/2),min(.013,th/3),n)
        def decal(pts,m,d=.492):
            side("Enamel art",pts,d,m,.001,.004)
        # Raised side inlays and an independent, readable silhouette at thumbnail size.
        side("Grip panel",[(-1.81,-.43),(-1.1,-.56),(-1.63,-1.91),(-2.38,-1.83)],.313,rubber,.026,.077)
        for j in range(6):
            x,z=-1.92+.065*j,-1.72+.17*j
            side("Inlay",[(x-.26,z),(x+.25,z-.062),(x+.273,z-.009),(x-.24,z+.055)],.39,trim if j==0 else dark,.007,.016)
        side("Rear wing",[(-2.33,.73),(-2.0,1.06),(-1.26,1.06),(-1.64,.05),(-1.99,.05),(-2.33,.28)],.495,ink,.017,.046)
        for j in range(3):
            x=-2.26+.171*j
            side("Gills",[(x,.5),(x+.076,.5),(x+.255,.922),(x+.18,.922)],.541,lit if j==0 else trim,.006,.018)
        side("Lower edge",[(.23,-.08),(2.38,-.08),(2.52,.035),(.44,.035)],.49,trim,.008,.03)
        side("Fin",[(.62,-.26),(1.66,-.23),(1.51,-.37),(.76,-.442)],.26,lit,.007,.025)
        side("Prow",[(2.23,.948),(2.45,.948),(2.68,.157),(2.55,.08)],.49,ink,.009,.028)
        for j in range(4):
            x=.73+j*.31
            side("Crown seam",[(x,1.05),(x+.083,1.05),(x+.2,1.16),(x+.12,1.16)],.426,dark,.004,.018)
        for x,z in [(-2.43,-2.1),(-1.49,-2.2),(-1.88,-.16),(-1.61,-.68),(2.41,.788)]:
            badge("Stud",x,z,.064,.397 if z<-1 else .404 if z<-.5 else .521,dark,.019,8)
            badge("Stud center",x,z,.035,.415 if z<-1 else .422 if z<-.5 else .539,trim,.014,8)

        for radius,d,m,th in [(.748,.537,trim,.06),(.656,.596,rubber,.035),(.545,.63,dark,.043),
                               (.475,.67,trim,.019),(.428,.688,ink,.021),(.33,.707,dark,.023)]:
            badge("Halo",-.53,.48,radius,d,m,th)
        for j in range(20):
            t=math.tau*j/20
            badge("Index",-.53+math.sin(t)*.598,.48+math.cos(t)*.598,.023,.632,
                  lit if j%5==0 else trim,.012,8)
        def jewel(n):
            return [(-.53+math.sin(j*math.pi/n)*(.30 if j%2==0 else .12),
                     .48+math.cos(j*math.pi/n)*(.30 if j%2==0 else .12)) for j in range(n*2)]
        side("Compass",jewel({"crane":4,"reef":8,"rally":6}[style]),.73,lit,.007,.022)
        badge("Shard",-.53,.48,.068,.751,pearl,.02,8)
        if style=="crane":
            badge("Sun",1.56,.607,.293,.492,sun,.005)
            decal([(.18,.18),(.62,.46),(1.13,.18),(1.48,.32),(1.86,.14),(2.2,.27),(2.47,.049),(.21,.049)],ink)
            decal([(.3,.137),(.93,.263),(1.3,.146),(1.86,.28),(2.38,.057),(.24,.057)],rubber,.499)
            decal([(.43,.613),(1.20,.494),(.84,.936),(1.46,.504),(1.76,.70),(2.046,.705),
                   (1.793,.641),(1.52,.341),(1.092,.401)],dark,.502)
            decal([(.92,.882),(1.33,.49),(1.07,.525)],trim,.508)
            decal([(1.265,.422),(1.85,.862),(1.625,.41),(1.433,.35)],pearl,.514)
            decal([(1.33,.393),(1.84,.844),(1.49,.401)],trim,.519)
            for x,z in [(.48,.813),(.55,.76),(.64,.862),(2.07,.53),(2.18,.61),(2.2,.51)]:
                decal([(x,z),(x+.032,z+.055),(x+.061,z+.02),(x+.035,z-.032)],sun)
        elif style=="reef":
            for j in range(13):
                x=.26+j*.147
                height=.36+.49*(.5+.5*math.sin(j*1.93))
                decal([(x,.07),(x+.07,height*.68),(x+.29,height),(x+.13,.07)],(pearl,ink,trim)[j%3])
            for j in range(3):
                x=.45+j*.53
                decal([(x,.35),(x+.13,.66),(x+.49,.84),(x+.31,.55),(x+.58,.32),(x+.28,.41)],dark,.501)
                decal([(x,.35),(x+.13,.66),(x+.49,.84),(x+.24,.61)],lit if j==1 else sun,.507)
            for x,z in [(.43,.78),(1.02,.86),(1.42,.33),(1.83,.86),(2.21,.27)]:
                badge("Bubble",x,z,.042,.516,lit,.009,8)
        else:
            decal([(.20,.072),(.73,.92),(1.37,.92),(.84,.072)],ink)
            decal([(.29,.072),(.82,.92),(.89,.92),(.36,.072)],pearl,.498)
            for j in range(4):
                for k in range(6):
                    if (k+j)%2==0:
                        x,z=1.411+.139*k,.145+.137*j
                        decal([(x,z),(x+.139,z),(x+.139,z+.137),(x,z+.137)],ink)
            badge("Number field",1.108,.499,.355,.505,sun,.011)
            decal([(.886,.714),(1.356,.714),(1.053,.225),(.917,.225),(1.172,.621),(.90,.621)],dark,.52)
    return bpy.context.scene


def render(scene, path, lamp=False):
    # Keep lights and camera out of the glTF files.
    def aim(obj,center=(0,0,1.62) if lamp else (.25,0,-.49)):
        obj.rotation_euler = (Vector(center)-obj.location).to_track_quat('-Z','Y').to_euler()
    def area(pos,size,energy,color):
        bpy.ops.object.light_add(type='AREA',location=pos)
        lamp = bpy.context.object
        lamp.data.energy, lamp.data.shape, lamp.data.size, lamp.data.color=energy,'DISK',size,color
        aim(lamp)
    bpy.ops.object.camera_add(location=(4,-13,5.0) if lamp else (5,-15,4.35))
    scene.camera=bpy.context.object
    scene.camera.data.type='ORTHO'
    scene.camera.data.ortho_scale=4.45 if lamp else 7.47
    aim(scene.camera)
    area((-3.8,-4,6),5,430 if lamp else 660,(1,.92,.78))
    area((4,-4,1),3,250,(.67,.81,1))
    area((1,3.5,3.7),3.5,1000,(.68,.86,1))
    area((-5,1,-1),2,210,(1,.55,.27))
    if lamp:  # contact shadow and warm spill, so the lamp stands on something and reads as lit
        bpy.context.view_layer.update()
        low=min((o.matrix_world@Vector(c)).z for o in scene.objects if o.type=='MESH' for c in o.bound_box)
        bpy.ops.mesh.primitive_plane_add(size=14,location=(0,0,low))
        bpy.context.object.is_shadow_catcher=True
        bpy.ops.object.light_add(type='POINT',location=(0,-1.25,1.45))
        spill=bpy.context.object.data
        spill.energy,spill.color,spill.shadow_soft_size=34,(1,.66,.28),.5
    scene.world=bpy.data.worlds.new("Studio")
    scene.world.color=(.32,.36,.44)
    scene.render.engine='CYCLES'
    scene.cycles.samples=args.samples
    scene.cycles.use_denoising=False
    scene.cycles.max_bounces=5
    scene.render.film_transparent=True
    scene.render.resolution_x,scene.render.resolution_y,scene.render.resolution_percentage=(760,760,100) if lamp else (1200,780,100)
    scene.render.image_settings.file_format='PNG'
    scene.render.filepath=str(path.resolve())
    bpy.ops.render.render(write_still=True)
    if lamp:  # keep the shadow a pool under the lamp so it never reaches the frame edge
        import numpy as np
        im=bpy.data.images.load(str(path.resolve()))
        w,h=im.size
        px=np.empty(w*h*4,'f4');im.pixels.foreach_get(px);px=px.reshape(h,w,4)
        yy,xx=np.mgrid[0:h,0:w]
        solid=px[:,:,3]>.99
        base=np.argmax(solid.any(1))  # Blender rows start at the bottom
        fall=np.clip(1.8-np.hypot((xx-w/2)/(.36*w),(yy-base-.02*h)/(.11*h)),0,1)
        px[:,:,3]*=np.where(~solid&(px[:,:,:3].max(2)<.02),fall,1)
        im.pixels.foreach_set(px.ravel());im.save()


def lantern(style):
    """One portable light in four shape languages, no shared mesh required."""
    bpy.ops.wm.read_factory_settings(use_empty=True)
    black=paint("Ink","1D1929",.14,.37)
    brass=paint("Aged gold","DA9044",.78,.22)
    warm=paint("Porcelain","FFF2CF",.08,.33)
    metal=paint("Graphite","283443",.70,.27)
    olive=paint("Enamel","43645D",.31,.26)
    orange=paint("Marmalade","FF8020",.07,.29)
    yellow=paint("Yolk","FFD33E",.02,.35)
    red=paint("Cherry","EC3B41",.04,.26)
    teal=paint("Lagoon","108990",.34,.27)
    pink=paint("Blush","FF908B",.02,.39)
    light=paint("Light","FFCB66",.02,.29,2.4)
    blue=paint("Aurora","2BD9F3",.32,.21,2.0)

    def ball(pos,sz,m,angle=0):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=40,ring_count=24,location=pos)
        ob=bpy.context.object
        ob.scale=sz
        ob.rotation_euler.y=angle
        for f in ob.data.polygons:
            f.use_smooth=True
        return finish(ob,"Form",m,0)

    def cone(x,y,z,a,b,h,m,n=48,edge=.02):
        bpy.ops.mesh.primitive_cone_add(vertices=n,radius1=a,radius2=b,depth=h,location=(x,y,z))
        return finish(bpy.context.object,"Profile",m,edge)

    def ring(pos,r,t,m,axis=0):
        bpy.ops.mesh.primitive_torus_add(major_radius=r,minor_radius=t,major_segments=64,
            minor_segments=10,location=pos,rotation=(axis,0,0))
        return finish(bpy.context.object,"Bead",m,0)

    def rod(p,q,r,m):
        direction=Vector(q)-Vector(p)
        bpy.ops.mesh.primitive_cylinder_add(vertices=16,radius=r,depth=direction.length,
                                           location=(Vector(p)+Vector(q))*.5)
        obj=bpy.context.object
        obj.rotation_euler=direction.to_track_quat('Z','Y').to_euler()
        return finish(obj,"Strut",m,r*.2)

    def loop(z,r,t,m):
        pts=[(r*math.cos(i*math.pi/22),0,z+r*math.sin(i*math.pi/22)) for i in range(23)]
        for a,b in zip(pts,pts[1:]):
            rod(a,b,t,m)
        for p in pts[1:-1]:
            ball(p,(t,t,t),m)

    def eyes(x,y,z,r,deadpan=False):
        for side in (-1,1):
            ball((x*side,y,z),(r,.068,r*1.22),black)
            ball((x*side-.022,y-.061,z+.038),(r*.31,.02,r*.32),warm)
            if deadpan:
                ball((x*side,y-.034,z+.088),(r*1.6,.094,.052),yellow,side*.22)

    if style=="realistic":
        loop(2.62,.812,.042,metal)
        rod((-.26,0,3.42),(.26,0,3.42),.086,olive)
        for z,r,h,m in [(.12,.84,.21,metal),(.42,.87,.5,olive),(.702,.84,.087,brass),
                        (.79,.77,.13,black),(1.5,.63,1.49,light),(2.22,.74,.13,metal),
                        (2.54,.79,.13,metal),(2.68,.52,.17,olive),(2.79,.48,.08,black)]:
            cone(0,0,z,r,r,h,m,64,.034)
        cone(0,0,2.412,.955,.68,.24,olive,64,.044)
        ring((0,0,2.32),.93,.04,brass)
        for j in range(8):
            x,y=.711*math.cos(j*math.pi/4),.711*math.sin(j*math.pi/4)
            rod((x,y,.8),(x,y,2.27),.029,metal)
        for z in [1.05,1.98]:
            ring((0,0,z),.713,.021,metal)
        for j in (-1,1):
            rod((j*.8,0,2.58),(j*.81,0,1.94),.055,metal)
            ball((j*.81,0,1.98),(.098,.11,.11),brass)
            disc("Clamp",j*.81,2.6,.081,.08,brass,-.055)
        disc("Dial",0,.43,.221,.15,metal,-.866)
        disc("Knurl",0,.43,.169,.15,orange,-.93)
        rod((0,-1.01,.43),(.084,-1.01,.55),.016,black)
        for j in range(7):
            a=j*.16+.48
            ball((.86*math.sin(a),-.86*math.cos(a),.43),(.028,.03,.108),metal)
    elif style=="fantasy":
        for z,r1,r2,h,m in [(.19,.8,.67,.18,brass),(.34,.71,.41,.22,teal),
                       (.51,.36,.33,.28,metal),(.65,.37,.84,.19,brass),(.77,.76,.64,.14,teal)]:
            cone(0,0,z,r1,r2,h,m,12,.039)
        ring((0,0,.795),.735,.034,brass)
        ring((0,.04,1.94),1.06,.107,brass,math.pi/2)
        ring((0,.05,1.94),.898,.026,teal,math.pi/2)
        ring((0,.04,3.2),.21,.041,brass,math.pi/2)
        for j in range(12):
            a=math.tau*j/12
            x,z=math.cos(a)*1.064,1.94+math.sin(a)*1.064
            ball((x,-.08,z),(.08,.07,.08),blue if j%3==0 else teal)
        for s in (-1,1):
            slab("Petal",[(s*x,z) for x,z in [(.17,.5),(.98,.8),(1.45,1.93),(.88,1.4),(.59,.93)]],.25,brass,.04)
            slab("Cloisonne",[(s*x,z) for x,z in [(.42,.66),(.92,.84),(1.31,1.75),(.94,1.36)]],.09,teal,.012,-.13)
        cone(0,0,1.65,.02,.53,.98,blue,6,.012)
        cone(0,0,2.37,.53,.024,.46,blue,6,.012)
        ring((0,0,2.13),.54,.035,brass)
        ring((0,0,1.76),.76,.027,brass,.32)
        for j in range(6):
            a=math.tau*j/6
            ball((.76*math.sin(a),.71*math.cos(a),1.76+.237*math.cos(a)),(.06,.06,.06),light)
    elif style=="comedy":
        for s in (-1,1):
            ball((s*.427,-.12,.23),(.45,.63,.214),orange)
            ball((s*.41,0,.43),(.25,.29,.28),orange)
            ball((s*.84,0,1.45),(.28,.56,.64),yellow,-s*.43)
        ball((0,0,1.327),(.963,.819,.945),yellow)
        ball((0,-.647,1.26),(.656,.238,.667),light)
        ball((0,0,2.24),(.932,.84,.814),yellow)
        eyes(.378,-.76,2.389,.125,True)
        ball((0,-.916,2.093),(.548,.484,.116),orange)
        ball((0,-.945,2.195),(.591,.498,.126),orange)
        for s in (-1,1):
            ball((s*.1,-1.153,2.300),(.03,.047,.016),black)
        # The shade is far too small for the duck wearing it.
        cone(.283,0,3.084,.587,.309,.48,red)
        ring((.283,0,2.854),.57,.045,warm)
        ring((.283,0,3.33),.292,.027,warm)
        ball((.283,0,3.393),(.092,.092,.14),brass)
        rod((.822,.023,2.852),(1.17,.023,2.204),.021,brass)
        ball((1.17,.023,2.204),(.108,.108,.127),red)
    else:
        loop(2.34,.863,.098,black)
        loop(2.34,.865,.067,teal)
        for z,r,h,m in [(.232,.789,.237,black),(.323,.81,.25,teal),(.478,.736,.092,black)]:
            cone(0,0,z,r,r,h,m,48,.042)
        ball((0,0,1.217),(.878,.88,1.016),light)
        eyes(.314,-.806,1.355,.092)
        for s in (-1,1):
            ball((s*.502,-.712,1.165),(.132,.049,.08),pink)
        ball((0,-.874,1.127),(.123,.036,.101),black)
        ball((0,-.901,1.189),(.134,.03,.086),light)
        ball((0,0,1.968),(1.18,1.175,.241),black)
        ball((0,0,2.079),(1.19,1.19,.276),red)
        ball((0,0,2.158),(1.037,1.037,.619),red)
        for j in range(8):
            a=math.tau*j/8
            ball((math.cos(a)*.846,math.sin(a)*.846,2.431),(.191,.191,.117),warm)
        ball((0,0,2.776),(.214,.214,.082),warm)
        for s in (-1,1):
            ball((s*.797,0,2.104),(.16,.16,.17),brass)
    return bpy.context.scene


for style in ([*choices,"realistic","fantasy","comedy","cartoon"] if args.skin=="all" else [args.skin]):
    is_lamp=style not in choices
    scene=lantern(style) if is_lamp else design(style)
    target=args.out / (style+'.glb')
    bpy.ops.export_scene.gltf(filepath=str(target.resolve()),export_format='GLB',export_apply=True,
                              export_yup=True,export_extras=False)
    render(scene,args.out/(style+'.png'),is_lamp)
