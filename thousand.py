import sys,arena
from multiprocessing import Pool
A,B=sys.argv[1:3]
def go(a):
    s,sw=a; k=arena.Match([B,A] if sw else [A,B],s); w=k.run(); return sw,(w if not sw else 1-w)
if __name__=='__main__':
    with Pool(16) as p: R=p.map(go,[(s,sw) for sw in(0,1) for s in range(1001,1501)],chunksize=5)
    for sw in(0,1): r=[w for q,w in R if q==sw]; print('order',sw,'A wins',r.count(0),'of',len(r))
