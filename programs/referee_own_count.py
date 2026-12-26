"""Referee's own count: no lab code, no lab shapes. Whole numbers only (int64, bound asserted).
Shapes: every multiset of m wires on n points (0,1 terminals), interior degree >= 3 (degree 2 means twins), every wire on a way, no two wires on the same ways,
one per isomorphism class (interior points permuted, terminals exchanged).
Currents: Kirchhoff. A_e = sum over spanning trees T of prod_{f not in T} r_f * (+-1 if e lies on the path 0->1 in T). Cut i: only trees that avoid i.
Networks: orbits of Aut(ways) on rows, by Burnside, over classes of ways-systems.
usage: own_count.py MC R [m only]"""
import sys,itertools,time,json,os
import numpy as np
MC,R=int(sys.argv[1]),int(sys.argv[2]); only=[int(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else range(1,MC+1)
t0=time.process_time()
def ways(E,n):
    out=[]
    def go(p,seen,used):
        if p==1: out.append(frozenset(used)); return
        for k,(u,v) in enumerate(E):
            q=v if u==p else u if v==p else None
            if q is not None and q not in seen: go(q,seen|{q},used+[k])
    go(0,{0},[]); return out
def shapes(m):
    res={}
    for n in range(2,(2*m-2)//3+3):
        pairs=[(a,b) for a in range(n) for b in range(a+1,n)]
        maps=[(t[0],t[1])+p for t in ((0,1),(1,0)) for p in itertools.permutations(range(2,n))]
        seen=set()
        for E in itertools.combinations_with_replacement(pairs,m):
            deg=[0]*n
            for a,b in E: deg[a]+=1; deg[b]+=1
            if min(deg[:2])<1 or any(d<3 for d in deg[2:]): continue
            if E in seen: continue
            for p in maps: seen.add(tuple(sorted(tuple(sorted((p[a],p[b]))) for a,b in E)))
            W=ways(E,n)
            on=[frozenset(i for i,w in enumerate(W) if k in w) for k in range(m)]
            if any(not s for s in on) or len(set(on))<m: continue
            res[(n,E)]=W
    return res
def sp(E):
    E=[tuple(e) for e in E]
    while True:
        F=sorted(set(tuple(sorted(e)) for e in E))
        if len(F)<len(E): E=F; continue
        E=F
        for p in {x for e in E for x in e}-{0,1}:
            at=[e for e in E if p in e]
            if len(at)==2:
                a,b=[(e[0] if e[1]==p else e[1]) for e in at]
                E=[e for e in E if p not in e]+[(a,b)]; break
        else: return len(E)==1
def trees(E,n):
    for T in itertools.combinations(range(len(E)),n-1):
        adj={p:[] for p in range(n)}
        for k in T:
            u,v=E[k]; adj[u].append((v,k,1)); adj[v].append((u,k,-1))
        par={0:None}; st=[0]
        while st:
            u=st.pop()
            for v,k,s in adj[u]:
                if v not in par: par[v]=(u,k,s); st.append(v)
        if len(par)<n: continue
        path=[]; p=1
        while par[p]: u,k,s=par[p]; path.append((k,s)); p=u
        yield frozenset(T),path
tot=dict(shapes=0,sp_shapes=0,active=0,sp=0,other=0,idle=0,rev=0,small=0,eq=0,nets=0,netrev=0,classes=0)
kinds={}   # class of ways-system -> per-row kind (as array), Aut
mixed=0; spbad=0; mindrop=None
for m in only:
    S=shapes(m)
    N=R**m
    rows=np.indices((R,)*m,dtype=np.int64).reshape(m,-1)+1
    tot_w=rows.sum(0); eq=(rows==rows[0]).all(0)
    classes=[]  # (invariant, ways(list masks), kind, nauts)
    c=dict.fromkeys(tot,0)
    pw=np.array([R**(m-1-e) for e in range(m)],dtype=np.int64)
    for (n,E),W in S.items():
        A=np.zeros((m,N),dtype=np.int64); Ac=np.zeros((m,m,N),dtype=np.int64)
        nt=0
        for T,path in trees(E,n):
            nt+=1
            w=np.ones(N,dtype=np.int64)
            for f in range(m):
                if f not in T: w=w*rows[f]
            for k,s in path:
                A[k]+=s*w
                for i in range(m):
                    if i not in T: Ac[i,k]+=s*w     # common factor r_i>0 does not matter for signs
        assert nt*R**(m-n+1)<2**62
        idle=(A==0).any(0); rev=np.zeros(N,bool)
        sg=np.sign(A)
        for i in range(m):
            for j in range(m):
                if j!=i: rev|=(np.sign(Ac[i,j])*sg[j]<0)
        kind=np.where(idle,0,np.where(rev,1,2))
        q=sp(E)
        c['shapes']+=1; c['sp_shapes']+=q
        c['active']+=int((kind>0).sum()); c['idle']+=int((kind==0).sum())
        c['sp' if q else 'other']+=int((kind>0).sum())
        r1=kind==1; c['rev']+=int(r1.sum()); c['small']+=int((r1&(tot_w<=11)).sum()); c['eq']+=int((r1&eq&(tot_w>11)).sum())
        if q: spbad+=int((kind!=2).sum())
        # class of the ways-system
        ws=frozenset(W); inv=(len(W),tuple(sorted(map(len,W))),tuple(sorted(tuple(sorted(len(w) for w in W if k in w)) for k in range(m))))
        prof=lambda ws:[tuple(sorted(len(w) for w in ws if k in w)) for k in range(m)]
        def maps_to(ws1,ws2):
            p1,p2=prof(ws1),prof(ws2); out=[]
            def go(p):
                e=len(p)
                if e==m:
                    if frozenset(frozenset(p[x] for x in w) for w in ws1)==ws2: out.append(tuple(p))
                    return
                for x in range(m):
                    if x not in p and p1[e]==p2[x]: go(p+[x])
            go([]); return out
        for (inv0,ws0,kind0) in classes:
            if inv0==inv:
                M=maps_to(ws,ws0)
                if M:
                    p=M[0]              # wire e of this shape -> p[e]; same network rows must have the same kind
                    idx=sum((rows[e]-1)*pw[p[e]] for e in range(m))
                    mixed+=int((kind0[idx]!=kind).sum()); break
        else:
            classes.append((inv,ws,kind)); G=maps_to(ws,ws); c['classes']+=1
            fx=fr=0
            for p in G:
                idx=sum((rows[e]-1)*pw[p[e]] for e in range(m))
                fix=idx==np.arange(N); mixed+=int((kind[idx]!=kind).sum())
                fx+=int((fix&(kind>0)).sum()); fr+=int((fix&r1).sum())
            assert fx%len(G)==0 and fr%len(G)==0
            c['nets']+=fx//len(G); c['netrev']+=fr//len(G)
    for k in tot: tot[k]+=c[k]
    print(m,c,f'{time.process_time()-t0:.1f}s',flush=True)
print('TOTAL',MC,R,tot,'| kinds differ between drawings',mixed,'| sp rows not calm',spbad,f'| cpu {time.process_time()-t0:.1f}s')
