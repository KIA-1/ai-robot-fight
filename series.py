"""series.py N out.json name=path name=path ...  every pair fights N times, seeds 1..N, spread over the cores"""
import sys,json,itertools,os,time
from multiprocessing import Pool
import arena
def one(a):
    (na,pa),(nb,pb),seed=a
    try:
        k=arena.Match([pa,pb],seed); w=k.run(); return [na,nb,seed,None if w<0 else [na,nb][w],k.why,round(getattr(k,'t',0),2),k.errn]
    except Exception as e: return [na,nb,seed,None,'crash '+repr(e)[:200],0,[0,0]]
if __name__=='__main__':
    N=int(sys.argv[1]); B=[x.split('=',1) for x in sys.argv[3:]]; jobs=[(tuple(a),tuple(b),s) for a,b in itertools.combinations(B,2) for s in range(1,N+1)]
    t=time.time()
    with Pool(max(2,os.cpu_count()-4)) as p: R=p.map(one,jobs,chunksize=2)
    json.dump(R,open(sys.argv[2],'w')); print(len(R),'fights',round(time.time()-t,1),'s')
    for a,b in itertools.combinations([x[0] for x in B],2):
        r=[x for x in R if x[:2]==[a,b]]; ts=sorted(x[5] for x in r)
        print(f"{a} {sum(x[3]==a for x in r)} - {sum(x[3]==b for x in r)} {b} | void {sum(x[3] is None for x in r)} | on time {sum(x[4]=='time' for x in r)} | median {ts[len(ts)//2]} s | failed ticks {[sum(x[6][i] for x in r) for i in (0,1)]}", {x[4] for x in r if x[3] is None} or '')
