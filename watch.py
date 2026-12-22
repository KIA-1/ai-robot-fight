"""watch.py a.py b.py seed : runs one fight, then plays it back in a 3D window. Drag to turn the camera, close the window to stop."""
import sys,time,mujoco,mujoco.viewer,arena
class Tape(arena.Match):
    def record(s,k):
        if k%10==0: s.frames.append((s.d.qpos.copy(),s.R))
def tape(a,b,seed):
    k=Tape([a,b],seed,rec=True); w=k.run(); return k,w
def paint(k):
    """colours and light for the replay only, after the fight is over"""
    m=k.m; m.geom_rgba[k.table]=(.95,.91,.80,1); m.geom_rgba[m.geom('ground').id]=(.65,.05,.04,1)
    m.vis.headlight.ambient[:]=.45; m.vis.headlight.diffuse[:]=.6; m.vis.headlight.specular[:]=.2
if __name__=='__main__':
    a,b,seed=sys.argv[1],sys.argv[2],int(sys.argv[3]) if len(sys.argv)>3 else 1
    k,w=tape(a,b,seed); print(f"{'draw' if w<0 else [x.NAME for x in k.bots][w]+' wins'} after {k.t:.2f} s ({k.why})")
    paint(k); d=mujoco.MjData(k.m)
    with mujoco.viewer.launch_passive(k.m,d,show_left_ui=False,show_right_ui=False) as v:
        v.cam.distance=4.5; v.cam.elevation=-20; v.cam.lookat[:]=(0,0,-.1)
        while v.is_running():
            for q,R in k.frames:
                if not v.is_running(): break
                t=time.time(); d.qpos[:]=q; k.m.geom_size[k.table][0]=R; mujoco.mj_forward(k.m,d); v.sync(); time.sleep(max(0,.01-(time.time()-t)))
            time.sleep(1)
