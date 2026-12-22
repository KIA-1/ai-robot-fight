"""Robot sumo: two AI-built robots on a table with nothing around it. Physics is MuJoCo. Usage: arena.py check bot.py | arena.py fight a.py b.py seed"""
import ast,math,sys,json,random,types,os,traceback
import xml.etree.ElementTree as ET
import numpy as np, mujoco
MASS=12.0; TORQUE=60.0; SPEED=50.0; BOX=(0.6,0.6,0.5); START=1.0; FALL=-0.3
RINGS=[(0,1.5),(15,1.15),(25,0.8),(35,0.5)]; END=50.0; DT=0.001; CTRL=10
GEOM={'type','size','pos','quat','euler','axisangle','fromto','mesh','mass','density','rgba','name','material','cosmetic'}
JOINT={'name','type','axis','pos','range','damping'}; BODY={'name','pos','quat','euler','axisangle'}
class Bad(Exception): pass
SAFE={k:__builtins__[k] if isinstance(__builtins__,dict) else getattr(__builtins__,k) for k in 'abs all any bool dict divmod enumerate filter float int isinstance iter len list map max min next pow print range repr reversed round set slice sorted str sum tuple zip Exception ValueError ZeroDivisionError KeyError IndexError TypeError StopIteration True False None hasattr type callable format frozenset complex property staticmethod classmethod object super __build_class__ AttributeError ArithmeticError OverflowError RuntimeError bytes'.split() if (k in __builtins__ if isinstance(__builtins__,dict) else hasattr(__builtins__,k))}
def load(path):
    src=open(path,encoding='utf-8').read()
    try: tree=ast.parse(src)
    except SyntaxError as e: raise Bad(f"syntax error: {e}")
    for n in ast.walk(tree):
        if isinstance(n,(ast.Import,ast.ImportFrom)):
            names=[a.name for a in n.names] if isinstance(n,ast.Import) else [n.module]
            for m in names:
                if m not in ('math','numpy','random'): raise Bad(f"import {m} is not allowed, only math, numpy and random")
        if isinstance(n,ast.Attribute) and n.attr.startswith('__') and n.attr!='__init__': raise Bad(f"attribute {n.attr} is not allowed")
        if isinstance(n,ast.Attribute) and n.attr in ('load','save','savez','savetxt','loadtxt','fromfile','tofile','memmap','genfromtxt','DataSource','ctypeslib','f2py'): raise Bad(f"{n.attr} is not allowed")
        if isinstance(n,ast.Name) and n.id in ('open','exec','eval','compile','input','__import__','globals','locals','getattr','setattr'): raise Bad(f"{n.id} is not allowed")
    def imp(name,*a,**k):
        if name.split('.')[0] not in ('math','numpy','random'): raise ImportError(name)
        return __import__(name,*a,**k)
    m=types.ModuleType('bot'); m.__dict__['__builtins__']={**SAFE,'__import__':imp}
    try: exec(compile(tree,os.path.basename(path),'exec'),m.__dict__)
    except Exception as e: raise Bad(f"the file crashed when loaded: {type(e).__name__}: {e}")
    for k in ('NAME','XML','MOTORS','control'):
        if k not in m.__dict__: raise Bad(f"{k} is missing")
    return m
def f(v): return [float(x) for x in str(v).split()]
def part(bot,P):
    """bot file -> (body xml, assets xml, motors)"""
    meshes=getattr(bot,'MESHES',{}) or {}
    try: root=ET.fromstring('<r>'+bot.XML+'</r>')
    except ET.ParseError as e: raise Bad(f"XML does not parse: {e}")
    solid=cos=0; joints=set(); names=set(); used=set()
    def walk(el,depth):
        nonlocal solid,cos
        for c in list(el):
            a=c.attrib
            if c.tag=='geom': ok=GEOM
            elif c.tag=='joint': ok=JOINT
            elif c.tag=='body': ok=BODY
            else: raise Bad(f"<{c.tag}> is not allowed, only body, joint and geom")
            for k in a:
                if k not in ok: raise Bad(f"attribute {k} is not allowed on <{c.tag}>")
            if c.tag=='joint':
                if depth==0: raise Bad("a joint must be inside a child <body>, not at the top level")
                if a.get('type','hinge')!='hinge': raise Bad("only hinge joints are allowed")
                if 'name' not in a: raise Bad("every joint needs a name")
                if a['name'] in joints: raise Bad(f"two joints are called {a['name']}")
                if float(a.get('damping',0))<0: raise Bad("damping must be 0 or more")
                joints.add(a['name']); a['name']=P+a['name']; a['armature']='0.002'
            if c.tag=='geom':
                k=a.pop('cosmetic','0') in ('1','true'); r=a.pop('material','steel')
                if r not in ('steel','rubber'): raise Bad("material must be steel or rubber")
                if a.get('type','sphere') not in ('box','sphere','cylinder','capsule','ellipsoid','mesh'): raise Bad(f"geom type {a.get('type')} is not allowed")
                if a.get('type')=='mesh':
                    if a.get('mesh') not in meshes: raise Bad(f"mesh {a.get('mesh')} is not in MESHES")
                    used.add(a['mesh']); a['mesh']=P+a['mesh']
                if 'fromto' in a and a.get('type') not in ('capsule','cylinder','box','ellipsoid'): raise Bad("fromto needs a capsule, cylinder, box or ellipsoid")
                if float(a.get('mass',1))<0 or float(a.get('density',1))<0: raise Bad("negative mass")
                a.setdefault('rgba','0.6 0.6 0.62 1')
                if k: cos+=1; a.update(contype='0',conaffinity='0',mass='0',group='2'); a.pop('density',None)
                else:
                    solid+=1; a['friction']='1.2 0.005 0.0001' if r=='rubber' else '0.25 0.005 0.0001'; a['group']='1'
                    if 'mass' not in a: a.setdefault('density','1000')
                a['name']=P+('c' if k else 'r' if r=='rubber' else 's')+f"_{solid+cos}"
            if c.tag=='body': a['name']=P+a.get('name','b')+f"_{len(names)}"; names.add(a['name'])
            walk(c,depth+1)
    walk(root,0)
    if not solid: raise Bad("the robot has no solid geoms")
    if solid>60 or cos>80: raise Bad(f"{solid} solid and {cos} cosmetic geoms, the limits are 60 and 80")
    assets=''
    for k in used:
        try: v=np.array(meshes[k],float).reshape(-1,3)
        except Exception: raise Bad(f"mesh {k} must be a list of (x,y,z) points")
        if not 4<=len(v)<=200: raise Bad(f"mesh {k} needs 4 to 200 points")
        assets+=f'<mesh name="{P}{k}" inertia="convex" vertex="{" ".join(f"{x:.5f}" for x in v.ravel())}"/>'
    M=[]
    for m in bot.MOTORS:
        if m['joint'] not in joints: raise Bad(f"motor on unknown joint {m['joint']}")
        M.append((m['joint'],abs(float(m['torque']))))
    if len(M)>12: raise Bad("at most 12 motors")
    if len({j for j,_ in M})<len(M): raise Bad("one motor per joint")
    if sum(t for _,t in M)>TORQUE+1e-6: raise Bad(f"motor torque adds up to {sum(t for _,t in M):.1f} Nm, the limit is {TORQUE:.0f}")
    inner=''.join(ET.tostring(c,encoding='unicode') for c in root)
    return inner,assets,M
def model(bots,poses):
    body=assets='';M=[]
    for i,(b,(x,y,yaw)) in enumerate(zip(bots,poses)):
        P='AB'[i]+'_'; inner,a,m=part(b,P); assets+=a; M.append(m)
        body+=f'<body name="{P}root" pos="{x} {y} 0.02" euler="0 0 {yaw}"><freejoint name="{P}free"/>{inner}</body>'
    xml=f'''<mujoco><compiler angle="radian" autolimits="true" boundmass="0.0001" boundinertia="0.000001"/>
<option timestep="{DT}" integrator="implicitfast" cone="elliptic" impratio="5"><flag multiccd="enable"/></option><size memory="64M"/>
<default><geom condim="4" solref="0.006 1" solimp="0.95 0.99 0.001"/></default>
<asset>{assets}</asset><worldbody><geom name="table" type="cylinder" size="{RINGS[0][1]} 0.5" pos="0 0 -0.5" friction="0.25 0.005 0.0001"/><geom name="ground" type="plane" size="20 20 .1" pos="0 0 -2.2" friction="0.6 0.005 0.0001"/>{body}</worldbody></mujoco>'''
    try: m=mujoco.MjModel.from_xml_string(xml)
    except Exception as e: raise Bad(f"MuJoCo refused the robot: {str(e)[:500]}")
    return m,M
class Match:
    def __init__(s,paths,seed,rec=False):
        r=random.Random(seed); th=r.uniform(-math.pi,math.pi); s.bots=[load(p) for p in paths]
        poses=[(START*math.cos(th),START*math.sin(th),th+math.pi+r.uniform(-.6,.6)),(-START*math.cos(th),-START*math.sin(th),th+r.uniform(-.6,.6))]
        s.m,s.M=model(s.bots,poses); s.d=mujoco.MjData(s.m); m=s.m
        random.seed(seed); np.random.seed(seed)
        s.root=[m.body(P+'root').id for P in ('A_','B_')]; s.table=m.geom('table').id; s.j=[]
        for i,M in enumerate(s.M):
            P='AB'[i]+'_'; al=[k for k in range(m.njnt) if m.joint(k).name.startswith(P) and m.jnt_type[k]==3]
            s.j.append(dict(names=[m.joint(k).name[2:] for k in al],q=[m.jnt_qposadr[k] for k in al],v=[m.jnt_dofadr[k] for k in al],mv=[m.jnt_dofadr[m.joint(P+n).id] for n,_ in M],mt=np.array([t for _,t in M])))
        s.u=[np.zeros(len(M)) for M in s.M]; s.err=[None,None]; s.errn=[0,0]; s.R=RINGS[0][1]; s.rec=rec; s.frames=[]; s.hits=[]; s.win=None; s.why=None; s.flip=[0,0]
        mujoco.mj_forward(s.m,s.d)
    def see(s,i,joints):
        d=s.d;b=s.root[i];R=d.xmat[b].reshape(3,3); v=np.zeros(6); mujoco.mj_objectVelocity(s.m,d,mujoco.mjtObj.mjOBJ_BODY,b,v,0)
        lin=d.qvel[s.m.body_dofadr[b]:s.m.body_dofadr[b]+3]
        o=dict(pos=[float(x) for x in d.xpos[b]],vel=[float(x) for x in lin],spin=[float(x) for x in v[:3]],R=[[float(x) for x in r] for r in R],yaw=math.atan2(R[1,0],R[0,0]),up=float(R[2,2]))
        if joints: J=s.j[i]; o['joints']={n:(float(d.qpos[q]),float(d.qvel[k])) for n,q,k in zip(J['names'],J['q'],J['v'])}
        return o
    def run(s,watch=None):
        m,d=s.m,s.d; n=int(END/DT); after=0
        for k in range(n+3000):
            t=k*DT
            if s.win is None:
                R=[r for a,r in RINGS if t>=a][-1]
                if R!=s.R: s.R=R; m.geom_size[s.table][0]=R; m.geom_rbound[s.table]=math.hypot(R,.5)
                if k%CTRL==0:
                    nx=[(a,r) for a,r in RINGS if a>t]; A=dict(radius=s.R,next_radius=nx[0][1] if nx else s.R,shrinks_in=nx[0][0]-t if nx else 999.0)
                    for i in (0,1):
                        try:
                            u=np.array([float(x) for x in s.bots[i].control(t,s.see(i,True),s.see(1-i,False),dict(A))]); 
                            if len(u)!=len(s.M[i]): raise ValueError(f"control returned {len(u)} numbers for {len(s.M[i])} motors")
                            s.u[i]=np.clip(np.nan_to_num(u),-1,1)
                        except Exception as e:
                            s.errn[i]+=1; s.u[i][:]=0
                            if s.err[i] is None: s.err[i]=f"t={t:.2f} {type(e).__name__}: {e}"
            else:
                after+=1
                for u in s.u: u*=.995
                if after>2500: break
            d.qfrc_applied[:]=0
            for i in (0,1):
                J=s.j[i]
                if J['mv']:
                    w=d.qvel[J['mv']]; u=s.u[i]; d.qfrc_applied[J['mv']]=u*J['mt']*np.clip(1-np.sign(u)*w/SPEED,0,1)
            mujoco.mj_step(m,d)
            if not np.isfinite(d.qpos).all() or d.warning[mujoco.mjtWarning.mjWARN_BADQACC].number: s.win=s.win if s.win is not None else -1; s.why='physics blew up'; break
            if s.rec: s.record(k)
            if watch and k%watch==0: s.frames.append((t,[s.see(0,1),s.see(1,1)]))
            if s.win is None:
                z=[d.xpos[b][2] for b in s.root]; o=[z[0]<FALL,z[1]<FALL]
                if any(o): s.win=1 if o[0] and (not o[1] or z[0]<z[1]) else 0; s.why='fell'; s.t=t
                elif t>=END: r=[math.hypot(*d.xpos[b][:2]) for b in s.root]; s.win=int(r[1]<r[0]); s.why='time'; s.t=t
        return s.win
    def record(s,k):
        m,d=s.m,s.d
        if k%2==0: s.frames.append((d.xpos.astype('f4').copy(),d.xquat.astype('f4').copy(),s.R))
        for c in range(d.ncon):
            con=d.contact[c]; g=(con.geom1,con.geom2); 
            f6=np.zeros(6); mujoco.mj_contactForce(m,d,c,f6)
            if f6[0]>150: s.hits.append((k*DT,m.geom(g[0]).name,m.geom(g[1]).name,round(float(f6[0])),[round(float(x),3) for x in con.pos]))
def check(path):
    b=load(path); m,M=model([b],[(0,0,0)]); d=mujoco.MjData(m); mujoco.mj_forward(m,d)
    root=m.body('A_root').id; mass=m.body_subtreemass[root]
    if mass>MASS+1e-3: raise Bad(f"the robot weighs {mass:.2f} kg, the limit is {MASS:.0f} kg")
    lo=np.full(3,9.);hi=-lo
    for g in range(m.ngeom):
        if not m.geom(g).name.startswith('A_'): continue
        R=d.geom_xmat[g].reshape(3,3); c,h=m.geom_aabb[g][:3],m.geom_aabb[g][3:]; p=d.geom_xpos[g]+R@c; e=np.abs(R)@h
        if m.geom_type[g] in (2,): e=np.full(3,m.geom_size[g][0])
        if m.geom_type[g]==7:
            i=m.geom_dataid[g]; v=m.mesh_vert[m.mesh_vertadr[i]:m.mesh_vertadr[i]+m.mesh_vertnum[i]]@R.T+d.geom_xpos[g]; lo=np.minimum(lo,v.min(0)); hi=np.maximum(hi,v.max(0)); continue
        if m.geom_type[g]==5: ax=R[:,2]; e=h[2]*np.abs(ax)+h[0]*np.sqrt(np.clip(1-ax**2,0,1))
        lo=np.minimum(lo,p-e); hi=np.maximum(hi,p+e)
    lo[2]-=.02; hi[2]-=.02; s=hi-lo
    if any(s[i]>BOX[i]+.002 for i in range(3)): raise Bad(f"the robot is {s[0]:.3f} x {s[1]:.3f} x {s[2]:.3f} m (length, width, height), the limit is {BOX[0]} x {BOX[1]} x {BOX[2]}")
    if abs(lo[0]+hi[0])>.62 or abs(lo[1]+hi[1])>.62: raise Bad("the robot is not centred on its origin")
    if lo[2]<-.01: raise Bad(f"the robot starts {-lo[2]*1000:.0f} mm inside the floor, its lowest point must be at z = 0 or above")
    p0=d.xpos[root].copy()
    for _ in range(1500): mujoco.mj_step(m,d)
    if not np.isfinite(d.qpos).all() or np.abs(d.qvel).max()>25 or np.linalg.norm(d.xpos[root][:2]-p0[:2])>.25: raise Bad("the robot does not stand still with its motors off: parts of it probably overlap at the start and push each other apart. Parts of the same body or of a parent and child never collide, all others do")
    k=Match([path,os.path.join(os.path.dirname(os.path.abspath(__file__)),'dummy','box.py')],1); k.run()
    if k.err[0]: raise Bad(f"control() failed: {k.err[0]} ({k.errn[0]} failed calls)")
    return dict(name=str(b.NAME)[:14],mass=round(float(mass),2),size=[round(float(x),3) for x in s],motors=M[0])
if __name__=='__main__':
    if sys.argv[1]=='check':
        try: print('OK',json.dumps(check(sys.argv[2])))
        except Bad as e: print('REJECTED:',e); sys.exit(1)
    else:
        k=Match(sys.argv[2:4],int(sys.argv[4])); w=k.run(); print(json.dumps(dict(win='AB'[w] if w>=0 else None,why=k.why,t=round(getattr(k,'t',0),2),err=k.err)))
